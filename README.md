# Calculadora de sub-redes IPv4

Trabalho T4 da disciplina de Redes de Computadores.

## Descrição

A aplicação consiste em uma calculadora de sub-redes IPv4 desenvolvida em Python, utilizando Streamlit para a interface gráfica e Docker para facilitar sua execução.

O programa recebe um endereço IPv4 e uma máscara de rede em notação de prefixo ou decimal pontuada.

## Funcionalidades

- Validação do endereço IPv4 e da máscara de rede;
- Conversão do endereço IP para binário;
- Conversão da máscara entre prefixo, decimal e binário;
- Cálculo do endereço de rede;
- Cálculo do endereço de broadcast;
- Cálculo da quantidade de hosts;
- Determinação da faixa de endereços dos hosts;
- Tratamento dos casos especiais /31 e /32.

Os cálculos são realizados pela própria aplicação, sem utilizar a biblioteca `ipaddress`.

## Tecnologias utilizadas

- Python 3.12
- Streamlit
- Docker
- Docker Hub

## Estrutura do projeto

```text
trabalhoT4/
├── main.py
├── requirements.txt
├── Dockerfile
└── README.md
```

- `main.py`: código-fonte da aplicação.
- `requirements.txt`: dependências do programa.
- `Dockerfile`: instruções para construção da imagem Docker.
- `README.md`: documentação do projeto.

## Execução pelo Docker

### Requisitos

- Docker instalado e em execução.

### Baixar a imagem

```bash
docker pull jhdrech/calculadora-ipv4:latest
```

### Executar o container

```bash
docker run --rm -p 8501:8501 jhdrech/calculadora-ipv4:latest
```

Acesse pelo navegador:

http://localhost:8501

## Execução local sem Docker

### Requisitos

- Python 3.12 recomendado;
- Streamlit.

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute a aplicação:

```bash
streamlit run main.py
```

## Exemplo de utilização

Entrada:

- Endereço IP: `192.168.1.10`
- Máscara: `/24`

Resultados:

- Máscara decimal: `255.255.255.0`
- Endereço de rede: `192.168.1.0`
- Broadcast: `192.168.1.255`
- Quantidade de hosts: `254`
- Faixa de hosts: `192.168.1.1` a `192.168.1.254`

## Docker Hub

A imagem da aplicação está disponível em:

https://hub.docker.com/r/jhdrech/calculadora-ipv4