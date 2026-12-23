import socket

def start_client():
    host = '127.0.0.1'
    port = 65432

    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((host, port))
        client_socket.sendall("Connected...".encode('utf-8'))

        data = client_socket.recv(1024).decode('utf-8')
        print(f"Received from server: {data}")

    except Exception as e:
        print(f"An error occurred: {e}")

    finally:
        client_socket.close()


if __name__ == "__main__":
    start_client()