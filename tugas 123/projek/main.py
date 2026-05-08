from abc import ABC, abstractmethod
import hashlib


# =========================
# ABSTRACT CLASS (SUBTYPING)
# =========================
class HashAlgorithm(ABC):

    @abstractmethod
    def generate_hash(self, text):
        pass

    @abstractmethod
    def algorithm_name(self):
        pass


# =========================
# SUBCLASS MD5
# =========================
class MD5Hash(HashAlgorithm):

    def generate_hash(self, text):
        return hashlib.md5(text.encode()).hexdigest()

    def algorithm_name(self):
        return "MD5"


# =========================
# SUBCLASS SHA1
# =========================
class SHA1Hash(HashAlgorithm):

    def generate_hash(self, text):
        return hashlib.sha1(text.encode()).hexdigest()

    def algorithm_name(self):
        return "SHA1"


# =========================
# SUBCLASS SHA256
# =========================
class SHA256Hash(HashAlgorithm):

    def generate_hash(self, text):
        return hashlib.sha256(text.encode()).hexdigest()

    def algorithm_name(self):
        return "SHA256"


# =========================
# SUBCLASS SHA512
# =========================
class SHA512Hash(HashAlgorithm):

    def generate_hash(self, text):
        return hashlib.sha512(text.encode()).hexdigest()

    def algorithm_name(self):
        return "SHA512"


# =========================
# CLASS MANAGER
# =========================
class HashManager:

    def __init__(self):
        self.algorithms = []

    def add_algorithm(self, algorithm):
        self.algorithms.append(algorithm)

    def process_hash(self, text):
        print("\nHASIL HASHING")
        print("=" * 50)

        for algorithm in self.algorithms:
            print(f"Algoritma : {algorithm.algorithm_name()}")
            print(f"Hash      : {algorithm.generate_hash(text)}")
            print("-" * 50)


# =========================
# MAIN PROGRAM
# =========================
def main():
    print("PROGRAM HASHING STRING OOP")
    print("=" * 50)

    text = input("Masukkan teks yang ingin di-hash : ")

    # Membuat object manager
    manager = HashManager()

    # Menambahkan berbagai algoritma hash
    manager.add_algorithm(MD5Hash())
    manager.add_algorithm(SHA1Hash())
    manager.add_algorithm(SHA256Hash())
    manager.add_algorithm(SHA512Hash())

    # Menampilkan hasil hashing
    manager.process_hash(text)


# Menjalankan program
if __name__ == "__main__":
    main()