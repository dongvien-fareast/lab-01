import tkinter as tk
from tkinter import scrolledtext, messagebox
import hashlib
from Crypto.Hash import SHA3_256

# Hàm MD5 tự viết (từ md5_hash.py)
def left_rotate(value, shift):
    return ((value << shift) | (value >> (32 - shift))) & 0xFFFFFFFF

def custom_md5(message):
    a = 0x67452301
    b = 0xEFCDAB89
    c = 0x98BADCFE
    d = 0x10325476

    original_length = len(message)
    message += b'\x80'
    while len(message) % 64 != 56:
        message += b'\x00'
    message += original_length.to_bytes(8, 'little')

    for i in range(0, len(message), 64):
        block = message[i:i+64]
        words = [int.from_bytes(block[j:j+4], 'little') for j in range(0, 64, 4)]
        a0, b0, c0, d0 = a, b, c, d

        for j in range(64):
            if j < 16:
                f = (b & c) | ((~b) & d)
                g = j
            elif j < 32:
                f = (d & b) | ((~d) & c)
                g = (5*j + 1) % 16
            elif j < 48:
                f = b ^ c ^ d
                g = (3*j + 5) % 16
            else:
                f = c ^ (b | (~d))
                g = (7*j) % 16

            temp = d
            d = c
            c = b
            b = b + left_rotate((a + f + 0x5A827999 + words[g]) & 0xFFFFFFFF, 3)
            a = temp

        a = (a + a0) & 0xFFFFFFFF
        b = (b + b0) & 0xFFFFFFFF
        c = (c + c0) & 0xFFFFFFFF
        d = (d + d0) & 0xFFFFFFFF

    return '{:08x}{:08x}{:08x}{:08x}'.format(a, b, c, d)

class HashAppUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Chương trình Hàm Băm (Hash Algorithms UI)")
        self.root.geometry("820x420")

        main_frame = tk.Frame(root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        main_frame.columnconfigure(0, weight=0, minsize=260)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(0, weight=1)

        left_frame = tk.Frame(main_frame)
        left_frame.grid(row=0, column=0, sticky="ns", padx=(0, 10))

        tk.Label(left_frame, text="Nhập chuỗi văn bản cần băm:", font=("Arial", 10, "bold")).pack(anchor="w")

        self.input_entry = tk.Entry(left_frame, font=("Arial", 11))
        self.input_entry.pack(fill=tk.X, pady=(5, 8))
        self.input_entry.bind("<Return>", lambda event: self.calculate_all_hashes())

        btn_frame_top = tk.Frame(left_frame)
        btn_frame_bottom = tk.Frame(left_frame)
        btn_frame_top.pack(side=tk.TOP, pady=(4, 2), fill=tk.X)
        btn_frame_bottom.pack(side=tk.TOP, pady=(2, 4), fill=tk.X)

        tk.Button(btn_frame_top, text="MD5", command=lambda: self.calculate_single("MD5_CUSTOM")).pack(side=tk.LEFT, padx=2)
        tk.Button(btn_frame_top, text="MD5(Lib)", command=lambda: self.calculate_single("MD5_LIB")).pack(side=tk.LEFT, padx=2)
        tk.Button(btn_frame_top, text="SHA-256", command=lambda: self.calculate_single("SHA256")).pack(side=tk.LEFT, padx=2)
        tk.Button(btn_frame_bottom, text="SHA-3", command=lambda: self.calculate_single("SHA3")).pack(side=tk.LEFT, padx=2)
        tk.Button(btn_frame_bottom, text="BLAKE2", command=lambda: self.calculate_single("BLAKE2")).pack(side=tk.LEFT, padx=2)

        self.result_area = scrolledtext.ScrolledText(main_frame, wrap=tk.WORD, font=("Consolas", 10))
        self.result_area.grid(row=0, column=1, sticky="nsew")

    def get_hashes(self, text):
        data = text.encode('utf-8')
        return {
            "MD5 (Không dùng thư viện)": custom_md5(data),
            "MD5 (Thư viện hashlib)": hashlib.md5(data).hexdigest(),
            "SHA-256": hashlib.sha256(data).hexdigest(),
            "SHA-3 (256-bit)": SHA3_256.new(data).hexdigest(),
            "BLAKE2 (512-bit)": hashlib.blake2b(data, digest_size=64).hexdigest()
        }

    def calculate_all_hashes(self):
        text = self.input_entry.get()
        if not text:
            messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập chuỗi văn bản cần băm!")
            return
        hashes = self.get_hashes(text)
        self.result_area.delete(1.0, tk.END)
        self.result_area.insert(tk.END, f"Chuỗi gốc: {text}\n" + "="*60 + "\n\n")
        for name, val in hashes.items():
            self.result_area.insert(tk.END, f"[{name}]:\n{val}\n\n")

    def calculate_single(self, algo):
        text = self.input_entry.get()
        if not text:
            messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập chuỗi văn bản cần băm!")
            return
        data = text.encode('utf-8')
        mapping = {
            "MD5_CUSTOM": ("MD5 (Không dùng thư viện)", custom_md5(data)),
            "MD5_LIB": ("MD5 (Thư viện hashlib)", hashlib.md5(data).hexdigest()),
            "SHA256": ("SHA-256", hashlib.sha256(data).hexdigest()),
            "SHA3": ("SHA-3 (256-bit)", SHA3_256.new(data).hexdigest()),
            "BLAKE2": ("BLAKE2 (512-bit)", hashlib.blake2b(data, digest_size=64).hexdigest()),
        }
        name, val = mapping[algo]
        self.result_area.delete(1.0, tk.END)
        self.result_area.insert(tk.END, f"Chuỗi gốc: {text}\n\n[{name}]:\n{val}")

if __name__ == "__main__":
    root = tk.Tk()
    app = HashAppUI(root)
    root.mainloop()
