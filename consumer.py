import os
import json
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

# Create a channel
channel = connection.channel()

# Declare the queue
channel.queue_declare(queue=queue, durable=True)

# Limit unacknowledged messages
channel.basic_qos(prefetch_count=1)

# Define callback function
def callback(ch, method, properties, body):
    message = json.loads(body.decode("utf-8"))

    print(f"Message received: {message}")

    # PostgreSQL integration will be added here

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