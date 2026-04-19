import tkinter as tk
import socket
import threading

class P2PChat:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("P2P Chat")
        
        # GUI Elements
        self.chat_box = tk.Text(self.window, state='disabled')
        self.msg_entry = tk.Entry(self.window, width=50)
        self.send_btn = tk.Button(self.window, text="Send", command=self.send_message)
        self.ip_entry = tk.Entry(self.window, width=15)
        self.connect_btn = tk.Button(self.window, text="Connect", command=self.start_connection)
               # Layout
        self.chat_box.pack(pady=10)
        self.msg_entry.pack(side=tk.LEFT, padx=5)
        self.send_btn.pack(side=tk.LEFT)
        self.ip_entry.pack(side=tk.RIGHT, padx=5)
        self.connect_btn.pack(side=tk.RIGHT)
        
        # Network Setup
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.bind(('0.0.0.0', 5000))
        self.peer_ip = None
        
        # Start receive thread
        threading.Thread(target=self.receive_messages, daemon=True).start()
        
        self.window.mainloop()
    
   def start_connection(self):
        self.peer_ip = self.ip_entry.get()
        self.display_message(f"Connected to {self.peer_ip}")
    
    def send_message(self):
        message = self.msg_entry.get()
        if message and self.peer_ip:
            self.sock.sendto(message.encode(), (self.peer_ip, 5000))
            self.display_message(f"You: {message}")
            self.msg_entry.delete(0, tk.END)
    
    def receive_messages(self):
        while True:
            try:
                data, addr = self.sock.recvfrom(1024)
                self.display_message(f"{addr[0]}: {data.decode()}")
            except:
                break
    
 def display_message(self, message):
        self.chat_box.config(state='normal')
        self.chat_box.insert(tk.END, message + "\n")
        self.chat_box.config(state='disabled')
        self.chat_box.see(tk.END)

# Run the chat app
if __name__ == "__main__":
    P2PChat()

