  from PIL import Image, ImageDraw, ImageFont

# 512x512 o'lchamdagi animatsiya kadrlar
frames = []

# Emoji fon rangi
bg_color = (200, 255, 200, 255)

# Ko'zlar pozitsiyasi va o'lchami
eye_pos = [(180, 200), (320, 200)]
eye_radius = 20

# Matn (emoji) uchun font
font = ImageFont.load_default()

# 3 kadrli animatsiya: och ko'z -> qisilgan ko'z -> och ko'z
for i in range(3):
    img = Image.new("RGBA", (512, 512), bg_color)
    draw = ImageDraw.Draw(img)
    
    # Emoji yuz
    draw.ellipse([156, 156, 356, 356], fill=(255, 255, 0, 255))  # sariq yuz
    
    # Ko'zlar
    for x, y in eye_pos:
        if i == 1:  # o'rtadagi kadr: ko'z qisilgan
            draw.line([x - eye_radius, y, x + eye_radius, y], fill=(0, 0, 0, 255), width=4)
        else:  # och ko'z
            draw.ellipse([x - eye_radius, y - eye_radius, x + eye_radius, y + eye_radius], fill=(0, 0, 0, 255))
    
    # Tabassum
    draw.arc([180, 250, 332, 350], start=0, end=180, fill=(0, 0, 0, 255), width=6)
    
    # Qo'shimcha: quvnoq 😎 ko'zoynak
    if i != 1:  # och ko'zlar bilan ko'zoynak
        draw.rectangle([160, 180, 200, 200], fill=(0, 0, 0, 255))
        draw.rectangle([300, 180, 340, 200], fill=(0, 0, 0, 255))
        draw.line([200, 190, 300, 190], fill=(0, 0, 0, 255), width=4)
    
    frames.append(img)

# Animatsiyani GIF formatida saqlash
frames[0].save(
    "cool_wink.gif",
    save_all=True,
    append_images=frames[1:],
    duration=400,  # har bir kadr 400ms
    loop=0,
    disposal=2
)

print("😎 Animatsiya stiker cool_wink.gif yaratildi!")