import customtkinter as ctk


class SearchPage(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        ctk.CTkLabel(
            self,
            text="Search Jobs",
            font=("Arial",28,"bold")
        ).pack(pady=20)

        self.keyword = ctk.CTkEntry(
            self,
            width=400,
            placeholder_text="Keyword"
        )

        self.keyword.pack(pady=10)

        self.location = ctk.CTkEntry(
            self,
            width=400,
            placeholder_text="Location"
        )

        self.location.pack(pady=10)

        self.search_button = ctk.CTkButton(
            self,
            text="Search"
        )

        self.search_button.pack(pady=20)
