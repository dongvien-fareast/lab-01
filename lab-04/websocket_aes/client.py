import tornado.ioloop
import tornado.websocket
import threading

class AESWebSocketClient:
    def __init__(self, io_loop):
        self.connection = None
        self.io_loop = io_loop

    def start(self):
        tornado.websocket.websocket_connect(
            url="ws://localhost:8888/websocket/",
            callback=self.on_connect,
            on_message_callback=self.on_message,
            ping_interval=10,
            ping_timeout=30,
        )

    def on_connect(self, future):
        try:
            self.connection = future.result()
            print("Connected to server! Type a message and press Enter ('exit' to quit).")
            threading.Thread(target=self.input_loop, daemon=True).start()
        except Exception as e:
            print(f"Connection failed: {e}")
            self.io_loop.stop()

    def input_loop(self):
        while True:
            msg = input("Enter message to encrypt: ")
            if msg.lower() == "exit":
                self.io_loop.add_callback(self.close_client)
                break
            if self.connection:
                self.io_loop.add_callback(self.connection.write_message, msg)

    def on_message(self, message):
        if message is None:
            print("Server disconnected.")
            self.io_loop.stop()
            return
        print(f"\n[Server AES Encrypted Result]: {message}\nEnter message to encrypt: ", end="", flush=True)

    def close_client(self):
        if self.connection:
            self.connection.close()
        self.io_loop.stop()

def main():
    io_loop = tornado.ioloop.IOLoop.current()
    client = AESWebSocketClient(io_loop)
    io_loop.add_callback(client.start)
    io_loop.start()

if __name__ == "__main__":
    main()
