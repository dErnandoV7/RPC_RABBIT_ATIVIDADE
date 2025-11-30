# RPC com RabbitMQ - Sistema de Serviços Distribuídos

## O que foi implementado

Este projeto demonstra um sistema de RPC (Remote Procedure Call) assíncrono utilizando RabbitMQ para comunicação entre cliente e servidor, com distribuição de tarefas entre múltiplos serviços. Foram implementados três serviços principais:
- **Soma de valores**
- **Média de valores**
- **Multiplicação de valores**

O sistema utiliza filas do RabbitMQ para garantir comunicação assíncrona, balanceamento de carga (permitindo múltiplos workers) e um mecanismo robusto de request/response.

---

## Como executar cada componente

### 1. Dependências necessárias
- Python 3.x
- RabbitMQ Server (em execução local ou remoto)
- Bibliotecas Python:
  - `pika`


Instale as dependências Python com:
```cmd
pip install pika
```

### 2. Inicie o servidor RabbitMQ
Certifique-se de que o RabbitMQ está rodando localmente (porta padrão 5672).


### 3. Execute o servidor de serviços (worker)
No Prompt de Comando, execute:
```cmd
py -m services.rpc_soma
py -m services.rpc_media
py -m services.rpc_multi
```
Você pode rodar múltiplas instâncias para balanceamento de carga, executando cada serviço em janelas separadas.


### 4. Execute o cliente
Em outro Prompt de Comando, execute:
```cmd
py -m client.rpc_client
```

---

## Fluxo esperado de funcionamento
1. O cliente solicita um serviço (soma, média ou multiplicação) e insere os valores desejados.
2. O pedido é enviado via RabbitMQ para a fila de serviços.
3. O servidor (worker) recebe o pedido, processa a operação e envia a resposta para a fila de resposta exclusiva do cliente.
4. O cliente recebe e exibe o resultado.

O sistema permite múltiplos clientes e múltiplos workers simultaneamente, garantindo distribuição de tarefas e comunicação assíncrona.

---

## Exemplos de saída

### Cliente
```
---------- SISTEMA DE SERVIÇOS ---------

-> Escolha o serviço
1. Somar valores
2. Gerar média de valores
3. Multiplicar valores
> 1

Quando não quiser inserir mais valores, digite N
1º valor: 10
2º valor: 20
3º valor: N
A soma dos valores é 30

-> Deseja continuar? (sim ou nao) nao
Programa encerrado.
```

### Servidor
```
[x] Awaiting RPC requests
 [.] Metodo de servico: soma
 [.] Metodo de servico: media
 [.] Metodo de servico: multiplicar
```

---

## Estrutura do Projeto
```
venv/
  client/
    rpc_client.py
  common/
    rpc_utils.py
  services/
    rpc_soma.py
    rpc_media.py
    rpc_multi.py
```

---
