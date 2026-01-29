import customtkinter as ctk
from tkinter import messagebox

# App settings
ctk.set_appearance_mode("System")   # Light / Dark / System
ctk.set_default_color_theme("blue")

# Create window
app = ctk.CTk()
app.title("Student Registration Form")
app.geometry("420x360")
app.resizable(False, False)

# Title
title = ctk.CTkLabel(
    app,
    text="Student Registration",
    font=("Arial", 22, "bold")
)
title.pack(pady=20)

# Frame
form_frame = ctk.CTkFrame(app)
form_frame.pack(pady=10, padx=20, fill="both")

# Name
ctk.CTkLabel(form_frame, text="Student Name").pack(anchor="w", padx=20, pady=(10, 0))
name_entry = ctk.CTkEntry(form_frame, width=300)
name_entry.pack(padx=20, pady=5)

# Admission No
ctk.CTkLabel(form_frame, text="Admission Number").pack(anchor="w", padx=20, pady=(10, 0))
adm_entry = ctk.CTkEntry(form_frame, width=300)
adm_entry.pack(padx=20, pady=5)

# Course
ctk.CTkLabel(form_frame, text="Course").pack(anchor="w", padx=20, pady=(10, 0))
course_entry = ctk.CTkEntry(form_frame, width=300)
course_entry.pack(padx=20, pady=5)

# Submit function
def submit():
    name = name_entry.get()
    adm = adm_entry.get()
    course = course_entry.get()

    if not name or not adm or not course:
        messagebox.showerror("Error", "All fields are required")
    else:
        messagebox.showinfo(
            "Success",
            f"Name: {name}\nAdm No: {adm}\nCourse: {course}"
        )
        name_entry.delete(0, "end")
        adm_entry.delete(0, "end")
        course_entry.delete(0, "end")

# Submit button
submit_btn = ctk.CTkButton(
    app,
    text="Submit",
    width=200,
    command=submit
)
submit_btn.pack(pady=20)

# Run app
app.mainloop()
