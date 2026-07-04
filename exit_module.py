import re
from tkinter import *                   #pip import tkinter
from tkinter import messagebox
from PIL import Image, ImageTk          #pip import pillow
from database_connect import mysql_CRUD
import os
import time
import string
import random
from datetime import datetime, date


class exit_module:
    def __init__(self, root):
        self.root = root
        self.root.title("Mall of India | Exit")
        self.root.geometry("1100x500+220+130")
        self.root.config(bg="white")
        self.root.focus_force()

        self.icon_title = PhotoImage(file="images/logo1.png")
        self.title_lbl = Label(self.root, text="EXIT | Thank You", image=self.icon_title, compound=LEFT, font=("times new roman", 40, "bold"), bg="#010c48", fg="white", anchor="w", padx=20)
        self.title_lbl.place(x=0, y=0, relwidth=1, height=70)

        lbl_welcome = Label(self.root, text="Thank You for shopping", font=("times new roman", 40), fg="blue").place(x=280, y=100)

        self.var_recipt = StringVar()
        self.var_r = IntVar()

        lbl_enter = Label(self.root, text="Enter Receipt Number: ", font=("times new roman", 20), fg="blue", bg="white").place(x=70, y=180)
        entry_num = Entry(self.root, textvariable=self.var_recipt, font=("times new roman", 20), bg="lightyellow").place(x=350, y=180)

        Radiobutton(self.root, text="Cash", variable=self.var_r, value=1).place(x=450, y=250)
        Radiobutton(self.root, text="Paytm", variable=self.var_r, value=2).place(x=500, y=250)

        self.btn_clear = Button(self.root, text="CLEAR", bg="red", command=self.clear_btn)
        self.btn_clear.place(x=250, y=350, height=50, width=150)

        self.btn_clear = Button(self.root, text="ENTER", bg="red", command=self.enter_btn)
        self.btn_clear.place(x=490, y=350, height=50, width=150)

    def clear_btn(self):
        self.var_r.set(0)
        self.var_recipt.set("")

    def enter_btn(self):
        conn = mysql_CRUD()
        try:
            if self.var_recipt.get() == "" or self.var_r.get() == 0:
                messagebox.showerror('Error', "Enter The Values", parent=self.root)
            else:
                present = conn.get_prent(self.var_recipt.get())
                if present == None:
                    messagebox.showerror('Error', "Enter a Valid Receipt Number", parent=self.root)
                else:
                    pay_no = self.get_rand_number()
                    time_n = time.strftime("%I:%M:%S")
                    today = date.today()
                    d = today.strftime("%Y-%m-%d")
                    time_en = conn.get_time(self.var_recipt.get())
                    time_entry = int(re.search(r'\d', time_en).group())
                    time_exit = int(re.search(r'\d', time_n).group())
                    timediff = time_exit - time_entry
                    if timediff < 100000:
                        self.pay_amt = 20
                    else:
                        pay_diff = timediff - 100000
                        self.pay_amt = 20 + pay_diff
                    if self.var_r.get() == 1:
                        messagebox.showinfo('Pay Cash', f"Please Pay {self.pay_amt} to security Guard", parent=self.root)
                        conn.insert_pay(pay_no, self.var_recipt.get(), self.var_r.get(), self.pay_amt, d, time_n)
                    else:
                        messagebox.showinfo('Info', f"Scan and Please Pay {self.pay_amt} in Paytm", parent=self.root)
                        paytm_pay = Toplevel(self.root)
                        paytm_pay.title("Pay With Paytm")
                        paytm_pay.geometry("800x800")
                        self.img = ImageTk.PhotoImage(Image.open("images/paytm_pay.jpg"))
                        lbl_image = Label(paytm_pay, image=self.img, height=700, width=600).place(x=0, y=0)
                        paytm_pay.after(10000, paytm_pay.destroy)
                        conn.insert_pay(pay_no, self.var_recipt.get(), self.var_r.get(), self.pay_amt, d, time_n)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)

    def get_rand_number(self):
        upper = string.ascii_uppercase
        num = string.digits
        all = upper + num
        length = 5
        temp = random.sample(all, length)
        password = "".join(temp)
        return password

if __name__ == "__main__":
    root = Tk()
    obj = exit_module(root)
    root.mainloop()
