import tkinter as tk
from tkinter import messagebox

# Create main window
window = tk.Tk()
window.title("Student Registration Form")
window.geometry("400x300")

# Labels
tk.Label(window, text="Student Name").grid(row=0, column=0, padx=10, pady=10)
tk.Label(window, text="Admission No").grid(row=1, column=0, padx=10, pady=10)
tk.Label(window, text="Course").grid(row=2, column=0, padx=10, pady=10)

# Entry fields
name_entry = tk.Entry(window)
adm_entry = tk.Entry(window)
course_entry = tk.Entry(window)

name_entry.grid(row=0, column=1)
adm_entry.grid(row=1, column=1)
course_entry.grid(row=2, column=1)

# Submit function
def submit_form():
    name = name_entry.get()
    adm = adm_entry.get()
    course = course_entry.get()

    if name == "" or adm == "" or course == "":
        messagebox.showerror("Error", "All fields are required!")
    else:
        messagebox.showinfo(
            "Success",
            f"Name: {name}\nAdm No: {adm}\nCourse: {course}"
        )
        # Clear fields
        name_entry.delete(0, tk.END)
        adm_entry.delete(0, tk.END)
        course_entry.delete(0, tk.END)

# Submit button
tk.Button(window, text="Submit", command=submit_form).grid(row=3, column=1, pady=20)

# Run application
window.mainloop()
