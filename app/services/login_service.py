from pathlib import Path

from playwright.sync_api import Page, TimeoutError

from app.config.settings import settings
from app.core.logger import logger
from app.exceptions.custom_exceptions import LoginFailedException
from app.selectors.naukri_selectors import LoginSelectors
from app.utils.constants import (
    NAUKRI_LOGIN_URL,
    DEFAULT_TIMEOUT,
)


class LoginService:

    def __init__(self, page: Page, browser_manager):

        self.page = page
        self.browser_manager = browser_manager

    # ---------------------------------------------------------
    # Open Login Page
    # ---------------------------------------------------------

    def open_login_page(self):

        logger.info("Opening Naukri Login Page...")

        self.page.goto(NAUKRI_LOGIN_URL)

        self.page.wait_for_load_state("domcontentloaded")

    # ---------------------------------------------------------
    # Fill Email
    # ---------------------------------------------------------

    def fill_email(self):

        logger.info("Entering Email...")

        self.page.wait_for_selector(
            LoginSelectors.EMAIL_INPUT,
            timeout=DEFAULT_TIMEOUT
        )

        self.page.locator(
            LoginSelectors.EMAIL_INPUT
        ).fill(settings.EMAIL)

    # ---------------------------------------------------------
    # Fill Password
    # ---------------------------------------------------------

    def fill_password(self):

        logger.info("Entering Password...")

        self.page.locator(
            LoginSelectors.PASSWORD_INPUT
        ).fill(settings.PASSWORD)

    # ---------------------------------------------------------
    # Click Login
    # ---------------------------------------------------------

    def click_login(self):

        logger.info("Clicking Login Button...")

        self.page.get_by_role(
            "button",
            name="Login",
            exact=True
        ).click()

    # ---------------------------------------------------------
    # Wait Login
    # ---------------------------------------------------------

    def wait_for_login(self):

        logger.info("Waiting for Login Response...")

        self.page.wait_for_load_state("networkidle")

    # ---------------------------------------------------------
    # Check Logged In
    # ---------------------------------------------------------

    def is_logged_in(self):

        """
        This selector will be updated once
        we inspect the Home Page.
        """

        try:

            self.page.wait_for_selector(
                ".nI-gNb-drawer",
                timeout=5000
            )

            return True

        except TimeoutError:

            return False

    # ---------------------------------------------------------
    # Save Session
    # ---------------------------------------------------------

    # def save_session(self):

    #     logger.info("Saving Session...")

    #     self.browser_manager.save_session()

    # ---------------------------------------------------------
    # Login
    # ---------------------------------------------------------

    def login(self):

        self.open_login_page()

        if self.is_logged_in():

            logger.success("Already Logged In.")

            return

        self.fill_email()

        self.fill_password()

        self.click_login()

        self.wait_for_login()

        if self.is_logged_in():

            logger.success("Login Successful.")

            # self.save_session()

            return

        logger.error("Login Failed.")

        Path("logs").mkdir(exist_ok=True)

        self.page.screenshot(
            path="logs/login_failed.png",
            full_page=True
        )

        raise LoginFailedException(
            "Unable to login into Naukri."
        )