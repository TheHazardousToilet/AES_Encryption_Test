import socket, threading, os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives import hashes, serialization
from tkinter import *
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText

mode_set = input("Client or Host: ")

if mode_set.lower() == "client":
    ip_address = input("Input target IP address: ")

elif mode_set.lower() == "host":
    hostname = socket.gethostname()
    ip_address = socket.gethostbyname(hostname)

port = int(input("Input target port: "))
socket_bind = socket.socket(socket.AF_INET, 
                            socket.SOCK_STREAM)

def Toggle_ScrolledText(Text_Area, 
                        Text):
    Text_Area.configure(state='normal')
    Text_Area.insert(END, 
                     Text+"\n")
    Text_Area.configure(state='disabled')

def submit_input():
    # Retrieve text from the entry widget
    user_text = input_box.get()
    Toggle_ScrolledText(text_area_send, 
                        user_text,
                        socket_bind)

def message_input_host(message_var, 
                        message_addr):
    with message_var:
        print(f"Connected by {message_addr}")
        while True:
            data = message_var.recv(1024)
            if data:
                Toggle_ScrolledText(text_area_recieve, f"Client says: {data.decode()}")

def message_input_client(message_var):
    while True:
        response = message_var.recv(1024)
        if response:
            Toggle_ScrolledText(text_area_recieve, f"Host said: {response.decode()}")

root = Tk()

text_area_send = ScrolledText(root, 
                           width=25, 
                           height=10, 
                           wrap=WORD)
text_area_send.pack(padx=10, 
                 pady=10, 
                 side=LEFT, 
                 fill=Y, 
                 expand=True)
text_area_send.configure(state='disabled')
text_area_recieve = ScrolledText(root, 
                           width=25, 
                           height=10, 
                           wrap=WORD)
text_area_recieve.pack(padx=10, 
                 pady=10, 
                 side=RIGHT, 
                 fill=Y, 
                 expand=True)
text_area_recieve.configure(state='disabled')

input_box = Entry(root)
input_box.pack()

btn = Button(root, 
                text="Submit", 
                command=submit_input)
btn.pack()

if mode_set.lower() == "client":
    socket_bind.connect((ip_address, 
                         port))
    com_thread = threading.Thread(target=message_input_client,
                                  args=(socket_bind,),
                                  daemon=True)
    com_thread.start()
    while True:
        message = input("Input message data: ")
        socket_bind.sendall(message.encode())

elif mode_set.lower() == "host":
    socket_bind.bind((ip_address, 
                      port))
    socket_bind.listen()
    print("Listening for others...")
    conn, addr = socket_bind.accept()
    socket_bind = conn
    com_thread = threading.Thread(target=message_input_host, 
                                  args=(socket_bind, 
                                        addr),
                                  daemon=True)
    com_thread.start()
    while True:
        message = input("\nInput message data: ")
        conn.sendall(message.encode())

root.mainloop()
    
try:
    socket_bind.shutdown(socket.SHUT_RDWR)
finally:
    socket_bind.close()