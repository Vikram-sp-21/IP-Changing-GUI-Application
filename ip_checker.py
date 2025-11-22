import tkinter as tk
import socket
import requests
import threading
import time

def get_local_ip():
    try:
        return socket.gethostbyname(socket.gethostname())
    except Exception:
        return "Unable to get local IP"

def get_public_ip():
    try:
        return requests.get('https://api.ipify.org').text
    except Exception:
        return "Unable to get public IP"

def update_ip_labels():
    while True:
        local_ip = get_local_ip()
        public_ip = get_public_ip()
        local_ip_var.set(f"Local IP: {local_ip}")
        public_ip_var.set(f"Public IP: {public_ip}")
        time.sleep(5)  # Update every 5 seconds

def start_updating():
    thread = threading.Thread(target=update_ip_labels, daemon=True)
    thread.start()

# GUI setup
app = tk.Tk()
app.title("Real-Time IP Address")
app.geometry("300x120")

local_ip_var = tk.StringVar()
public_ip_var = tk.StringVar()

tk.Label(app, textvariable=local_ip_var, font=("Arial", 12)).pack(pady=5)
tk.Label(app, textvariable=public_ip_var, font=("Arial", 12)).pack(pady=5)

start_updating()

app.mainloop()
