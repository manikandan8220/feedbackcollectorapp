import tkinter as tk
from tkinter import messagebox

# Function to reset form fields
def reset_form():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    feedback_text.delete("1.0", tk.END)
    thank_label.config(text="")

# Function to submit feedback
def submit_feedback():
    name = name_entry.get()
    email = email_entry.get()
    feedback = feedback_text.get("1.0", tk.END).strip()

    if not name or not email or not feedback:
        messagebox.showwarning("Incomplete Form", "Please fill all fields!")
    else:
        thank_label.config(text=f"Thank you, {name}! Your feedback has been received.", fg="green")
        # Here you can also save feedback to a file or database if needed
        # Example: print to console
        print(f"Name: {name}\nEmail: {email}\nFeedback:\n{feedback}\n{'-'*40}")

# Main Window
root = tk.Tk()
root.title("Feedback Collector")
root.geometry("400x400")
root.resizable(False, False)

# Frame for the form
form_frame = tk.Frame(root, padx=20, pady=20)
form_frame.pack(pady=20, fill="both", expand=True)

# Name Label and Entry
name_label = tk.Label(form_frame, text="Name:")
name_label.grid(row=0, column=0, sticky="w", pady=(0,5))
name_entry = tk.Entry(form_frame, width=40)
name_entry.grid(row=0, column=1, pady=(0,5))

# Email Label and Entry
email_label = tk.Label(form_frame, text="Email:")
email_label.grid(row=1, column=0, sticky="w", pady=(0,5))
email_entry = tk.Entry(form_frame, width=40)
email_entry.grid(row=1, column=1, pady=(0,5))

# Feedback Label and Text Widget
feedback_label = tk.Label(form_frame, text="Feedback:")
feedback_label.grid(row=2, column=0, sticky="nw", pady=(0,5))
feedback_text = tk.Text(form_frame, width=30, height=8, wrap="word")
feedback_text.grid(row=2, column=1, pady=(0,5))

# Scrollbar for Text widget
scrollbar = tk.Scrollbar(form_frame, command=feedback_text.yview)
scrollbar.grid(row=2, column=2, sticky="ns", pady=(0,5))
feedback_text.config(yscrollcommand=scrollbar.set)

# Buttons: Submit and Reset
submit_button = tk.Button(form_frame, text="Submit", width=12, command=submit_feedback)
submit_button.grid(row=3, column=0, pady=10)

reset_button = tk.Button(form_frame, text="Reset", width=12, command=reset_form)
reset_button.grid(row=3, column=1, pady=10, sticky="w")

# Thank you Label
thank_label = tk.Label(root, text="", font=("Arial", 10))
thank_label.pack(pady=10)

# Run the application
root.mainloop()
