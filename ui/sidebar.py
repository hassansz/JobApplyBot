import customtkinter as ctk


class Sidebar(ctk.CTkFrame):

    def __init__(self, master, callback):

        super().__init__(master, width=220, corner_radius=0)

        self.pack_propagate(False)

        title = ctk.CTkLabel(
            self,
            text="JobApplyBot",
            font=("Arial", 24, "bold")
        )

        title.pack(pady=(20, 30))

        buttons = [
            ("🏠 Dashboard", "dashboard"),
            ("🔍 Search Jobs", "search"),
            ("📨 Applications", "applications"),
            ("📄 Resume", "resume"),
            ("🤖 AI Assistant", "ai"),
            ("⚙ Settings", "settings")
        ]

        for text, page in buttons:

            btn = ctk.CTkButton(
                self,
                text=text,
                width=180,
                command=lambda p=page: callback(p)
            )

            btn.pack(pady=8)