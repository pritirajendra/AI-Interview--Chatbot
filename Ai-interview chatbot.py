import customtkinter as ctk
from dashboard import dashboard

def login():
    root.withdraw()
    dashboard()

root = ctk.CTk()
root.geometry("500x400")
root.title("AI Interview Bot")

title = ctk.CTkLabel(root,
                     text="AI Interview Preparation Bot",
                     font=("Arial", 24))
title.pack(pady=30)

user = ctk.CTkEntry(root,
                    placeholder_text="Username")
user.pack(pady=10)

password = ctk.CTkEntry(root,
                        placeholder_text="Password",
                        show="*")
password.pack(pady=10)

btn = ctk.CTkButton(root,
                    text="Login",
                    command=login)
btn.pack(pady=20)

root.mainloop()