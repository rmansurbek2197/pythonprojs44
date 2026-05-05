import socket
import os

def send_file(host, port, filename):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((host, port))
    sock.send(filename.encode())
    with open(filename, 'rb') as f:
        data = f.read(1024)
        while data:
            sock.send(data)
            data = f.read(1024)
    sock.close()

def receive_file(host, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind((host, port))
    sock.listen(1)
    conn, addr = sock.accept()
    filename = conn.recv(1024).decode()
    with open(filename, 'wb') as f:
        data = conn.recv(1024)
        while data:
            f.write(data)
            data = conn.recv(1024)
    conn.close()
    sock.close()

def main():
    host = '127.0.0.1'
    port = 12345
    filename = 'example.txt'
    send_file(host, port, filename)
    receive_file(host, port)

def create_server(host, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind((host, port))
    sock.listen(1)
    print('Server is listening...')
    conn, addr = sock.accept()
    print('Connected by', addr)
    data = conn.recv(1024)
    print('Received', data.decode())
    conn.send(data)
    conn.close()
    sock.close()

def create_client(host, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((host, port))
    data = 'Hello, server!'
    sock.send(data.encode())
    response = sock.recv(1024)
    print('Received', response.decode())
    sock.close()

if __name__ == '__main__':
    host = '127.0.0.1'
    port = 12345
    create_server(host, port)
    create_client(host, port)
    main()