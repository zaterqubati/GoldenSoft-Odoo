"""The app's JavaScript Ed25519 must give byte-for-byte the signatures of python cryptography."""
import os, subprocess, sys
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives import serialization
here = os.path.dirname(os.path.abspath(__file__))
for i in range(25):
    k = Ed25519PrivateKey.generate()
    seed = k.private_bytes(serialization.Encoding.Raw, serialization.PrivateFormat.Raw, serialization.NoEncryption())
    msg = os.urandom(i * 11 + 1)
    pub = k.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    out = subprocess.run(["node", os.path.join(here, "test_ed25519.js"), seed.hex(), msg.hex()],
                         capture_output=True, text=True, check=True).stdout.split()
    assert out[0] == pub.hex() and out[1] == k.sign(msg).hex() and out[2] == "true" and out[3] == "false", i
print("Ed25519 identical to python cryptography: 25/25")
