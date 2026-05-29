import os
import time

colors = [
    "\033[91m",  # Red
    "\033[92m",  # Green
    "\033[93m",  # Yellow
    "\033[94m",  # Blue
    "\033[95m",  # Magenta
    "\033[96m",  # Cyan
]

while True:
    for color in colors:
        os.system("cls" if os.name == "nt" else "clear")
        print(color + "Disco Mode activated!")
        time.sleep(1)