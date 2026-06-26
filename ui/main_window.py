import customtkinter as ctk

from ui.theme import *

from ui.sidebar import Sidebar

from ui.pages.dashboard import DashboardPage
from ui.pages.search import SearchPage
from ui.pages.applications import ApplicationsPage
from ui.pages.resume import ResumePage
from ui.pages.ai import AIPage
from ui.pages.settings import SettingsPage


class MainWindow(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("JobApplyBot AI")

        self.geometry("1400x850")

        self.minsize(1200, 700)

        self.sidebar = Sidebar(
            self,
            self.show_page
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.container = ctk.CTkFrame(self)

        self.container.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.pages = {}

        self.pages["dashboard"] = DashboardPage(self.container)
        self.pages["search"] = SearchPage(self.container)
        self.pages["applications"] = ApplicationsPage(self.container)
        self.pages["resume"] = ResumePage(self.container)
        self.pages["ai"] = AIPage(self.container)
        self.pages["settings"] = SettingsPage(self.container)

        self.show_page("dashboard")

    def show_page(self, name):

        for page in self.pages.values():
            page.pack_forget()

        self.pages[name].pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )