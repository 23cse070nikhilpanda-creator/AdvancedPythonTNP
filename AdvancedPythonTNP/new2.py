from tkinter import *
from PIL import ImageTk, Image
   
root = Tk()
root.title("Lapinoz Login")
root.geometry("500x500")
root.configure(bg="#0f172a")
root.iconbitmap("icon1.ico")

main_frame = Frame(root, bg="#1e293b", padx=30, pady=30)
main_frame.place(relx=0.5, rely=0.5, anchor=CENTER)

img = Image.open("pizza.jpg")
img = img.resize((120, 80))
photo = ImageTk.PhotoImage(img)

img_label = Label(main_frame, image=photo, bg="#1e293b")
img_label.pack(pady=10)

title = Label(main_frame, text="Lapinoz Login", font=("Arial", 22, "bold"), bg="#1e293b", fg="white")
title.pack(pady=10)

email_label = Label(main_frame,text="Email",font=("Arial", 14),bg="#1e293b",fg="white")
email_label.pack(anchor="w")

email_entry = Entry(main_frame,font=("Arial", 14),width=25,bd=0,bg="#334155",fg="white",insertbackground="white")
email_entry.pack(pady=8, ipady=5)

password_label = Label(main_frame,text="Password",font=("Arial", 14),bg="#1e293b",fg="white")
password_label.pack(anchor="w")

password_entry = Entry(main_frame,font=("Arial", 14),width=25,bd=0,bg="#334155",fg="white",show="*",insertbackground="white")
password_entry.pack(pady=8, ipady=5)

# -------- Home Page Function --------
def open_home():
    home = Tk()
    home.title("Lapinoz Dashboard")
    home.geometry("500x500")
    home.configure(bg="#0f172a")

    Label(home,text="Welcome to Lapinoz 🍕",font=("Arial", 24, "bold"),bg="#0f172a",fg="white").pack(pady=50)
    Label(home,text="Enjoy Your Pizza !!",font=("Arial", 16),bg="#0f172a",fg="lightgreen").pack()

 # -------- Image Frame --------
    img_frame = Frame(home, bg="#0f172a")
    img_frame.pack(pady=20)

    # -------- Image 1 --------
    img1 = Image.open("pizza1.jpg")
    img1 = img1.resize((150,120))
    photo1 = ImageTk.PhotoImage(img1)

    label1 = Label(img_frame, image=photo1, bg="#0f172a")
    label1.grid(row=0, column=0, padx=10)

    # -------- Image 2 --------
    img2 = Image.open("pizza2.jpg")
    img2 = img2.resize((150,120))
    photo2 = ImageTk.PhotoImage(img2)

    label2 = Label(img_frame, image=photo2, bg="#0f172a")
    label2.grid(row=0, column=1, padx=10)

    # -------- Image 3 --------
    img3 = Image.open("pizza3.jpg")
    img3 = img3.resize((150,120))
    photo3 = ImageTk.PhotoImage(img3)

    label3 = Label(img_frame, image=photo3, bg="#0f172a")
    label3.grid(row=0, column=2, padx=10)

    # keep reference (important)
    label1.image = photo1
    label2.image = photo2
    label3.image = photo3


    home.mainloop()

def login():
    email = email_entry.get()
    password = password_entry.get()

    if email == "nikhil@gmail.com" and password == "1234":
        result_label.config(text="Login Successful!", fg="lightgreen")
        root.after(1000, go_to_home)
    else:
        result_label.config(text="Invalid Email or Password", fg="red")

def go_to_home():
    root.destroy()
    open_home()

def on_enter(e):
    login_btn['bg'] = "#16a34a"

def on_leave(e):
    login_btn['bg'] = "#22c55e"

login_btn = Button(main_frame,text="Login",font=("Arial", 14, "bold"),bg="#22c55e",fg="white",bd=0,padx=20,pady=8,command=login)
login_btn.pack(pady=15)

login_btn.bind("<Enter>", on_enter)
login_btn.bind("<Leave>", on_leave)

result_label = Label(main_frame, text="",font=("Arial", 12), bg="#1e293b")
result_label.pack()

root.mainloop()