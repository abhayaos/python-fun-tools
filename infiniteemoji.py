import random
import time

emojis = ["😀", "😂", "😍", "🤔", "😎", "😭"]

while True:
    print(" ".join(random.choice(emojis) for _ in range(5)))
    time.sleep(0.1)