import pika
import json
import psycopg2
from psycopg2.extras import Json
from dotenv import load_dotenv
import os
from datetime import datetime

load_dotenv()

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST")
RABBITMQ_PORT = int(os.getenv("RABBITMQ_PORT", 5672))
RABBITMQ_USER = os.getenv("RABBITMQ_USER")
RABBITMQ_PASS = os.getenv("RABBITMQ_PASS")
QUEUE_NAME = os.getenv("QUEUE_NAME")

SUPABASE_DB_URL = os.getenv("SUPABASE_DB_URL")

VALID_PR_CODES = set()


def get_db_connection():
    try:
        conn = psycopg2.connect(SUPABASE_DB_URL)
        print("Conectado ao Supabase PostgreSQL")
        return conn
    except Exception as e:
        print("Erro ao conectar no Supabase:", e)
        return None


def normalize_timestamp(ts):
    if not ts:
        return None
    try:
        return datetime.strptime(ts, "%Y-%m-%d-%H.%M.%S.%f")
    except:
        print("Timestamp inválido ignorado:", ts)
        return None


def load_valid_pr_codes(conn):
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT codigo FROM dicionario_pr")
            return {row[0] for row in cursor.fetchall()}
    except Exception as e:
        print("Erro ao carregar PR válidos:", e)
        return set()


def insert_veiculo(conn, data):
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                INSERT INTO veiculos (
                    pin, modelo, modelo_descricao, ano_modelo,
                    ano_producao, cor, pais_codigo, spj
                )
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
                ON CONFLICT (pin) DO NOTHING
            """, (
                data.get("PIN"),
                data.get("MODELO"),
                data.get("MODELO_D"),
                data.get("MDY"),
                data.get("SPJ"),
                data.get("COR"),
                data.get("PAIS"),
                data.get("SPJ")
            ))
        conn.commit()
        print("Veículo inserido/ignorado", data.get("PIN"))
    except Exception as e:
        conn.rollback()
        print("Erro ao inserir veículo:", e)


def insert_evento(conn, data):
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                INSERT INTO eventos_montagem (
                    pin, stage, stage_timestamp, payload
                )
                VALUES (%s, %s, %s, %s)
            """, (
                data.get("PIN"),
                data.get("stage"),
                normalize_timestamp(data.get("original_stage_timestamp")),
                Json(data)
            ))
        conn.commit()
        print("Evento registrado", data.get("PIN"), data.get("stage"))
    except Exception as e:
        conn.rollback()
        print("Erro ao inserir evento:", e)


def insert_pr_codes(conn, data):
    pr_string = data.get("PR")
    pin = data.get("PIN")
    if not pr_string:
        return
    try:
        to_insert = []
        for item in pr_string.split():
            if ":" not in item:
                continue
            codigo, valor = item.split(":", 1)
            codigo = codigo.strip()
            if codigo not in VALID_PR_CODES:
                continue
            to_insert.append((pin, codigo, valor.strip()))
        if to_insert:
            with conn.cursor() as cursor:
                cursor.executemany("""
                    INSERT INTO pecas_instaladas (pin, codigo_pr, valor)
                    VALUES (%s, %s, %s)
                """, to_insert)
            conn.commit()
            print(len(to_insert), "PR válidos inseridos para", pin)
    except Exception as e:
        conn.rollback()
        print("Erro ao inserir PR:", e)


