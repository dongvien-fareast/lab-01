import tkinter as tk
from tkinter import scrolledtext, messagebox
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Util.Padding import pad, unpad
import socket
import threading

class ChatClientUI:
    def __init__(self, root):
        self.root = root
        self.root.title("AES + RSA Socket Chat Client")
        self.root.geometry("450x420")
        
        main_frame = tk.Frame(root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        left_frame = tk.Frame(main_frame)
        left_frame.grid(row=0, column=0, sticky="ns", padx=(0, 10))


        self.msg_entry = tk.Entry(left_frame, font=("Arial", 11))
        self.msg_entry.pack(side=tk.TOP, fill=tk.X, expand=True, padx=(0, 5))
        self.msg_entry.bind("<Return>", lambda event: self.send_message())

        self.send_btn = tk.Button(left_frame, text="Gửi", width=10, command=self.send_message)
        self.send_btn.pack(side=tk.BOTTOM)

        self.chat_area = scrolledtext.ScrolledText(main_frame, wrap=tk.WORD, state='disabled', font=("Arial", 10))
        self.chat_area.grid(row=0, column=1, sticky="nsew")
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.connect_server()

    def append_chat(self, text):
        self.chat_area.config(state='normal')
        self.chat_area.insert(tk.END, text + "\n")
        self.chat_area.see(tk.END)
        self.chat_area.config(state='disabled')

    def connect_server(self):
        try:
            self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.client_socket.connect(('localhost', 12345))

            self.client_key = RSA.generate(2048)
            self.server_public_key = RSA.import_key(self.client_socket.recv(2048))
            self.client_socket.send(self.client_key.publickey().export_key(format='PEM'))

            encrypted_aes_key = self.client_socket.recv(2048)
            cipher_rsa = PKCS1_OAEP.new(self.client_key)
            self.aes_key = cipher_rsa.decrypt(encrypted_aes_key)

            self.append_chat("[Hệ thống] Đã kết nối và trao đổi khóa AES/RSA thành công!")
            threading.Thread(target=self.receive_messages, daemon=True).start()
        except Exception as e:
            messagebox.showerror("Lỗi kết nối", f"Không thể kết nối tới Server:\n{e}")
            self.root.destroy()

    def encrypt_message(self, key, message):
        cipher = AES.new(key, AES.MODE_CBC)
        ciphertext = cipher.encrypt(pad(message.encode(), AES.block_size))
        return cipher.iv + ciphertext

    def decrypt_message(self, key, encrypted_message):
        iv = encrypted_message[:AES.block_size]
        ciphertext = encrypted_message[AES.block_size:]
        cipher = AES.new(key, AES.MODE_CBC, iv)
        decrypted_message = unpad(cipher.decrypt(ciphertext), AES.block_size)
        return decrypted_message.decode()

    def receive_messages(self):
        while True:
            try:
                encrypted_message = self.client_socket.recv(1024)
                if not encrypted_message:
                    break
                decrypted_message = self.decrypt_message(self.aes_key, encrypted_message)
                self.append_chat(f"Người khác: {decrypted_message}")
            except:
                break

    def send_message(self):
        message = self.msg_entry.get().strip()
        if not message:
            return
        self.msg_entry.delete(0, tk.END)
        self.append_chat(f"Bạn: {message}")
        encrypted_message = self.encrypt_message(self.aes_key, message)
        self.client_socket.send(encrypted_message)
        if message == "exit":
            self.on_closing()

    def on_closing(self):
        try:
            self.client_socket.send(self.encrypt_message(self.aes_key, "exit"))
            self.client_socket.close()
        except:
            pass
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = ChatClientUI(root)
    root.mainloop()
