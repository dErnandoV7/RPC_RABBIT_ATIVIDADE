import pika
import uuid
import json

def get_valores():
    count = 1
    valores = []

    print("\nQuando não quiser inserir mais valores, digite N")

    while True:
        valor = input(f"{count}º valor: ")

        if (valor.lower() == "n" or valor == ""):
            break 
        else: 
            valores.append(int(valor))

        count += 1
    
    return valores

class ServicesClient(object):

    def __init__(self):
        self.connection = pika.BlockingConnection(
            pika.ConnectionParameters(host='localhost'))

        self.channel = self.connection.channel()

        result = self.channel.queue_declare(queue='', exclusive=True)
        self.callback_queue = result.method.queue

        self.channel.basic_consume(
            queue=self.callback_queue,
            on_message_callback=self.on_response,
            auto_ack=True)

        self.response = None
        self.corr_id = None

    def on_response(self, ch, method, props, body):
        if self.corr_id == props.correlation_id:
            self.response = json.loads(body.decode())

    def somar(self, valores):
        body = json.dumps({
            "metodo": "soma",
            "valores": valores
        }).encode()

        self.response = None
        self.corr_id = str(uuid.uuid4())

        self.channel.basic_publish(
            exchange='',
            routing_key='services',
            properties=pika.BasicProperties(
                reply_to=self.callback_queue,
                correlation_id=self.corr_id,
            ),
            body=body
        )

        while self.response is None:
            self.connection.process_data_events(time_limit=None)

        print(f"A soma dos valores é {self.response["resultado"]}")

        return self.response


    def media(self, valores):
        body = json.dumps({
            "metodo": "media",
            "valores": valores
        }).encode()

        self.response = None
        self.corr_id = str(uuid.uuid4())

        self.channel.basic_publish(
            exchange='',
            routing_key='services',
            properties=pika.BasicProperties(
                reply_to=self.callback_queue,
                correlation_id=self.corr_id,
            ),
            body=body
        )

        while self.response is None:
            self.connection.process_data_events(time_limit=None)

        print(f"A média dos valores é {self.response["resultado"]}")

        return self.response
    
    def multiplicar(self, valores):
        body = json.dumps({
            "metodo": "multiplicar",
            "valores": valores
        }).encode()

        self.response = None
        self.corr_id = str(uuid.uuid4())

        self.channel.basic_publish(
            exchange='',
            routing_key='services',
            properties=pika.BasicProperties(
                reply_to=self.callback_queue,
                correlation_id=self.corr_id,
            ),
            body=body
        )

        while self.response is None:
            self.connection.process_data_events(time_limit=None)

        print(f"O resultado da multiplicação dos valores é {self.response["resultado"]}")
        
        return self.response

services_rpc = ServicesClient()

print("---------- SISTEMA DE SERVIÇOS ---------")

while True:
    print("\n-> Escolha o serviço")

    print("1. Somar valores")
    print("2. Gerar média de valores")
    print("3. Multiplicar valores")

    op = input("> ")

    if op == "1":
        valores = get_valores()
        services_rpc.somar(valores)

    elif op == "2":
        valores = get_valores()
        services_rpc.media(valores)

    elif op == "3":
        valores = get_valores()
        services_rpc.multiplicar(valores)
    
    else:
        print("Serviço selecionado não existe")

    continuar = input("\n-> Deseja continuar? (sim ou nao) ")

    if continuar.lower() == "nao":
        print("Programa encerrado.")

        break
