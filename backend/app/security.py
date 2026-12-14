import secrets

import jwt
from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone
from app.config import (SECRET_KEY,ALGORITHM,ACCESS_TOKEN_EXPIRE_MINUTES)

password_hash = PasswordHash.recommended()


def hash_password(password: str):
    return password_hash.hash(password)



def verify_password(password: str, hashed_password: str):
    return password_hash.verify(password, hashed_password)



def create_access_token(user_id:int):
    payload={
        "sub": str(user_id),
        "exp": datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)



def decode_access_token(token: str):
    return jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM],
        options={"require": ["sub", "exp"]}
    )    
