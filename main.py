import streamlit as st
import re

tudocerto = True
encontrou = False
num_bin_list = []
rede_octetos = []
ip_bin = ""
dic_mascara_dec = {
    "/0": "0.0.0.0",
    "/1": "128.0.0.0",
    "/2": "192.0.0.0",
    "/3": "224.0.0.0",
    "/4": "240.0.0.0",
    "/5": "248.0.0.0",
    "/6": "252.0.0.0",
    "/7": "254.0.0.0",
    "/8": "255.0.0.0",
    "/9": "255.128.0.0",
    "/10": "255.192.0.0",
    "/11": "255.224.0.0",
    "/12": "255.240.0.0",
    "/13": "255.248.0.0",
    "/14": "255.252.0.0",
    "/15": "255.254.0.0",
    "/16": "255.255.0.0",
    "/17": "255.255.128.0",
    "/18": "255.255.192.0",
    "/19": "255.255.224.0",
    "/20": "255.255.240.0",
    "/21": "255.255.248.0",
    "/22": "255.255.252.0",
    "/23": "255.255.254.0",
    "/24": "255.255.255.0",
    "/25": "255.255.255.128",
    "/26": "255.255.255.192",
    "/27": "255.255.255.224",
    "/28": "255.255.255.240",
    "/29": "255.255.255.248",
    "/30": "255.255.255.252",
    "/31": "255.255.255.254",
    "/32": "255.255.255.255"
}


st.title("Trabalho Redes")
ip = st.text_input("Endereço IP: ")
mascara_pre = st.text_input("Máscara: ")


if(not ip or not mascara_pre):
    st.info("Preencha o IP e a máscara para calcular")
    st.stop()
    
partes = ip.split(".")
if(mascara_pre.startswith("/")):
    if(mascara_pre not in dic_mascara_dec):
        st.error("Digite um prefixo de /0 a /32")
        st.stop()
else:
    for chave, valor in dic_mascara_dec.items():
        if valor == mascara_pre:
            mascara_pre = chave
            encontrou = True
            break
            
    if(not encontrou):
        st.error("Insira um valor válido para máscara decimal")
        st.stop()
        
    
if(len(partes) != 4): tudocerto = False

for parte in partes: 
    if(not parte.isascii() or  not parte.isdigit()):
        tudocerto = False
        break
    if(int(parte) > 255): 
        tudocerto = False 
        break

if(not tudocerto):
    st.error("Insira um valor válido de ip")
    st.stop()
    
mascara_num = int(mascara_pre.lstrip("/"))

if(mascara_num == 31):
    num_hosts = "2"
elif(mascara_num == 32):
    num_hosts = "1"
else: 
    num_hosts = str(2**(32-mascara_num)-2)
    
    
mascara_dec = dic_mascara_dec[mascara_pre]
mascara_bin = ""


def gerar_bin(num): 
    octetos_string = re.split(r"\.", num)
    octetos = list(map(int, octetos_string))
    for octeto in octetos:
        octeto_bin = ""+bin(octeto)[2:]
        while(len(octeto_bin) < 8):
            octeto_bin = "0"+octeto_bin
        num_bin_list.append(octeto_bin)

    num_bin = ".".join(num_bin_list)
    num_bin_list.clear()
    return num_bin

ip_bin=gerar_bin(ip)
mascara_bin=gerar_bin(mascara_dec)

def gerar_rede(ip_bin, mascara_bin):
    ip_octetos = [int(x, 2) for x in ip_bin.split(".")]
    masc_octetos = [int(x, 2) for x in mascara_bin.split(".")]


    for ip, m in zip(ip_octetos, masc_octetos):
        resultado = ip & m
        rede_octetos.append(str(resultado))

    rede = ".".join(rede_octetos) 

    return rede

rede=gerar_rede(ip_bin, mascara_bin)
rede_bin = "".join(format(int(octeto), "08b") for octeto in rede.split("."))

def gerar_decimal(binario):
    decimal = ".".join(str(int(binario[i:i+8], 2)) for i in range(0, 32, 8))
    return decimal

def gerar_broadcast(rede_bin , mascara_bin):
    mascara_bin_invertida = mascara_bin.replace(".", "").translate(str.maketrans("01", "10"))

    soma_int = int(rede_bin, 2) + int(mascara_bin_invertida, 2)

    bin_broadcast = format(soma_int, "032b")

    broadcast = gerar_decimal(bin_broadcast)

    return broadcast

def gerar_faixa_hosts(rede_bin, broadcast, mascara_num):
    broadcast_bin = gerar_bin(broadcast).replace(".", "")
    if mascara_num == 31 or mascara_num == 32:
        primeiro_host = int(rede_bin, 2)
        ultimo_host = int(broadcast_bin, 2)
    else:
        primeiro_host = int(rede_bin, 2) + 1
        ultimo_host = int(broadcast_bin, 2) - 1
        
    ultimo_host_bin = format(ultimo_host, "032b")
    primeiro_host_bin = format(primeiro_host, "032b")
    
    primeiro_host_dec = gerar_decimal(primeiro_host_bin)
    ultimo_host_dec = gerar_decimal(ultimo_host_bin)
    return primeiro_host_dec, ultimo_host_dec


broadcast = gerar_broadcast(rede_bin,mascara_bin)
primeiro, ultimo = gerar_faixa_hosts(rede_bin, broadcast, mascara_num)

st.text(ip + mascara_pre)
st.text("Endereço IP (binário): " + ip_bin)
st.text("Máscara (prefixo): " + mascara_pre)
st.text("Máscara (decimal): " + mascara_dec)
st.text("Máscara (binário): " + mascara_bin)
if(mascara_num == 31 or mascara_num == 32):
    st.info("Não há endereço para rede e broadcast")
else:  
    st.text("Endereço de rede: " + rede)
    st.text("Endereço de broadcast: " + broadcast)
st.text("Número de hosts: " + num_hosts)
st.text("Faixa de hosts: " + primeiro + " a " + ultimo)