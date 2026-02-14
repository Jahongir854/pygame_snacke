# a,b,c=15,25,35
# x,y= input("x va y ni kiriting").split()
# print(a,b,c)
# print(x,y)

# a = "python" 
# b = 25
# c = 2.5
# l = ["web",20,12.4]#list
# t = ()
# print(max(t))
# print(sum(t))
# print(len(t))
# t=("a","b",","a","a")
# print(t.count("a"))
# print(t.index("c")
# t=(10,20,30)
# a,b,c=t 
# print(a) con

# print(b)
# print(c)
print

# t = (1,2,3,4,5,6)
# a,*b,c=t
# print(a,b,c)


# t=('Python',['django','flask'],'web')
# t[1].append("Fastapi")
# print(t)

# t=(10,20,30)
# tt=(40,50)
# t1=t+tt
# print(t1)
# print(t[::-1])
# print(t*2)
# print(max(t))
# print(min(t))
# print(sum(t))


# baholar={"Ali":90,"Jahongir":96,"Islom":50}
# ism=input("Ismingizni kiriting: ")
# print(baholar.get(ism,"Bunday foydaluvchi yoq"))


# talaba={"Shoxrux":100,
#         "Jahongir":99,
#         "Islom":0
#         }
# # ism=input("Ism kiriting: ")
# talaba.keys()
# talaba.values()
# print(talaba.keys())
# print(talaba.values())
# print(talaba.items())


# talaba={"Shoxrux":100,
#         "Jahongir":99,
#         "Islom":0
#         }

# print(talaba.fromkeys(["Shoxrux","Jahongir"]))








# import tkinter as tk
# root =tk.Tk()
# root.title("Kalkulator")
# root.geometry("500x300")
# root.configure(bg="#a35959")
# buttons
# root.mainloop()



# a = [1, 2, 3]
# b = list((4, 5, 6))
# c = ["salom", 10, 3.5, True]
# print(a)
# print(b)
# print(c)


# lst=[1,2,3,4,5]
# print(lst[0])
# print(lst[1])
# print(lst[1:3])\



# a=[1,2,3,4,5]
# a.append(6)
# a.insert(2,7)
# a.extend([8, 9])
# print(a)




# def kalkulator():
#     print("=== Oddiy Kalkulator ===")
#     print("Amallar:")
#     print("1. Qo'shish (+)")
#     print("2. Ayirish (-)")
#     print("3. Ko'paytirish (*)")
#     print("4. Bo'lish (/)")

#     amal = input("Amal raqamini tanlang (1-4): ")

#     try:
#         a = float(input("Birinchi sonni kiriting: "))
#         b = float(input("Ikkinchi sonni kiriting: "))
#     except ValueError:
#         print("Xatolik: faqat son kiriting!")
#         return

#     if amal == "1":
#         print("Natija:", a + b)
#     elif amal == "2":
#         print("Natija:", a - b)
#     elif amal == "3":
#         print("Natija:", a * b)
#     elif amal == "4":
#         if b == 0:
#             print("Xatolik: 0 ga bo'lib bo'lmaydi!")
#         else:
#             print("Natija:", a / b)
#     else:
#         print("Noto‘g‘ri amal tanlandi!")

# # Dastur ishga tushishi
# kalkulator()




# a=int(input("A son kiriting"))
# e=a**2
# f=a**3
# g=a//10
# print(e)
# print(f)
# print(g)


# a=int(input("A son kiriting"))
# c=a>=100
# print(c)

# a = int(input("Birinchi sonni kiriting: "))
# b = int(input("Ikkinchi sonni kiriting: "))

# if a > b:
#     print("Katta son:", a)
# elif b > a:
#     print("Katta son:", b)
# else:
#     print("Sonlar teng")




# yosh = int(input("Yoshingiz nechida? "))
# fuqaro = input("Qaysi davlat fuqarosi siz? ").strip().lower()

# if yosh >= 18 and fuqaro == "ozbekiston":
#     print("Siz ovoz bera olasiz.")
# else:
#     print("Siz ovoz bera olmaysiz.")


# a = 9
# print(pow(9,2))
# import math
# a= 10
# b= 20
# print(math.gcd(a,b))
# print(math.lcm(a,b))

# import math
# a = 20
# print(math.sin(a))
# print(math.cos(a))
# print(math.tan)

# s=0
# for i in range(1,10):
#     k=pow(i,2)
#     print(k)
#     s+=k
#     print(s)
# print(s)
# a= 20
# b= 10
# print (divmod(a ,b))

from moviepy.editor import VideoClip
from moviepy.video.io.bindings import PIL_to_np
from PIL import Image, ImageDraw

# Video uzunligi va o'lchami
duration = 1.2  # 1.2 soniya
fps = 24
size = (512, 512)

# Video har bir kadrini chizadigan funksiya
def make_frame(t):
    img = Image.new("RGBA", size, (200, 255, 200, 255))
    draw = ImageDraw.Draw(img)
    
    # Emoji yuz
    draw.ellipse([156, 156, 356, 356], fill=(255, 255, 0, 255))  # sariq yuz
    
    # Ko'zlar animatsiyasi
    eye_pos = [(180, 200), (320, 200)]
    eye_radius = 20
    
    # Ko'z qisish effekti
    if int(t*5) % 2 == 1:  # ko'z qisilgan holat
        for x, y in eye_pos:
            draw.line([x - eye_radius, y, x + eye_radius, y], fill=(0, 0, 0, 255), width=4)
    else:  # och ko'z
        for x, y in eye_pos:
            draw.ellipse([x - eye_radius, y - eye_radius, x + eye_radius, y + eye_radius], fill=(0, 0, 0, 255))
        # Ko'zoynak
        draw.rectangle([160, 180, 200, 200], fill=(0, 0, 0, 255))
        draw.rectangle([300, 180, 340, 200], fill=(0, 0, 0, 255))
        draw.line([200, 190, 300, 190], fill=(0, 0, 0, 255), width=4)
    
    # Tabassum
    draw.arc([180, 250, 332, 350], start=0, end=180, fill=(0, 0, 0, 255), width=6)
    
    return PIL_to_np(img)

# Video yaratish
clip = VideoClip(make_frame, duration=duration)
clip_path = "cool_wink.mp4"
clip.write_videofile(clip_path, fps=fps)

clip_path