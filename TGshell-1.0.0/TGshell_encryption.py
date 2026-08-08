import base64
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Random.random import randint
from argon2.low_level import hash_secret_raw, Type

IV_LENGTH = 12
SALT_LENGTH = 16
TAG_LENGTH = 16

def encrypt(passwd, plain_message):
    salt = get_random_bytes(SALT_LENGTH)
    iv = get_random_bytes(IV_LENGTH)

    secret = get_secret_key(passwd, salt)

    cipher = AES.new(secret, AES.MODE_GCM, iv)

    encrypted_message_byte, tag = cipher.encrypt_and_digest(
        plain_message.encode("utf-8")
    )

    cipher_byte = salt + iv + encrypted_message_byte + tag

    encoded_cipher_byte = base64.b64encode(cipher_byte)
    return bytes.decode(encoded_cipher_byte)


def decrypt(passwd, cipher_message):
    try:
        decoded_cipher_byte = base64.b64decode(cipher_message)

        salt = decoded_cipher_byte[:SALT_LENGTH]
        iv = decoded_cipher_byte[SALT_LENGTH : (SALT_LENGTH + IV_LENGTH)]
        
        encrypted_message_byte = decoded_cipher_byte[
            (IV_LENGTH + SALT_LENGTH) : -TAG_LENGTH
        ]

        tag = decoded_cipher_byte[-TAG_LENGTH:]
        secret = get_secret_key(passwd, salt)
        cipher = AES.new(secret, AES.MODE_GCM, iv)

        decrypted_message_byte = cipher.decrypt_and_verify(encrypted_message_byte, tag)
        return decrypted_message_byte.decode("utf-8")
    except:
        return f"{"\033[31m"}{"\033[4m"}something went wrong with message decryption{"\033[0m"}"


def get_secret_key(passwd, salt):
    key = hash_secret_raw(
        secret = passwd.encode(),
        salt = salt,
        time_cost = 4,
        memory_cost = 262144, #256 MiB
        parallelism = 4,
        hash_len = 32,
        type = Type.ID
    )
    return key


# 3072-bit prime from https://www.rfc-editor.org/info/rfc3526/
modulus = 0XFFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80DC1CD129024E088A67CC74020BBEA63B139B22514A08798E3404DDEF9519B3CD3A431B302B0A6DF25F14374FE1356D6D51C245E485B576625E7EC6F44C42E9A637ED6B0BFF5CB6F406B7EDEE386BFB5A899FA5AE9F24117C4B1FE649286651ECE45B3DC2007CB8A163BF0598DA48361C55D39A69163FA8FD24CF5F83655D23DCA3AD961C62F356208552BB9ED529077096966D670C354E4ABC9804F1746C08CA18217C32905E462E36CE3BE39E772C180E86039B2783A2EC07A28FB5C55DF06F4C52C9DE2BCBF6955817183995497CEA956AE515D2261898FA051015728E5A8AAAC42DAD33170D04507A33A85521ABDF1CBA64ECFB850458DBEF0A8AEA71575D060C7DB3970F85A6E1E4C7ABF5AE8CDB0933D71E8C94E04A25619DCEE3D2261AD2EE6BF12FFA06D98A0864D87602733EC86A64521F2B18177B200CBBE117577A615D6C770988C0BAD946E208E24FA074E5AB3143DB5BFCE0FD108E4B82D120A93AD2CAFFFFFFFFFFFFFFFF
base = 2



def randomized_dh_secret_key():
    return randint(2, modulus - 2)