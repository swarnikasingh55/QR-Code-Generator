import qrcode
import tkinter as tk
from tkinter import filedialog, messagebox, colorchooser
from PIL import Image, ImageTk
import os

# ---------------- Global Variables ---------------- #
fill_color = "black"
qr_size = 10
history_file = "qr_history.txt"
current_qr_image = None
logo_path = ""

# ---------------- Functions ---------------- #

def choose_color():
    global fill_color
    color = colorchooser.askcolor()[1]
    if color:
        fill_color = color


def select_logo():
    global logo_path
    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")]
    )
    if file_path:
        logo_path = file_path


def generate_qr():
    global current_qr_image

    data = entry.get()

    if data == "":
        messagebox.showerror("Error", "Please enter text or URL")
        return

    try:
        size = int(size_entry.get())
        if size < 1 or size > 40:
            raise ValueError
    except:
        messagebox.showerror("Error", "Size must be between 1 and 40")
        return

    qr = qrcode.QRCode(
        version=None,
        box_size=size,
        border=5
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill_color, back_color="white").convert("RGB")

    if logo_path:
        logo = Image.open(logo_path)
        logo_size = img.size[0] // 4
        logo = logo.resize((logo_size, logo_size))
        pos = ((img.size[0] - logo_size) // 2,
               (img.size[1] - logo_size) // 2)
        img.paste(logo, pos)

    current_qr_image = img

    display_img = img.resize((250, 250))
    img_tk = ImageTk.PhotoImage(display_img)

    qr_label.config(image=img_tk)
    qr_label.image = img_tk

    save_to_history(data)


def save_qr():
    if current_qr_image is None:
        messagebox.showerror("Error", "Generate QR first")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG files", "*.png")]
    )

    if file_path:
        current_qr_image.save(file_path)
        messagebox.showinfo("Success", "QR Code Saved Successfully!")


def save_to_history(data):
    with open(history_file, "a") as f:
        f.write(data + "\n")
    load_history()


def load_history():
    history_box.delete(0, tk.END)
    if os.path.exists(history_file):
        with open(history_file, "r") as f:
            for line in f:
                history_box.insert(tk.END, line.strip())


def clear_history():
    if os.path.exists(history_file):
        os.remove(history_file)
    history_box.delete(0, tk.END)




root = tk.Tk()
root.title("Advanced QR Code Generator")
root.geometry("650x600")
root.configure(bg="#1e1e1e")

canvas = tk.Canvas(root, bg="#1e1e1e")
scrollbar = tk.Scrollbar(root, orient="vertical", command=canvas.yview)
scrollable_frame = tk.Frame(canvas, bg="#1e1e1e")

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")



tk.Label(scrollable_frame,
         text="QR Code Generator",
         font=("Arial", 20, "bold"),
         bg="#1e1e1e",
         fg="white").pack(pady=15)

entry = tk.Entry(scrollable_frame, width=50, font=("Arial", 12))
entry.pack(pady=10)

tk.Button(scrollable_frame, text="🎨 Choose QR Color",
          command=choose_color,
          bg="#333333", fg="white").pack(pady=5)

tk.Button(scrollable_frame, text="🖼 Select Logo (Optional)",
          command=select_logo,
          bg="#333333", fg="white").pack(pady=5)

tk.Label(scrollable_frame,
         text="📊 Enter QR Size (1 - 40)",
         bg="#1e1e1e",
         fg="white").pack(pady=5)

size_entry = tk.Entry(scrollable_frame, width=10)
size_entry.insert(0, "10")
size_entry.pack(pady=5)

tk.Button(scrollable_frame, text="Generate QR",
          command=generate_qr,
          bg="green", fg="white",
          width=20).pack(pady=10)

tk.Button(scrollable_frame, text="Save QR",
          command=save_qr,
          bg="blue", fg="white",
          width=20).pack(pady=5)

qr_label = tk.Label(scrollable_frame, bg="#1e1e1e")
qr_label.pack(pady=20)

tk.Label(scrollable_frame,
         text="📁 QR History",
         bg="#1e1e1e",
         fg="white",
         font=("Arial", 12, "bold")).pack(pady=5)

history_box = tk.Listbox(scrollable_frame, width=60, height=6)
history_box.pack(pady=5)

tk.Button(scrollable_frame, text="🗑 Clear History",
          command=clear_history,
          bg="red", fg="white").pack(pady=10)

load_history()

root.mainloop()