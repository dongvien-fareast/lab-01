import tornado.ioloop
import tornado.web
import tornado.websocket
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad

AES_KEY = get_random_bytes(16)

def encrypt_aes(message: str) -> str:
    cipher = AES.new(AES_KEY, AES.MODE_CBC)
    ciphertext = cipher.encrypt(pad(message.encode('utf-8'), AES.block_size))
    # Trả về dạng hex gồm IV + Ciphertext để dễ hiển thị qua WebSocket text
    return (cipher.iv + ciphertext).hex()

class AESWebSocketServer(tornado.websocket.WebSocketHandler):
    def open(self):
        print("Client connected!")

    def on_message(self, message):
        print(f"Received from client: {message}")
        encrypted_hex = encrypt_aes(message)
        print(f"Encrypted (AES Hex) & sending back: {encrypted_hex}")
        self.write_message(encrypted_hex)

    def on_close(self):
        print("Client disconnected!")

def main():
    app = tornado.web.Application(
        [(r"/websocket/", AESWebSocketServer)],
        websocket_ping_interval=10,
        websocket_ping_timeout=30,
    )
    app.listen(8888)
    print("AES WebSocket Server is running on ws://localhost:8888/websocket/ ...")
    tornado.ioloop.IOLoop.current().start()

if __name__ == "__main__":
    main()
