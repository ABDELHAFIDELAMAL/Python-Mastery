from PIL import Image

img = Image.open("thorphiine.png")
img = img.convert("L")

width = 100
height = int(img.height)
img = img.resize((width, height))

chars = "@%#*+=-:."

for y in range(height):
    line = ""
    for x in range(width):
        pixel = img.getpixel((x, y))
        line += chars[pixel * len(chars) // 256]
    print(line)