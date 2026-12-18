# A fake ESC/POS network printer: every connection is saved to /out/ticket-N.bin
import socket, itertools
s = socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(("0.0.0.0", 9100)); s.listen(5)
for n in itertools.count(1):
    c, _ = s.accept(); data = b""
    while chunk := c.recv(65536): data += chunk
    c.close(); open(f"/out/ticket-{n}.bin", "wb").write(data); print("ticket", n, len(data), flush=True)
