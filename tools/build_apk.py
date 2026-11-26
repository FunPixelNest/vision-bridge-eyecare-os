"""Repackage the EyeCare OS WebView APK with a new HTML asset and sign it with APK Signature Scheme v2."""
import hashlib, struct, sys, zipfile, io, datetime, os
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding

orig_apk, new_html, out_apk, key_dir = sys.argv[1:5]

# ---- 1. build unsigned zip (same entries, new asset) ----
buf = io.BytesIO()
with zipfile.ZipFile(orig_apk) as src, zipfile.ZipFile(buf, "w") as dst:
    for info in src.infolist():
        if info.filename.startswith("META-INF/"):
            continue
        data = open(new_html, "rb").read() if info.filename == "assets/eyecare.html" else src.read(info.filename)
        zi = zipfile.ZipInfo(info.filename, date_time=(1980, 1, 1, 0, 0, 0))
        zi.compress_type = zipfile.ZIP_DEFLATED
        zi.external_attr = 0o644 << 16
        dst.writestr(zi, data)
z = buf.getvalue()

# locate EOCD / central directory
eocd = z.rfind(b"PK\x05\x06")
cd_size, cd_off = struct.unpack_from("<II", z, eocd + 12)
entries, cd, eocd_bytes = z[:cd_off], z[cd_off:cd_off + cd_size], z[eocd:]

# ---- 2. key + self-signed certificate (reused if present) ----
os.makedirs(key_dir, exist_ok=True)
kp, cp = os.path.join(key_dir, "eyecare-key.pem"), os.path.join(key_dir, "eyecare-cert.der")
if os.path.exists(kp):
    key = serialization.load_pem_private_key(open(kp, "rb").read(), None)
    cert_der = open(cp, "rb").read()
else:
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "Vision Bridge EyeCare OS Demo"),
                      x509.NameAttribute(NameOID.ORGANIZATION_NAME, "Vision Bridge Eye Care Ventures"),
                      x509.NameAttribute(NameOID.COUNTRY_NAME, "IN")])
    now = datetime.datetime(2026, 1, 1, tzinfo=datetime.timezone.utc)
    cert = (x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key())
            .serial_number(x509.random_serial_number()).not_valid_before(now)
            .not_valid_after(now + datetime.timedelta(days=365 * 30)).sign(key, hashes.SHA256()))
    cert_der = cert.public_bytes(serialization.Encoding.DER)
    open(kp, "wb").write(key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
                                           serialization.NoEncryption()))
    open(cp, "wb").write(cert_der)
pub_der = key.public_key().public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)

# ---- 3. v2 content digest ----
CHUNK = 1 << 20
def chunks(b):
    return [b[i:i + CHUNK] for i in range(0, len(b), CHUNK)] or []
eocd_for_digest = bytearray(eocd_bytes)
struct.pack_into("<I", eocd_for_digest, 16, cd_off)  # offset of signing block == original CD offset
parts = chunks(entries) + chunks(cd) + chunks(bytes(eocd_for_digest))
chunk_digests = b"".join(hashlib.sha256(b"\xa5" + struct.pack("<I", len(c)) + c).digest() for c in parts)
top = hashlib.sha256(b"\x5a" + struct.pack("<I", len(parts)) + chunk_digests).digest()

ALGO = 0x0103  # RSASSA-PKCS1-v1_5 with SHA2-256
lp = lambda b: struct.pack("<I", len(b)) + b
digest_rec = struct.pack("<I", ALGO) + lp(top)
signed_data = lp(lp(digest_rec)) + lp(lp(cert_der)) + lp(b"")
sig = key.sign(signed_data, padding.PKCS1v15(), hashes.SHA256())
signer = lp(signed_data) + lp(lp(struct.pack("<I", ALGO) + lp(sig))) + lp(pub_der)
v2_value = lp(lp(signer))

pair = struct.pack("<I", 0x7109871A) + v2_value
pairs = struct.pack("<Q", len(pair)) + pair
block_size = len(pairs) + 8 + 16
block = struct.pack("<Q", block_size) + pairs + struct.pack("<Q", block_size) + b"APK Sig Block 42"

new_eocd = bytearray(eocd_bytes)
struct.pack_into("<I", new_eocd, 16, cd_off + len(block))
open(out_apk, "wb").write(entries + block + cd + bytes(new_eocd))
print("written", out_apk, len(entries + block + cd + new_eocd), "bytes; cert sha256", hashlib.sha256(cert_der).hexdigest()[:16])
