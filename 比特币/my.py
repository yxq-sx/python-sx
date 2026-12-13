import hashlib
import time

class Block:
    def __init__(self, index, timestamp, data, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = 0  # 挖矿要找的随机数
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        """计算区块哈希"""
        block_string = f"{self.index}{self.timestamp}{self.data}{self.previous_hash}{self.nonce}"
        return hashlib.sha256(block_string.encode()).hexdigest()

    def mine_block(self, difficulty):
        """模拟挖矿：PoW 寻找nonce，哈希前缀有 difficulty 个0"""
        target = "0" * difficulty
        print(f"⛏️ 开始挖矿，难度={difficulty}，目标前缀: {target}")
        start_time = time.time()
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()
        end_time = time.time()
        print(f"✅挖矿成功！Nonce值: {self.nonce}")
        print(f"区块哈希: {self.hash}")
        print(f"耗时: {end_time - start_time:.2f} 秒\n")


class Blockchain:
    def __init__(self, difficulty=4):
        self.chain = [self.create_genesis_block()]
        self.difficulty = difficulty

    def create_genesis_block(self):
        # 创世区块，区块链第一个区块
        return Block(0, time.time(), "Genesis Block", "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, new_block):
        new_block.previous_hash = self.get_latest_block().hash
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)

    def is_chain_valid(self):
        """校验区块链是否完整没有篡改"""
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            prev = self.chain[i-1]
            if current.hash != current.calculate_hash():
                return False
            if current.previous_hash != prev.hash:
                return False
        return True

if __name__ == "__main__":
    # 初始化区块链，数字越大挖矿越慢
    my_chain = Blockchain(difficulty=4)

    # 添加交易数据，模拟比特币转账记录
    my_chain.add_block(Block(1, time.time(), "Alice -> Bob 0.5 BTC", ""))
    my_chain.add_block(Block(2, time.time(), "Bob -> Tom 0.2 BTC", ""))
    my_chain.add_block(Block(3, time.time(), "Tom -> Alice 0.1 BTC", ""))

    print(f"区块链是否合法：{my_chain.is_chain_valid()}")

    # 打印全部区块信息
    for blk in my_chain.chain:
        print(f"\n---区块 {blk.index} ---")
        print(f"时间戳: {blk.timestamp}")
        print(f"数据(交易): {blk.data}")
        print(f"上一个区块hash: {blk.previous_hash}")
        print(f"nonce: {blk.nonce}")
        print(f"本区块hash: {blk.hash}")

