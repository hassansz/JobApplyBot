from automation.browser import Browser


class Scraper:

    def __init__(self):

        self.browser = Browser()

        self.page = self.browser.start()

    def close(self):

        self.browser.stop()