import pytest
from jose import ExpiredSignatureError, JWTError, jwt

from app.core import security
from app.core.config import settings


def test_password_is_hashed_with_argon2id_and_verified():
    password_hash = security.hash_password("senha-de-teste")

    assert password_hash.startswith("$argon2id$")
    assert security.verify_password("senha-de-teste", password_hash)
    assert not security.verify_password("outra-senha", password_hash)


@pytest.mark.parametrize(
    ("create_token", "expected_type"),
    [(security.create_access_token, "access"), (security.create_refresh_token, "refresh")],
)
def test_token_round_trip(create_token, expected_type):
    claims = security.decode_token(create_token("morador"))

    assert claims["sub"] == "morador"
    assert claims["type"] == expected_type


def test_expired_token_is_rejected(monkeypatch):
    monkeypatch.setattr(settings, "jwt_access_token_expire_minutes", -1)

    with pytest.raises(ExpiredSignatureError):
        security.decode_token(security.create_access_token("morador"))


def test_token_signed_with_another_key_is_rejected():
    forged = jwt.encode({"sub": "morador"}, "chave-do-atacante", algorithm="HS256")

    with pytest.raises(JWTError):
        security.decode_token(forged)
