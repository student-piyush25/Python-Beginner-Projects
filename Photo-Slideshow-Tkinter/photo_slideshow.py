import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os

# Main Window
root = tk.Tk()
root.title("Photo Slideshow Album")
root.geometry("900x900")

# Folder containing images
folder = r"C:\Users\91776\OneDrive\Documents\Desktop\Github Upload all projects\Photo-Slideshow-Tkinter\images"

# Check if folder exists
if not os.path.exists(folder):
    messagebox.showerror("Error", f"Folder not found:\n{folder}")
    root.destroy()
    exit()

# Get image files
image_paths = [
    os.path.join(folder, file)
    for file in os.listdir(folder)
    if file.lower().endswith((".png", ".jpg", ".jpeg", ".gif", ".bmp"))
]

# Image size
image_size = (700, 700)

# Load images
final_images = []

for path in image_paths:
    try:
        img = Image.open(path)
        img = img.resize(image_size, Image.LANCZOS)

        photo = ImageTk.PhotoImage(img)
        final_images.append(photo)

    except Exception as e:
        print(f"Could not load {path}: {e}")

# Check if images were loaded
if not final_images:
    messagebox.showerror(
        "Error",
        "No valid images found in the selected folder."
    )
    root.destroy()
    exit()

# Label to display images
image_label = tk.Label(root)
image_label.pack(pady=30)

index = 0
slideshow_running = False


def start_slideshow():
    global index

    photo = final_images[index]

    image_label.config(image=photo)
    image_label.image = photo

    index = (index + 1) % len(final_images)

    root.after(2000, start_slideshow)


def play():
    global slideshow_running

    if not slideshow_running:
        slideshow_running = True
        start_slideshow()


# Play Button
play_button = tk.Button(
    root,
    text="Play Slideshow",
    font=("Arial", 17),
    command=play
)

play_button.pack(pady=40)

root.mainloop()