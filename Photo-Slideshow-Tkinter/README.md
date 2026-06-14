# 📸 Photo Slideshow Album using Tkinter

![Project Screenshot](images/screenshot1.png)(images/screenshot2.png)

A simple and beginner-friendly Photo Slideshow application built with Python, Tkinter, and Pillow (PIL). This project automatically loads images from a folder and displays them as a slideshow inside a graphical user interface (GUI).

## 🚀 Features

* Display images in a desktop application
* Automatically resize images for a consistent view
* Play images as a slideshow
* Easy to customize slideshow speed
* Supports multiple image formats:

  * JPG
  * JPEG
  * PNG
  * GIF
  * BMP
* Beginner-friendly Python project

## 🛠️ Technologies Used

* Python 3
* Tkinter (GUI)
* Pillow (PIL) for image processing

## 📂 Project Structure

```text
Photo-Slideshow-Tkinter/
│
├── images/
│   ├── photo1.jpg
│   ├── photo2.png
│   ├── photo3.jpeg
│   └── ...
│
├── main.py
├── README.md
└── requirements.txt
```

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/student-piyush25
```

### 2. Navigate to the Project Folder

```bash
cd Photo-Slideshow-Tkinter
```

### 3. Install Required Packages

```bash
pip install pillow
```

## ▶️ How to Run

Run the Python file:

```bash
python main.py
```

Click the **"Play Slideshow"** button to start viewing your images.

## 🖼️ Add Your Own Images

Place your images inside the `images` folder:

```text
images/
├── vacation.jpg
├── sunset.png
├── family.jpeg
└── nature.jpg
```

The application will automatically detect and load supported image files.

## ⚙️ Customization

### Change Image Size

```python
image_size = (700, 700)
```

Adjust the width and height according to your preference.

### Change Slideshow Speed

```python
root.after(2000, start_slideshow)
```

* `2000` = 2 seconds
* `1000` = 1 second
* `5000` = 5 seconds

## 🎯 Learning Objectives

This project helps beginners understand:

* Tkinter GUI development
* Working with images in Python
* File handling using `os`
* Event-driven programming
* Creating reusable desktop applications

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

1. Fork the repository
2. Create a new branch
3. Make your changes
4. Submit a Pull Request

## 📜 License

This project is open-source and available under the MIT License.

## 👨‍💻 Author

Piyush Hatwar.
Created with Python and Tkinter as a learning project for GUI development and image handling.
