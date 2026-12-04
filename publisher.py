import os
import json
import uuid
import pika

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

try:
    # Create a channel
    channel = connection.channel()

    # Declare a queue
    channel.queue_declare(queue=queue, durable=True)

    # Enable publisher confirmations
    channel.confirm_delivery()

    # Prepare message
    message = {
        "id": str(uuid.uuid4()),
        "sender": "publisher",
        "message": "Hello World!"
    }

    # Publish message
    channel.basic_publish(
        exchange="",
        routing_key=queue,
        body=json.dumps(message).encode("utf-8"),
        properties=pika.BasicProperties(
            content_type="application/json",
            delivery_mode=2
        ),
        mandatory=True
    )

    print(f"Message published: {message}")

finally:
    connection.close()