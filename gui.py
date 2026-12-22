
import tkinter as tk

def create_window():
    def clicked():
        text = username.get() + " - " + password.get()
        print(text)


    window = tk.Tk()
    window.title("University Of Northampton - Record Management System")
    window.geometry("600x400")
    window.rowconfigure(0, weight=1)
    window.columnconfigure(0, weight=1)

      
    login = tk.Frame(window, bg="black")
    login.grid(row=0, column=0, sticky="nsew")
    login.rowconfigure(0, weight=1)
    login.columnconfigure(0, weight=1)

    username_label = tk.Label(login, text="Username:", bg="black", fg="white")
    username_label.pack()
    username = tk.Entry(login)
    username.pack()

    password_label = tk.Label(login, text="Password:", bg="black", fg="white")
    password_label.pack()
    password = tk.Entry(login, show="*")
    password.pack()
    
    tk.Checkbutton(login, text="Remember Me", bg="black", fg="white").pack()

    tk.Button(login, text="Login", command=clicked).pack()

    return window



