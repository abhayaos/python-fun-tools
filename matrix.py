import random
import os 
import time

chars = '01'

while True:
   line = "".join(random.choice(chars) for _ in range(80))
   print("\033[92m" + line)
   time.sleep(0.05)