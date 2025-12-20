from pwdlib import PasswordHash

pwd_hasher = PasswordHash.recommended()

def hashed_password(password:str):
    return pwd_hasher.hash(password)

def verify_password(plain_password, hashed_password):
    return pwd_hasher.verify(plain_password, hashed_password)