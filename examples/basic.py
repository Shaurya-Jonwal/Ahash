from ahash import AHASH_ALGORITHM, AHash, ahash

print(AHASH_ALGORITHM)
print(ahash("Hello World"))
print(ahash(b"\x00\x01\x02"))

hasher = AHash("Hello World")
print(len(hasher.digest()), len(hasher.hexdigest()))
