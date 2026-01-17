import socket
import threading

DATA = 16
format = 'utf-8'
port = 5050
device_name = socket.gethostname()
server_ip = socket.gethostbyname(device_name)
server_socket_address = (server_ip, port)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(server_socket_address)

server.listen()
print("Server is  listening........")

def client_handle(server_socket, client_add):
    print("Connected to", client_add)
    connected = True
    
    while connected:
        upcoming_message_length = server_socket.recv(DATA).decode(format)
        
        if not upcoming_message_length.strip():
            print("Client disconnected abruptly", client_add)
            break
        print("Upcoming message length is", upcoming_message_length)
        message_length = int(upcoming_message_length.strip())
        message = server_socket.recv(message_length).decode(format)
        
        if message.lower() == 'disconnect':
            print("Disconnected with", client_add)
            connected = False
        else:
            hours = int(message)
            salary = 0
            if hours <= 40: salary = hours * 200
            elif hours > 40: salary = 8000 + (hours - 40) * 300

        server_socket.send(f"Your salary is: {salary}".encode(format))            
        print("Recieved:", message)
        
    server_socket.close()

while True:
    server_socket, client_add = server.accept()
    thread = threading.Thread(target=client_handle, args=(server_socket, client_add))
    thread.start()