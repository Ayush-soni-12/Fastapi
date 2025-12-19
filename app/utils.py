from pwdlib import PasswordHash

pwd_hasher = PasswordHash.recommended()

def hashed_password(password:str):
    return pwd_hasher.hash(password)