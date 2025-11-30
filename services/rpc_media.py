import math

def media(listaValores): 
    qntItems = len(listaValores)
    soma = math.fsum(listaValores)

    return soma / qntItems


from common.rpc_utils import get_connection_and_channel, publish_response, ack_message
import json

def on_request(ch, method, props, body):
    data = json.loads(body.decode())
    valores = data.get("valores")
    print("[.] Metodo de servico: media")
    result = media(valores)
    publish_response(ch, props, result)
    ack_message(ch, method)

if __name__ == "__main__":
    connection, channel = get_connection_and_channel()
    queue_name = "media_queue"
    channel.queue_declare(queue=queue_name)
    channel.basic_qos(prefetch_count=1)
    channel.basic_consume(queue=queue_name, on_message_callback=on_request)
    print("[x] Awaiting RPC requests (media)")
    channel.start_consuming()