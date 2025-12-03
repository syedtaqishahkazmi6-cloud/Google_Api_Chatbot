import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk, UnidentifiedImageError
import requests
from io import BytesIO
from serpapi import GoogleSearch

API_KEY = "c54e7e9c08c4346c3aef48d5f3747bef2dbb73e82a47792d217af4d88847eae7"

def get_sensor_info(sensor_name):
    # Web search
    params_web = {
        "q": f"{sensor_name} sensor",
        "api_key": API_KEY
    }
    search_web = GoogleSearch(params_web)
    results_web = search_web.get_dict()
    info = results_web["organic_results"][0]["snippet"]

    # Image search
    params_img = {
        "q": f"{sensor_name} sensor",
        "tbm": "isch",
        "api_key": API_KEY
    }
    search_img = GoogleSearch(params_img)
    results_img = search_img.get_dict()

    # Try to find a valid image URL
    for img in results_img.get("images_results", []):
        url = img.get("original")
        if url and url.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            return info, url

    return info, None  # No valid image found

def fetch_and_display():
    sensor_name = entry.get()
    if not sensor_name:
        return

    try:
        info, image_url = get_sensor_info(sensor_name)
        result_label.config(text=info)

        if image_url:
            response = requests.get(image_url)
            img_data = response.content
            try:
                img = Image.open(BytesIO(img_data))
                img = img.resize((300, 200))
                photo = ImageTk.PhotoImage(img)
                image_label.config(image=photo)
                image_label.image = photo
            except UnidentifiedImageError:
                result_label.config(text=info + "\n\n(Note: Image format not recognized)")
                image_label.config(image='')
        else:
            result_label.config(text=info + "\n\n(No valid image found)")
            image_label.config(image='')

    except Exception as e:
        result_label.config(text=f"Error: {e}")
        image_label.config(image='')

# GUI setup
root = tk.Tk()
root.title("Sensor Info Chatbot")
root.geometry("600x400")

ttk.Label(root, text="Enter Sensor Name:").pack(pady=10)
entry = ttk.Entry(root, width=40)
entry.pack()

ttk.Button(root, text="Get Info", command=fetch_and_display).pack(pady=10)

result_label = ttk.Label(root, text="", wraplength=550)
result_label.pack(pady=10)

image_label = ttk.Label(root)
image_label.pack(pady=10)

root.mainloop()