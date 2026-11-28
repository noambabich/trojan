import os
import socket
import ssl



def generate_new_key(client_ip):
  random_key = os.urandom(32) # 32 bytes for 256-bit key
  with open("C:/Users/HOME/Desktop/keys/{}".format(client_ip),"wb") as key_file:
    key_file.write(random_key)
  return random_key


def read_existing_key(client_ip):
  with open("C:/Users/HOME/Desktop/keys/{}".format(client_ip),"rb") as key_file:
    key = key_file.read()
  return key



sock = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
sock.bind(("127.0.0.1",60005))
sock.listen(1)

print ("server is listening")

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile="server.crt", keyfile="server.key")
while True:
  connection,address = sock.accept()
  with context.wrap_socket(connection, server_side=True) as ssl_connection:
    ip, port = ssl_connection.getpeername()
    random_key = generate_new_key(ip)
    ssl_connection.sendall(random_key)

  random_key = generate_new_key(ip)
  # random_key = read_existing_key(client_ip=ip) -------- for the decryption
  



