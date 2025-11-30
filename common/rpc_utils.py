import pika
import json
from services.rpc_soma import somar
from services.rpc_media import media 
from services.rpc_multi import multi

connection = pika.BlockingConnection(pika.ConnectionParameters(host='localhost'))
channel = connection.channel()

channel.queue_declare(queue='services')

def on_request(ch, method, props, body):
    data = json.loads(body.decode())

    metodo = data.get("metodo")
    valores = data.get("valores")

    print(f" [.] Metodo de servico: {metodo}")

    if metodo == "soma":
        result = somar(valores)
    elif metodo == "media":
        result = media(valores)
    elif metodo == "multiplicar":
        result = multi(valores)
    else:
        result = None

    response_body = json.dumps({"resultado": result}).encode()

    ch.basic_publish(
        exchange='',
        routing_key=props.reply_to,
        properties=pika.BasicProperties(
            correlation_id=props.correlation_id
        ),
        body=response_body
    )

    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_qos(prefetch_count=1)
channel.basic_consume(queue='services', on_message_callback=on_request)

print("[x] Awaiting RPC requests")
channel.start_consuming()
