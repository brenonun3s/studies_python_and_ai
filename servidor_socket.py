import socket as sock

# Código criado referente ao curso de Redes de Computadores da Bóson Treinamentos com a prática do Módulo Socket em Python.

HOST = 'localhost'
PORT = 50000

s = sock.socket(sock.AF_INET, sock.SOCK_STREAM) # CONEXÃO TCP
s.bind((HOST, PORT))
s.listen()

print('Aguardando conexão de clientes...')

conn, addr = s.accept()

print('Conectado em:', addr)

while True:
    data = conn.recv(1024)
    if not data:
        print('Conexão encerrada pelo cliente.')
        conn.close()
        break
    conn.sendall(data)
