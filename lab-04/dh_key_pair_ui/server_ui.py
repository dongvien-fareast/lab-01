import tkinter as tk
from tkinter import scrolledtext, messagebox
from cryptography.hazmat.primitives.asymmetric import dh
from cryptography.hazmat.primitives import serialization
import threading

class DHServerUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Diffie-Hellman Server UI")
        self.root.geometry("520x380")

        top_frame = tk.Frame(root)
        top_frame.pack(side=tk.TOP, padx=10, pady=10, fill=tk.X)

        self.btn_generate = tk.Button(
            top_frame,
            text="Xuất Server Public Key",
            font=("Arial", 10, "bold"),
            command=self.start_generate
        )
        self.btn_generate.pack(side=tk.LEFT, fill=tk.X)

        self.status_label = tk.Label(top_frame, text="Trạng thái: Sẵn sàng", fg="blue", font=("Arial", 9))
        self.status_label.pack(side=tk.RIGHT,pady=(5, 0), anchor="w")

        self.pem_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Consolas", 9))
        self.pem_area.pack(padx=10, pady=(0, 10), fill=tk.BOTH, expand=True)

    def start_generate(self):
        self.btn_generate.config(state='disabled')
        self.status_label.config(text="Trạng thái: Đang tạo (vui lòng đợi vài giây)...", fg="orange")
        threading.Thread(target=self.generate_key, daemon=True).start()

    def generate_key(self):
        try:
            parameters = dh.generate_parameters(generator=2, key_size=2048)
            private_key = parameters.generate_private_key()
            public_key = private_key.public_key()

            pem_bytes = public_key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo
            )

            with open("server_public_key.pem", "wb") as f:
                f.write(pem_bytes)

            self.root.after(0, self.update_success, pem_bytes.decode())
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Lỗi", str(e)))
            self.root.after(0, lambda: self.btn_generate.config(state='normal'))

    def update_success(self, pem_text):
        self.pem_area.delete(1.0, tk.END)
        self.pem_area.insert(tk.END, pem_text)
        self.status_label.config(text="Trạng thái: Thành công! Kiểm tra file 'server_public_key.pem'.", fg="green")
        self.btn_generate.config(state='normal')

if __name__ == "__main__":
    root = tk.Tk()
    app = DHServerUI(root)
    root.mainloop()
