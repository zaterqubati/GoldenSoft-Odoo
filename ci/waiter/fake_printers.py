"""Two ESC/POS printers on the network (ports 9100 kitchen, 9101 receipt): they count what they get."""
import socket, sys, threading, time

def serve(port):
    s = socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind(("0.0.0.0", port)); s.listen(20)
    while True:
        c, addr = s.accept()
        data = b""
        c.settimeout(5)
        try:
            while True:
                chunk = c.recv(65536)
                if not chunk:
                    break
                data += chunk
        except Exception:  # noqa: BLE001
            pass
        c.close()
        if data:
            with open(f"out/printer_{port}.log", "a") as f:
                f.write(f"{time.strftime('%H:%M:%S')} {addr[0]} {len(data)} bytes raster={b'GS v 0'.replace(b' ', b'') in data or bytes([0x1d, 0x76, 0x30]) in data} cut={bytes([0x1d, 0x56]) in data}\n")

for p in (9100, 9101):
    threading.Thread(target=serve, args=(p,), daemon=True).start()
while True:
    time.sleep(3600)
