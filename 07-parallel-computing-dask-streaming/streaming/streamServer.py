"""TCP stream server: pushes length-prefixed messages to each client that connects.

Each message = 10-char header with the payload length + payload, so the client can
reassemble messages that TCP splits or merges across recv() calls.
"""
import os
import socket
import time

HEADER = 10
HOST = os.environ.get("STREAM_HOST", "localhost")
PORT = int(os.environ.get("STREAM_PORT", "7000"))


def frame(text: str) -> bytes:
    return bytes(f"{len(text):<{HEADER}}" + text, "utf-8")


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(5)
        print(f"Listening on {HOST}:{PORT}")
        while True:
            client, address = server.accept()
            print(f"Connection from {address}")
            with client:
                for i in range(20):
                    msg = f"event {i} at {time.time():.3f}"
                    client.send(frame(msg))
                    print(msg)
                    time.sleep(0.5)


if __name__ == "__main__":
    main()
