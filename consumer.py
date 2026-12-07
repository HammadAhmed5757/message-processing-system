import os
import json
import pika
import uuid

from sqlalchemy import create_engine, Text, Uuid, DateTime, func
from sqlalchemy.engine import URL
from sqlalchemy.orm import DeclarativeBase, mapped_column, sessionmaker
from sqlalchemy.dialects.postgresql import insert

database_url = URL.create(
    drivername="postgresql+psycopg",
    username=os.environ["POSTGRES_USER"],
    password=os.environ["POSTGRES_PASSWORD"],
    host=os.environ["POSTGRES_HOST"],
    port=int(os.environ["POSTGRES_PORT"]),
    database=os.environ["POSTGRES_DB"]
)

engine = create_engine(database_url, pool_pre_ping=True)

SessionLocal = sessionmaker(bind=engine)
class Base(DeclarativeBase):
    pass


class Message(Base):
    __tablename__ = "messages"

    id = mapped_column(Uuid, primary_key=True)
    sender = mapped_column(Text, nullable=False)
    message = mapped_column(Text, nullable=False)
    received_at = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )


Base.metadata.create_all(engine)
# Read environment variables
host = os.environ["RABBITMQ_HOST"]
port = int(os.environ["RABBITMQ_PORT"])
username = os.environ["RABBITMQ_DEFAULT_USER"]
password = os.environ["RABBITMQ_DEFAULT_PASS"]
vhost = os.environ["RABBITMQ_DEFAULT_VHOST"]
queue = os.environ["RABBITMQ_QUEUE"]

# Prepare credentials
credentials = pika.PlainCredentials(username, password)

# Establish connection
connection = pika.BlockingConnection(
    pika.ConnectionParameters(
        host=host,
        port=port,
        virtual_host=vhost,
        credentials=credentials
    )
)

# Create a channel
channel = connection.channel()

# Declare the queue
channel.queue_declare(queue=queue, durable=True)

# Limit unacknowledged messages
channel.basic_qos(prefetch_count=1)

# Define callback function
def callback(ch, method, properties, body):
    try:
        data = json.loads(body.decode("utf-8"))

        message_id = uuid.UUID(data["id"])
        sender = data["sender"]
        content = data["message"]

        if not isinstance(sender, str) or not isinstance(content, str):
            raise ValueError("Invalid message format")

    except (ValueError, KeyError, TypeError, AttributeError) as error:
        print(f"Invalid message: {error}")
        ch.basic_reject(
            delivery_tag=method.delivery_tag,
            requeue=False
        )
        return

    with SessionLocal.begin() as session:
        statement = insert(Message).values(
            id=message_id,
            sender=sender,
            message=content
        )

        statement = statement.on_conflict_do_nothing(
            index_elements=["id"]
        )

        session.execute(statement)

    print(f"Message stored or already exists: {message_id}")

    ch.basic_ack(delivery_tag=method.delivery_tag)

# Register consumer
channel.basic_consume(
    queue=queue,
    on_message_callback=callback,
    auto_ack=False
)

print("Waiting for messages...")

try:
    channel.start_consuming()

except KeyboardInterrupt:
    channel.stop_consuming()

finally:
    if connection.is_open:
        connection.close()