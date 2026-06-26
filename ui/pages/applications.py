import customtkinter as ctk

class ApplicationsPage(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        ctk.CTkLabel(self, text="Applications", font=("Arial", 28, "bold")).pack(pady=20)