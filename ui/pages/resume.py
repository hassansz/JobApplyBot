import customtkinter as ctk

class ResumePage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        ctk.CTkLabel(self, text="Resume Manager", font=("Arial", 28, "bold")).pack(pady=20)