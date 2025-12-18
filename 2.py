from PIL import Image
import numpy as np
import hashlib

img = np.array(Image.open("input.png").convert('RGB'))

password = "secret"
key = hashlib.sha256(password.encode()).digest()
np.random.seed(int.from_bytes(key[:4], 'big'))
random_key = np.random.randint(0, 256, img.shape, dtype=np.uint8)

encrypted = np.bitwise_xor(img, random_key)
Image.fromarray(encrypted, 'RGB').save("encrypted.png")

np.random.seed(int.from_bytes(key[:4], 'big'))
random_key = np.random.randint(0, 256, img.shape, dtype=np.uint8)
decrypted = np.bitwise_xor(encrypted, random_key)
Image.fromarray(decrypted, 'RGB').save("decrypted.png")