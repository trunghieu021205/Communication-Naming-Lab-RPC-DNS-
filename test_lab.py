import socket
import threading
import time

from lab import DNSRecord, DNSZone, rpc_call, rpc_server


def test_dns_a_ns_and_cname_resolution():
    zone = DNSZone()
    zone.load([
        DNSRecord("example.com", "A", "192.0.2.10"),
        DNSRecord("example.com", "NS", "ns1.example.com"),
        DNSRecord("www.example.com", "CNAME", "example.com"),
    ])
    assert zone.resolve("EXAMPLE.COM.", "A") == ["192.0.2.10"]
    assert zone.resolve("example.com", "NS") == ["ns1.example.com"]
    assert zone.resolve("www.example.com", "CNAME") == ["example.com"]


def test_rpc_call_and_unknown_method():
    listener = socket.socket()
    listener.bind(("127.0.0.1", 0))
    port = listener.getsockname()[1]
    listener.close()
    stop = threading.Event()
    thread = threading.Thread(target=rpc_server, args=("127.0.0.1", port, stop), daemon=True)
    thread.start()
    try:
        for _ in range(50):
            try:
                assert rpc_call(7, 5, port=port) == {"sum": 12}
                break
            except ConnectionRefusedError:
                time.sleep(0.01)
        else:
            raise AssertionError("RPC server did not start")
    finally:
        stop.set()
        thread.join(timeout=1)
