import socket
import threading

HOST="127.0.0.1"
PORT=5555
clients=[]

def broadcast(msg,conn):
    for client in clients:
        if client!=conn:
            try:
                client.send(msg)
            except:
                clients.remove(client)

def handle_client(conn,addr):
    print("Connected:",addr)
    while True:
        try:
            msg=conn.recv(1024)
            if not msg: break
            broadcast(msg,conn)
        except:
            break
    clients.remove(conn)
    conn.close()
    print("Disconnected:",addr)

def server():
    s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.bind((HOST,PORT))
    s.listen()
    print("Server started")
    while True:
        conn,addr=s.accept()
        clients.append(conn)
        threading.Thread(target=handle_client,args=(conn,addr),daemon=True).start()

def client():
    c=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    c.connect((HOST,PORT))
    def receive():
        while True:
            try:
                print(c.recv(1024).decode())
            except:
                break
    threading.Thread(target=receive,daemon=True).start()
    while True:
        msg=input()
        if msg.lower()=="exit":
            c.close()
            break
        c.send(msg.encode())

def main():
    print("1. Start Server")
    print("2. Start Client")
    choice=input("Choose: ").strip()
    if choice=="1":
        server()
    elif choice=="2":
        client()
    else:
        print("Invalid choice")

if __name__=="__main__":
    main()
