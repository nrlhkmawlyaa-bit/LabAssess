
from pwdlib import PasswordHash


class PengelolaPassword:

    def __init__(self):
        self._password_hasher = PasswordHash.recommended()

    def buat_hash(self, password: str) -> str:

        if not password:
            raise ValueError("Password tidak boleh kosong.")

        return self._password_hasher.hash(password)

    def verifikasi(
        self,
        password_asli: str,
        password_hash: str,
    ) -> bool:

        if not password_asli or not password_hash:
            return False

        return self._password_hasher.verify(
            password_asli,
            password_hash,
        )


# Instance yang digunakan bersama oleh layanan aplikasi
pengelola_password = PengelolaPassword()
