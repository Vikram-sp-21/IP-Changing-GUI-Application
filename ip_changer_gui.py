import os
import time
import threading
import tkinter as tk
from tkinter import ttk, messagebox

running = False  # Global flag to control the IP change loop

def change_ip(interval, log_output):
    global running
    while running:
        log_output.insert(tk.END, "[+] Releasing IP...\n")
        os.system("ipconfig /release")
        time.sleep(3)

        log_output.insert(tk.END, "[+] Renewing IP...\n")
        os.system("ipconfig /renew")
        time.sleep(5)

        log_output.insert(tk.END, "[+] Current IP:\n")
        os.system("ipconfig | findstr IPv4 > tmp_ip.txt")

        with open("tmp_ip.txt", "r") as f:
            for line in f.readlines():
                log_output.insert(tk.END, line)

        os.remove("tmp_ip.txt")

        log_output.insert(tk.END, f"[i] Waiting {interval} seconds...\n\n")
        log_output.see(tk.END)
        time.sleep(interval)

def start_rotation(interval_entry, log_output):
    global running
    if running:
        messagebox.showinfo("Info", "Already running!")
        return

    try:
        interval = int(interval_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Interval must be an integer.")
        return

    running = True
    threading.Thread(target=change_ip, args=(interval, log_output), daemon=True).start()

def stop_rotation():
    global running
    running = False
    messagebox.showinfo("Info", "IP rotation stopped.")

# GUI setup
root = tk.Tk()
root.title("Windows IP Auto Changer")
root.geometry("500x400")

frame = ttk.Frame(root, padding=10)
frame.pack(fill=tk.BOTH, expand=True)

ttk.Label(frame, text="Interval between changes (seconds):").pack(anchor="w")
interval_entry = ttk.Entry(frame)
interval_entry.insert(0, "60")
interval_entry.pack(fill=tk.X)

ttk.Button(frame, text="Start", command=lambda: start_rotation(interval_entry, log_output)).pack(pady=5)
ttk.Button(frame, text="Stop", command=stop_rotation).pack()

log_output = tk.Text(frame, height=15)
log_output.pack(fill=tk.BOTH, expand=True, pady=10)

root.mainloop()
