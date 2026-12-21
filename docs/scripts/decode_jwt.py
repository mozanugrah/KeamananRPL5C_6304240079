"""
decode_jwt.py - Membaca header dan payload JWT milik akun uji sendiri secara pasif
Sesuai Jobsheet 4 Langkah 3c (A04 Cryptographic Failures).
Catatan: Skrip ini hanya men-decode Base64URL tanpa memverifikasi, mengubah,
atau menyimpan token sesi pengguna. Jangan pernah mengunggah token aktif ke repositori.

Penggunaan:
    python decode_jwt.py <token_jwt_akun_uji>
"""
import base64
import json
import sys


def b64url_decode(segment: str) -> bytes:
    # JWT memakai base64url tanpa karakter padding '='; tambahkan sebelum decode
    segment += "=" * (-len(segment) % 4)
    return base64.urlsafe_b64decode(segment)


def main() -> None:
    if len(sys.argv) < 2:
        print("Penggunaan: python decode_jwt.py <token>")
        sys.exit(1)

    token = sys.argv[1].strip()
    header, payload, _signature = token.split(".")
    print("HEADER :", json.dumps(json.loads(b64url_decode(header)), indent=2))
    print("PAYLOAD:", json.dumps(json.loads(b64url_decode(payload)), indent=2))


if __name__ == "__main__":
    main()
