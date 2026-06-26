import customtkinter as ctk


class DashboardPage(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        title = ctk.CTkLabel(
            self,
            text="Dashboard",
            font=("Arial", 28, "bold")
        )

        title.pack(pady=20)

        self.jobs = ctk.CTkLabel(
            self,
            text="Jobs Found : 0",
            font=("Arial",18)
        )

        self.jobs.pack(pady=10)

        self.applied = ctk.CTkLabel(
            self,
            text="Applications : 0",
            font=("Arial",18)
        )

        self.applied.pack()