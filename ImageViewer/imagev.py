import os
from tkinter import *
from PIL import Image, ImageTk

print("Program started")

root = Tk()
root.title("Image Viewer")
root.geometry("600x500")

image_folder = "images"

image_files = []
for file in os.listdir(image_folder):
    if file.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
        image_files.append(os.path.join(image_folder, file))

print("Images found:", image_files)

if len(image_files) == 0:
    print("No images found")
    root.destroy()
    exit()

index = 0

def show_image(i):
    global photo
    img = Image.open(image_files[i])
    img = img.resize((450, 350))
    photo = ImageTk.PhotoImage(img)
    img_label.config(image=photo)

def next_image():
    global index
    index += 1
    if index >= len(image_files):
        index = 0
    show_image(index)

def prev_image():
    global index
    index -= 1
    if index < 0:
        index = len(image_files) - 1
    show_image(index)

img_label = Label(root)
img_label.pack(pady=10)

btn_frame = Frame(root)
btn_frame.pack()

Button(btn_frame, text="Previous", command=prev_image).grid(row=0, column=0, padx=10)
Button(btn_frame, text="Exit", command=root.quit).grid(row=0, column=1, padx=10)
Button(btn_frame, text="Next", command=next_image).grid(row=0, column=2, padx=10)

show_image(index)

print("Launching GUI")
root.mainloop()

