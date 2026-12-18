import tkinter as tk
from tkinter import scrolledtext, messagebox
from cryptography.hazmat.primitives import serialization
import os

class DHClientUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Diffie-Hellman Client UI")
        self.root.geometry("520x380")

        top_frame = tk.Frame(root)
        top_frame.pack(side=tk.TOP, padx=10, pady=10, fill=tk.X)

        self.btn_derive = tk.Button(
            top_frame,
            text="Tính Shared Secret",
            font=("Arial", 10, "bold"),
            command=self.derive_secret
        )
        self.btn_derive.pack(side=tk.LEFT, fill=tk.X)

        self.status_label = tk.Label(top_frame, text="Trạng thái: Chờ đọc khóa từ Server", fg="blue", font=("Arial", 9))
        self.status_label.pack(side=tk.RIGHT, pady=(5, 0), anchor="w")

        self.secret_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Consolas", 10))
        self.secret_area.pack(padx=10, pady=(0, 10), fill=tk.BOTH, expand=True)

    def derive_secret(self):
        if not os.path.exists("server_public_key.pem"):
            messagebox.showwarning("Thiếu file", "Không tìm thấy 'server_public_key.pem'!\nHãy chạy Server UI và bấm tạo khóa trước.")
            return

        try:
            with open("server_public_key.pem", "rb") as f:
                server_public_key = serialization.load_pem_public_key(f.read())

            parameters = server_public_key.parameters()
            private_key = parameters.generate_private_key()
            shared_secret = private_key.exchange(server_public_key)

            self.secret_area.delete(1.0, tk.END)
            self.secret_area.insert(tk.END, f"Shared Secret (Hex):\n{shared_secret.hex()}")
            self.status_label.config(text="Trạng thái: Tính toán khóa bí mật chung thành công!", fg="green")
        except Exception as e:
            messagebox.showerror("Lỗi", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    app = DHClientUI(root)
    root.mainloop()
