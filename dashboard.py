import tkinter as tk
from logic import  create_student, search_student, save_student, check_login
from gui import create_window as create_login_window

def create_window():

    def show_page(home):
        text = username_entry.get() + " - " + password_entry.get()
        print(text)

    # Function to switch between pages
    def show_page(page):
        page.tkraise()

    # Function to handle adding a student
    def add_student():
        student = create_student(student_id.get(), student_name.get())
        save_student(student)

        student_id.delete(0, tk.END)
        student_name.delete(0, tk.END)
        
        print(f"Adding: {student['id']} - {student['name']}")

    def search_student():
        student_name = student_name.get().strip()
        student_id = student_id.get().strip()
        search_student(student_name, student_id)
 
        print(f"Searching for student number: {student_id} with name: {student_name}")



    def correct_login():
    # Get username and password from the entry fields
        username = username_entry.get().strip()
        password = password_entry.get().strip()

        check = check_login(username, password)
        

        if check:
            feedback.config(text="")
            show_page(dashboard)
        else:
            feedback.config(text="Invalid username or password.", fg="red")
        
    def logout():
        username_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)
        feedback.config(text="")
        show_page(login)
    



    # Create the main window
    window = tk.Tk()
    window.title("University Of Northampton - Record Management System")
    window.geometry("600x400")
    window.rowconfigure(0, weight=1)
    window.columnconfigure(0, weight=1)

    #login page  
    login = tk.Frame(window, pady=30, bg="black")
    login.grid(row=0, column=0, sticky="nsew")
  
 
    tk.Label(login, text='Login', font=("Helvetica", 20), bg="black", fg="white").grid(row=0, column=1, pady=20, padx=170)

    tk.Label(login, text="Username:", bg="black", fg="white").grid(row=1, column=0, padx=20)
    username_entry = tk.Entry(login)
    username_entry.grid(row=1, column=1, padx=90)

    tk.Label(login, text="Password:", bg="black", fg="white").grid(row=2, column=0)
    password_entry = tk.Entry(login, show="*")
    password_entry.grid(row=2, column=1, padx=90)


    tk.Button(login, text="Log in", command=correct_login).grid(row=4, column=1,)

    feedback = tk.Label(login, text="", bg="black", fg="red")
    feedback.grid(row=5, column=1, pady=10)




    #dashboard
    dashboard = tk.Frame(window, bg="white")
    dashboard.grid(row=0, column=0, sticky="nsew")
    dashboard.rowconfigure(0, weight=1)
    dashboard.columnconfigure(1, weight=1)

    #navigation bar - with buttons to switch between pages
    navigation = tk.Frame(dashboard, bg="black")
    navigation.grid(row=0, column=0, sticky="wns")
    tk.Button(navigation, text="Logout", command=logout).grid(row=3, column=0, sticky="ew", pady=6)
    tk.Button(navigation, text="Home", command=lambda: show_page(home)).grid(row=0, column=0, sticky="ew", pady=6)
    tk.Button(navigation, text="Add Students", command=lambda: show_page(add_students)).grid(row=1, column=0, sticky="ew", pady=6)
    tk.Button(navigation, text="Search Students", command=lambda: show_page(search_students)).grid(row=2, column=0, sticky="ew", pady=6)

    #main content area
    content = tk.Frame(dashboard, bg="dark grey") 
    content.grid(row=0, column=1, sticky="nsew")
    content.rowconfigure(0, weight=1)
    content.columnconfigure(0, weight=1)

    #home page
    home = tk.Frame(content, bg="black")
    tk.Label(home, text="Welcome", font=("Helvetica", 20), bg="black", fg="white",).grid(row=0, column=2, columnspan=2, pady=20)
    home.grid(row=0, column=0, sticky="nsew")
    

    add_students = tk.Frame(content, bg="green")
    add_students.grid(row=0, column=0, sticky="nsew")
    tk.Label(add_students, text="Add Students", font=("Helvetica", 16), bg="green", fg="white").grid(row=0, column=2, columnspan=2, pady=20)

    tk.Label(add_students, text="Student ID:", bg="green", fg="white").grid(row=1, column=0, pady=10)
    student_id = tk.Entry(add_students)
    student_id.grid(row=1, column=2, pady=10)
    
    #add student page
    tk.Label(add_students, text="Student Name:", bg="green", fg="white").grid(row=2, column=0, pady=10)
    student_name = tk.Entry(add_students)
    student_name.grid(row=2, column=2, pady=10)

   

    tk.Button(add_students, text="Add Student", command=add_student).grid(row=5, column=2, pady=15)
    
    #search page
    search_students = tk.Frame(content, bg="blue")
    search_students.grid(row=0, column=0, sticky="nsew")
    tk.Label(search_students, text="Search Students", font=("Helvetica", 16), bg="blue", fg="white").grid(row=0, column=2, columnspan=2, pady=20)

    tk.Label(search_students, text="Student ID:", bg="blue", fg="white").grid(row=1, column=0, pady=10)
    search_id = tk.Entry(search_students)
    search_id.grid(row=1, column=2, pady=10)
        
    
    tk.Label(search_students, text="Student Name:", bg="blue", fg="white").grid(row=2, column=0, pady=10)
    search_name = tk.Entry(search_students)
    search_name.grid(row=2, column=2, pady=10)
   

    tk.Button(search_students, text="Search Student", command=search_student).grid(row=5, column=2, pady=15)


    


    #defult page to show
    show_page(home)
    show_page(login)
    

    return window