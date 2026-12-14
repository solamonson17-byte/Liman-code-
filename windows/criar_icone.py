from PIL import Image, ImageDraw
import math

SIZE = 256
img = Image.new("RGBA", (SIZE, SIZE), (8, 6, 20, 255))
draw = ImageDraw.Draw(img)

# Neon purple/blue circular emblem
for radius, color, width in [
    (106, (120, 65, 255, 255), 8),
    (91, (30, 190, 255, 255), 5),
]:
    box = (SIZE//2-radius, SIZE//2-radius, SIZE//2+radius, SIZE//2+radius)
    draw.ellipse(box, outline=color, width=width)

# Stylized L mark
draw.rounded_rectangle((82, 58, 108, 183), radius=12, fill=(185, 130, 255, 255))
draw.rounded_rectangle((82, 157, 178, 183), radius=12, fill=(50, 190, 255, 255))

# Small glowing nodes
for x, y, r, color in [
    (178, 77, 9, (50, 190, 255, 255)),
    (66, 130, 7, (185, 130, 255, 255)),
    (184, 190, 6, (50, 190, 255, 255)),
]:
    draw.ellipse((x-r, y-r, x+r, y+r), fill=color)

img.save("liman.ico", format="ICO", sizes=[(256,256), (128,128), (64,64), (32,32), (16,16)])
print("Icone liman.ico criado.")
