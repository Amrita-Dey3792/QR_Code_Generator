# This code is generated using PyUIbuilder: https://pyuibuilder.com

import os
import tkinter as tk
from tkinter import ttk
# from tkinter import PhotoImage
from PIL import Image, ImageTk
from pyuiWidgets.imageLabel import ImageLabel
import qrcode

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

main = tk.Tk()
main.title("Main Window")
main.config(bg="#E4E2E2")
main.geometry("1529x897")


style = ttk.Style(main)
style.theme_use("clam")

# ============ TITLE ===========
style.configure("label.TLabel", background="#E4E2E2", foreground="#000", font=("", 30), anchor="center")
label = ttk.Label(master=main, text="Generate QR Code", style="label.TLabel")
label.configure(anchor="center")
label.place(x=33, y=35, width=1464, height=41)

# ============ INPUT DATA ===========
input_data = tk.Text(master=main)
input_data.config(bg="#fff", fg="#000", font=("Arial", 16))
input_data.place(x=288, y=151, width=812, height=97)

style.configure("label1.TLabel", background="#E4E2E2", foreground="#000", font=("", 16), anchor="center")
label1 = ttk.Label(master=main, text="Text / URL : ", style="label1.TLabel")
label1.configure(anchor="center")
label1.place(x=116, y=170, width=158, height=40)

# ============ BOX SIZE ===========
style.configure("label2.TLabel", background="#E4E2E2", foreground="#000", font=("", 16), anchor="center")
label2 = ttk.Label(master=main, text="Box Size (Pixels Per Box) : ", style="label2.TLabel")
label2.configure(anchor="center")
label2.place(x=105, y=327, width=237, height=53)

style.configure("box_size.TEntry", fieldbackground="#fff", foreground="#000", font=("Arial", 16))

box_size = ttk.Entry(master=main, style="box_size.TEntry")
box_size.place(x=360, y=338, width=130, height=40)


# ============ BORDER ===========
style.configure("border.TEntry", fieldbackground="#fff", foreground="#000", font=("Arial", 16))

border = ttk.Entry(master=main, style="border.TEntry")
border.place(x=857, y=341, width=130, height=40)

style.configure("label3.TLabel", background="#E4E2E2", foreground="#000", font=("", 16), anchor="center")
label3 = ttk.Label(master=main, text="Border : ", style="label3.TLabel")
label3.configure(anchor="center")
label3.place(x=663, y=330, width=175, height=56)


# ============ QR CODE ===========
style.configure("qr_code.TLabel", background="#E4E2E2", foreground="#000", anchor="center")
qr_code = ImageLabel(master=main, image_path=os.path.join(BASE_DIR, "assets", "images", "Screenshot 2026-01-08 213746.png"), text="", compound=tk.TOP, mode="fit")
qr_code.configure(anchor="center")
qr_code.place(x=995, y=474, width=396, height=377)
        
    
def generate_QR_code():
    data = input_data.get("1.0", tk.END).strip() # input()
    
    if not data:
        return
    
    try:
        box = int(box_size.get())
        brd = int(border.get())
    except:
        box = 10
        brd = 4


    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=box,
        border=brd,
    )

    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save("./QR_Code.png")
    

    qr_img = Image.open("./QR_Code.png")
    qr_img = qr_img.resize((396, 377))
    
    tk_img = ImageTk.PhotoImage(qr_img)
    qr_code.config(image=tk_img)
    qr_code.Image = tk_img


    input_data.delete("1.0", tk.END)
    box_size.delete(0, tk.END)
    border.delete(0, tk.END)
    

# ============ GERNERATE BUTTON ===========
style.configure("generate_button.TButton", background="#1ca0ff", foreground="#ffffff", font=("", 16))
style.map("generate_button.TButton", background=[("active", "#1e5cf9")], foreground=[("active", "#000")])

generate_button = ttk.Button(master=main, text="Generate", style="generate_button.TButton", command=generate_QR_code)
generate_button.place(x=115, y=455, width=143, height=55)



main.mainloop()