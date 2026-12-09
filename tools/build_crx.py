#!/usr/bin/env python3
"""Build a signed CRX3 from src/ with a given version.
usage: build_crx.py <version> <key.pem> <repo owner/name> <outdir> [tag, default = version]"""
import sys, os, json, struct, hashlib, zipfile, shutil, tempfile
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding

def varint(n):
    out = b""
    while True:
        b = n & 0x7F; n >>= 7
        out += bytes([b | (0x80 if n else 0)])
        if not n: return out

def field(num, data):  # length-delimited protobuf field
    return varint((num << 3) | 2) + varint(len(data)) + data

def main(version, keyfile, repo, outdir, tag=None):
    tag = tag or version
    key = serialization.load_pem_private_key(open(keyfile, "rb").read(), None)
    pub = key.public_key().public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
    crx_id = hashlib.sha256(pub).digest()[:16]
    ext_id = "".join(chr(ord("a") + (b >> 4)) + chr(ord("a") + (b & 15)) for b in crx_id)
    src = os.path.join(os.path.dirname(__file__), "..", "src")
    m = json.load(open(os.path.join(src, "manifest.json")))
    m["version"] = version
    m["update_url"] = f"https://github.com/{repo}/releases/latest/download/updates.xml"
    tmp = tempfile.mkdtemp()
    zpath = os.path.join(tmp, "e.zip")
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("manifest.json", json.dumps(m, indent=2))
        for f in sorted(os.listdir(src)):
            if f != "manifest.json":
                z.write(os.path.join(src, f), f)
    zdata = open(zpath, "rb").read()
    signed_data = field(1, crx_id)
    to_sign = b"CRX3 SignedData\x00" + struct.pack("<I", len(signed_data)) + signed_data + zdata
    sig = key.sign(to_sign, padding.PKCS1v15(), hashes.SHA256())
    proof = field(1, pub) + field(2, sig)
    header = field(2, proof) + field(10000, signed_data)
    os.makedirs(outdir, exist_ok=True)
    name = f"test-{version}.crx"
    with open(os.path.join(outdir, name), "wb") as f:
        f.write(b"Cr24" + struct.pack("<II", 3, len(header)) + header + zdata)
    shutil.copy(zpath, os.path.join(outdir, f"test-{version}.zip"))
    xml = f"""<?xml version='1.0' encoding='UTF-8'?>
<gupdate xmlns='http://www.google.com/update2/response' protocol='2.0'>
  <app appid='{ext_id}'>
    <updatecheck codebase='https://github.com/{repo}/releases/download/{tag}/{name}' version='{version}' />
  </app>
</gupdate>
"""
    open(os.path.join(outdir, f"updates-{version}.xml"), "w").write(xml)
    print(ext_id)

main(*sys.argv[1:6])
