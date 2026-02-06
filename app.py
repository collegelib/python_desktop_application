import tkinter as tk

# Author: http://www.collegelib.com
# Documentation: https://www.collegelib.com/python-desktop-application-with-source-code/

def show_message():
    name = name_entry.get()

    if name.strip() == "":
        result_label.config(text="Please enter your name", fg="red")
    else:
        result_label.config(
            text=f"Hello {name}! Welcome to Collegelib 👋",
            fg="green"
        )

# Main window
window = tk.Tk()
window.title("Python Desktop App")
window.geometry("350x220")

# Heading
heading = tk.Label(
    window,
    text="Python Desktop App",
    font=("Arial", 14, "bold")
)
heading.pack(pady=10)

# Name label
name_label = tk.Label(window, text="Enter your name:")
name_label.pack()

# Input box
name_entry = tk.Entry(window, width=30)
name_entry.pack(pady=5)

# Button
submit_button = tk.Button(
    window,
    text="Submit",
    command=show_message
)
submit_button.pack(pady=10)

# Result label (updates here)
result_label = tk.Label(
    window,
    text="",
    font=("Arial", 11)
)
result_label.pack(pady=10)

# Start app
window.mainloop()
