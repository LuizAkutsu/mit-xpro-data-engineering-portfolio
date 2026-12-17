"""TCP stream client: reads a byte stream in small chunks and reassembles
length-prefixed messages (see streamServer.py)."""
import os
import socket

HEADER = 10
HOST = os.environ.get("STREAM_HOST", "localhost")
PORT = int(os.environ.get("STREAM_PORT", "7000"))
CHUNK = 16  # deliberately small to exercise reassembly


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as ws:
        ws.connect((HOST, PORT))
        buffer = ""
        while True:
            chunk = ws.recv(CHUNK).decode("utf-8")
            if not chunk:
                break
            buffer += chunk
            while len(buffer) >= HEADER:
                size = int(buffer[:HEADER])
                if len(buffer) < HEADER + size:
                    break
                print(f"M: {buffer[HEADER:HEADER + size]}")
                buffer = buffer[HEADER + size:]


if __name__ == "__main__":
    main()
