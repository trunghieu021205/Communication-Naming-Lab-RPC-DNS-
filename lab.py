import json
import socket
import threading
from dataclasses import dataclass


@dataclass(frozen=True)
class DNSRecord:
    name: str
    record_type: str
    value: str
    ttl: int = 300


class DNSZone:
    def __init__(self):
        self._records = {}

    def load(self, records):
        for record in records:
            key = (record.name.rstrip(".").lower(), record.record_type.upper())
            self._records.setdefault(key, []).append(record)

    def resolve(self, name, record_type="A"):
        key = (name.rstrip(".").lower(), record_type.upper())
        return [record.value for record in self._records.get(key, [])]


def _read_line(connection):
    chunks = []
    while True:
        chunk = connection.recv(4096)
        if not chunk:
            break
        chunks.append(chunk)
        if b"\n" in chunk:
            break
    return b"".join(chunks).split(b"\n", 1)[0]


def rpc_server(host="127.0.0.1", port=5002, stop_event=None):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((host, port))
        server.listen()
        server.settimeout(0.1)
        while stop_event is None or not stop_event.is_set():
            try:
                connection, _ = server.accept()
            except socket.timeout:
                continue
            with connection:
                try:
                    request = json.loads(_read_line(connection).decode("utf-8"))
                    if request.get("method") != "add":
                        result = {"error": "unknown method"}
                    else:
                        result = {"sum": request["a"] + request["b"]}
                except (UnicodeDecodeError, json.JSONDecodeError, KeyError, TypeError):
                    result = {"error": "invalid request"}
                connection.sendall(json.dumps(result).encode("utf-8") + b"\n")


def rpc_call(a, b, host="127.0.0.1", port=5002):
    request = {"method": "add", "a": a, "b": b}
    with socket.create_connection((host, port), timeout=2) as client:
        client.sendall(json.dumps(request).encode("utf-8") + b"\n")
        response = _read_line(client)
    return json.loads(response.decode("utf-8"))


if __name__ == "__main__":
    zone = DNSZone()
    zone.load([
        DNSRecord("example.com", "A", "192.0.2.10"),
        DNSRecord("example.com", "NS", "ns1.example.com"),
        DNSRecord("www.example.com", "CNAME", "example.com"),
    ])
    print("DNS trace:", zone.resolve("example.com", "A"),
          zone.resolve("example.com", "NS"), zone.resolve("www.example.com", "CNAME"))
    stop = threading.Event()
    server_thread = threading.Thread(target=rpc_server, args=("127.0.0.1", 5002, stop), daemon=True)
    server_thread.start()
    print("RPC trace: add(7, 5) ->", rpc_call(7, 5))
    stop.set()
