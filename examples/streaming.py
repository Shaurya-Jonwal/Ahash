from ahash import AHash, ahash

hasher = AHash()
hasher.update("Hello ")
branch = hasher.copy()
hasher.update("World")
branch.update("there")

print(hasher.hexdigest() == ahash("Hello World"))
print(branch.hexdigest() == ahash("Hello there"))
