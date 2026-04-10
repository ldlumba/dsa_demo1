import hashlib
import random

p = 23
q = 11
g = 4

private_key = random.randint(1, q-1)
public_key = pow(g, private_key, p)


def hash_record(record):
    record_str = f"{record['teacher_id']}{record['date']}{record['time']}{record['action']}"
    return int(hashlib.sha256(record_str.encode()).hexdigest(), 16)


def sign(hash_val):
    k = random.randint(1, q-1)
    r = pow(g, k, p) % q
    k_inv = pow(k, -1, q)
    s = (k_inv * (hash_val + private_key * r)) % q
    return r, s


def verify(record, r, s):
    hash_val = hash_record(record)

    w = pow(s, -1, q)
    u1 = (hash_val * w) % q
    u2 = (r * w) % q

    v = ((pow(g, u1, p) * pow(public_key, u2, p)) % p) % q
    return v == r
