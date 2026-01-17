import socket as sock

# Código criado referente ao curso de Redes de Computadores da Bóson Treinamentos com a prática do Módulo Socket em Python.

HOST = 'localhost'
PORT = 50000

s = sock.socket(sock.AF_INET, sock.SOCK_STREAM)
s.connect((HOST, PORT))

s.sendall(str.encode('Olá Servidor, me escuta ai!'))

data = s.recv(1024)

print('Mensagem ecoada:', data.decode())