from pathlib import Path

from playwright.sync_api import sync_playwright, BrowserContext, Page

from app.config.settings import settings
from app.core.logger import logger


class BrowserManager:
    """
    Browser Manager

    Responsible for:
    - Launching Google Chrome
    - Managing Browser Context
    - Creating Pages
    - Closing Browser
    """

    def __init__(self):

        self.playwright = None
        self.context: BrowserContext | None = None
        self.page: Page | None = None

    def start(self) -> Page:

        logger.info("Starting Playwright...")

        self.playwright = sync_playwright().start()

        profile_path = Path("browser_data/CHROME_PROFILE")
        profile_path.mkdir(parents=True, exist_ok=True)

        logger.info("Launching Google Chrome...")

        self.context = self.playwright.chromium.launch_persistent_context(
            user_data_dir=str(profile_path),
            channel="chrome",
            headless=settings.HEADLESS,
            slow_mo=300,
            viewport={"width": 1366, "height": 768},
            args=[
                "--start-maximized",
            ],
        )

        pages = self.context.pages

        if pages:
            self.page = pages[0]
        else:
            self.page = self.context.new_page()

        logger.success("Google Chrome Started Successfully.")

        return self.page

    def new_page(self) -> Page:
        """
        Open a new browser tab.
        """

        logger.info("Opening New Tab...")

        return self.context.new_page()

    def close(self):

        logger.info("Closing Browser...")

        if self.context:
            self.context.close()

        if self.playwright:
            self.playwright.stop()

        logger.success("Browser Closed Successfully.")