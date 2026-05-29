import PIL import Image
import pytesseract
import numpy as np

filename = "image.png"
img1 = np.array(Image.open(filename))
text = pytesseract.image_to_string(img1)

print(text)