import hashlib

def proof_of_work(data, difficulty=4):
    prefix = "0" * difficulty
    nonce = 0
    while True:
        raw = f"{data}{nonce}".encode()
        h = hashlib.sha256(raw).hexdigest()
        if h.startswith(prefix):
            return nonce, h
        nonce += 1

if __name__ == "__main__":
    content = "test block"
    n, hash_result = proof_of_work(content, difficulty=4)
    print(f"找到 nonce：{n}")
    print(f"哈希值：{hash_result}")
