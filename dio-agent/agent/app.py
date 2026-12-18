import hashlib
import hmac
import secrets
import sqlite3


_SCRYPT_N = 2**14
_SCRYPT_R = 8
_SCRYPT_P = 1
_HASH_BYTES = 32
_SALT_BYTES = 16
_MAX_PASSWORD_BYTES = 1024


def gerar_credencial(password):
    """Gera (salt_hex, hash_hex) para armazenar na tabela usuarios."""
    if not isinstance(password, str):
        raise ValueError("A senha deve ser um texto")

    password_bytes = password.encode("utf-8")
    if not password_bytes or len(password_bytes) > _MAX_PASSWORD_BYTES:
        raise ValueError("A senha deve ter entre 1 e 1024 bytes")

    salt = secrets.token_bytes(_SALT_BYTES)
    password_hash = hashlib.scrypt(
        password_bytes,
        salt=salt,
        n=_SCRYPT_N,
        r=_SCRYPT_R,
        p=_SCRYPT_P,
        dklen=_HASH_BYTES,
        maxmem=64 * 1024 * 1024,
    )
    return salt.hex(), password_hash.hex()


def _senha_confere(password, salt_hex, hash_hex):
    if not isinstance(password, str):
        return False

    password_bytes = password.encode("utf-8")
    if not password_bytes or len(password_bytes) > _MAX_PASSWORD_BYTES:
        return False

    try:
        salt = bytes.fromhex(salt_hex)
        expected_hash = bytes.fromhex(hash_hex)
    except (TypeError, ValueError):
        return False

    if len(salt) != _SALT_BYTES or len(expected_hash) != _HASH_BYTES:
        return False

    actual_hash = hashlib.scrypt(
        password_bytes,
        salt=salt,
        n=_SCRYPT_N,
        r=_SCRYPT_R,
        p=_SCRYPT_P,
        dklen=_HASH_BYTES,
        maxmem=64 * 1024 * 1024,
    )
    return hmac.compare_digest(actual_hash, expected_hash)


def fazer_login(user, password):
    if not isinstance(user, str) or not user or not isinstance(password, str):
        return "Acesso negado"

    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        credencial = conexao.execute(
            "SELECT password_salt, password_hash "
            "FROM usuarios WHERE username = ? LIMIT 1",
            (user,),
        ).fetchone()
    finally:
        conexao.close()

    if credencial and _senha_confere(password, credencial[0], credencial[1]):
        return "Acesso permitido"
    return "Acesso negado"