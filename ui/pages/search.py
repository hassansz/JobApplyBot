import customtkinter as ctk
from tkinter import ttk

from controllers.search_controller import SearchController


class SearchPage(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        # =========================
        # Title
        # =========================

        title = ctk.CTkLabel(
            self,
            text="Search Jobs",
            font=("Arial", 28, "bold")
        )

        title.pack(pady=20)

        # =========================
        # Search Form
        # =========================

        form = ctk.CTkFrame(self)

        form.pack(
            fill="x",
            padx=20
        )

        self.keyword = ctk.CTkEntry(
            form,
            width=250,
            placeholder_text="Keyword"
        )

        self.keyword.grid(
            row=0,
            column=0,
            padx=10,
            pady=10
        )

        self.location = ctk.CTkEntry(
            form,
            width=250,
            placeholder_text="Location"
        )

        self.location.grid(
            row=0,
            column=1,
            padx=10,
            pady=10
        )

        self.remote = ctk.CTkCheckBox(
            form,
            text="Remote"
        )

        self.remote.grid(
            row=0,
            column=2,
            padx=10
        )

        # =========================
        # Controller
        # =========================

        self.controller = SearchController(self)

        self.search_button = ctk.CTkButton(
            form,
            text="Search",
            command=self.controller.search
        )

        self.search_button.grid(
            row=0,
            column=3,
            padx=20
        )

        # =========================
        # Sources
        # =========================

        source_frame = ctk.CTkFrame(self)

        source_frame.pack(
            fill="x",
            padx=20,
            pady=10
        )

        self.linkedin = ctk.CTkCheckBox(
            source_frame,
            text="LinkedIn"
        )

        self.linkedin.select()
        self.linkedin.pack(
            side="left",
            padx=10
        )

        self.indeed = ctk.CTkCheckBox(
            source_frame,
            text="Indeed"
        )

        self.indeed.pack(
            side="left",
            padx=10
        )

        self.greenhouse = ctk.CTkCheckBox(
            source_frame,
            text="Greenhouse"
        )

        self.greenhouse.select()

        self.greenhouse.pack(
            side="left",
            padx=10
        )

        self.lever = ctk.CTkCheckBox(
            source_frame,
            text="Lever"
        )

        self.lever.select()

        self.lever.pack(
            side="left",
            padx=10
        )

        # =========================
        # Results Table
        # =========================

        table_frame = ctk.CTkFrame(self)

        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        columns = (
            "Title",
            "Company",
            "Location",
            "Source",
            "Status"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        for column in columns:

            self.table.heading(
                column,
                text=column
            )

            self.table.column(
                column,
                width=180,
                anchor="center"
            )

        self.table.pack(
            fill="both",
            expand=True
        )

    def add_job(
        self,
        title,
        company,
        location,
        source,
        status
    ):

        self.table.insert(
            "",
            "end",
            values=(
                title,
                company,
                location,
                source,
                status
            )
        )

    def clear_jobs(self):

        for item in self.table.get_children():

            self.table.delete(item)