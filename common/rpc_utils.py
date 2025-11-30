import pika
import json

def get_connection_and_channel(host='localhost'):
    connection = pika.BlockingConnection(pika.ConnectionParameters(host=host))
    channel = connection.channel()
    return connection, channel

def publish_response(ch, props, result):
    response_body = json.dumps({"resultado": result}).encode()
    ch.basic_publish(
        exchange='',
        routing_key=props.reply_to,
        properties=pika.BasicProperties(
            correlation_id=props.correlation_id
        ),
        body=response_body
    )

def ack_message(ch, method):
    ch.basic_ack(delivery_tag=method.delivery_tag)