def validar_montagem(conn, pin, model):
    try:
        model_base = model[:4]

        with conn.cursor() as cursor:
            # Esperados gerais por modelo base
            cursor.execute("""
                SELECT categoria, codigo_pr_esperado
                FROM configuracao_esperada
                WHERE model = %s
            """, (model_base,))
            esperados = cursor.fetchall()

            # Esperado EXCLUSIVO para RAD usando modelo COMPLETO
            cursor.execute("""
                SELECT codigo_pr_esperado
                FROM configuracao_esperada
                WHERE model = %s AND categoria = 'RAD'
            """, (model,))
            esperado_rad_row = cursor.fetchone()

            # Instalados
            cursor.execute("""
                SELECT codigo_pr, valor
                FROM pecas_instaladas
                WHERE pin = %s
            """, (pin,))
            instalados = cursor.fetchall()

        inst_map = {c: v for c, v in instalados}
        exp_map = {c: v for c, v in esperados}

        resultados = []

        # Validação exclusiva para RAD com modelo completo
        if esperado_rad_row:
            esperado_rad = esperado_rad_row[0]
            recebido_rad = inst_map.get("RAD")

            if recebido_rad is None:
                resultados.append((pin, "RAD", esperado_rad, None, "AUSENTE"))
            elif recebido_rad == esperado_rad:
                resultados.append((pin, "RAD", esperado_rad, recebido_rad, "OK"))
            else:
                resultados.append((pin, "RAD", esperado_rad, recebido_rad, "ERRADO"))

            # Remove RAD da validação normal
            inst_map.pop("RAD", None)
            exp_map.pop("RAD", None)

        # Validação normal para todas as outras categorias
        for categoria, esperado in exp_map.items():
            recebido = inst_map.get(categoria)
            if recebido is None:
                resultados.append((pin, categoria, esperado, None, "AUSENTE"))
            elif recebido == esperado:
                resultados.append((pin, categoria, esperado, recebido, "OK"))
            else:
                resultados.append((pin, categoria, esperado, recebido, "ERRADO"))

        # Itens excedentes
        for categoria, recebido in inst_map.items():
            if categoria not in exp_map:
                resultados.append((pin, categoria, None, recebido, "EXCEDENTE"))

        # Inserção final
        if resultados:
            with conn.cursor() as cursor:
                cursor.executemany("""
                    INSERT INTO validacao_montagem
                    (pin, categoria, codigo_esperado, codigo_recebido, status)
                    VALUES (%s, %s, %s, %s, %s)
                """, resultados)
            conn.commit()

        print("Validação concluída para", pin)

    except Exception as e:
        conn.rollback()
        print("Erro na validação:", e)


def callback(ch, method, properties, body, db_conn):
    try:
        data = json.loads(body.decode())
        print("Mensagem recebida:", json.dumps(data, indent=2))

        insert_veiculo(db_conn, data)
        insert_evento(db_conn, data)
        atualizar_producao(
            db_conn,
            data.get("PIN"),
            data.get("stage"),
            normalize_timestamp(data.get("original_stage_timestamp"))
        )
        insert_pr_codes(db_conn, data)
        validar_montagem(db_conn, data.get("PIN"), data.get("MODEL"))

        ch.basic_ack(delivery_tag=method.delivery_tag)
        print("Mensagem confirmada")
    except Exception as e:
        print("Erro geral ao processar:", e)
        ch.basic_nack(delivery_tag=method.delivery_tag, requeue=True)


def atualizar_producao(conn, pin, stage, ts):
    if stage not in ("M313", "G700"):
        return
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                INSERT INTO veiculos_produzidos (pin, data_producao, stage_final)
                VALUES (%s, %s, %s)
                ON CONFLICT (pin) DO NOTHING
            """, (pin, ts, stage))
        conn.commit()
        print("Veículo marcado como PRODUZIDO:", pin, stage)
    except Exception as e:
        conn.rollback()
        print("Erro ao marcar produção:", e)

def main():
    print("Iniciando consumidor RabbitMQ → Supabase")
    db_conn = get_db_connection()
    if not db_conn:
        return
    global VALID_PR_CODES
    VALID_PR_CODES = load_valid_pr_codes(db_conn)
    try:
        credentials = pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASS)
        connection = pika.BlockingConnection(
            pika.ConnectionParameters(
                host=RABBITMQ_HOST,
                port=RABBITMQ_PORT,
                credentials=credentials,
                heartbeat=600,
                blocked_connection_timeout=300
            )
        )
        channel = connection.channel()
        channel.queue_declare(queue=QUEUE_NAME, durable=True)
        channel.basic_qos(prefetch_count=1)
        channel.basic_consume(
            queue=QUEUE_NAME,
            on_message_callback=lambda ch, method, props, body: callback(
                ch, method, props, body, db_conn),
            auto_ack=False
        )
        print("Aguardando mensagens na fila", QUEUE_NAME)
        channel.start_consuming()
    except KeyboardInterrupt:
        print("Encerrando consumidor")
    finally:
        if db_conn:
            db_conn.close()
            print("Conexão Supabase fechada")
        try:
            connection.close()
            print("Conexão RabbitMQ fechada")
        except:
            pass


if __name__ == "__main__":
    main()
