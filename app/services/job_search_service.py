from typing import List

from playwright.sync_api import Page, Locator

from app.core.logger import logger
from app.models.job import Job
from app.selectors.naukri_selectors import JobSelectors
from app.utils.constants import DEFAULT_TIMEOUT
from app.utils.url_builder import NaukriURLBuilder


class JobSearchService:
    """
    Handles searching jobs on Naukri using direct search URLs.
    """

    def __init__(self, page: Page):
        self.page = page

    # ==========================================================
    # Open Search Result Page
    # ==========================================================

    def open_search_page(
        self,
        keyword: str,
        location: str,
        experience: int,
    ) -> None:

        url = NaukriURLBuilder.build_search_url(
            keyword=keyword,
            location=location,
            experience=experience,
        )

        logger.info(f"Opening Search URL : {url}")

        self.page.goto(
            url,
            wait_until="domcontentloaded"
        )

        logger.info(f"Current URL : {self.page.url}")

        logger.info(f"Page Title : {self.page.title()}")

        logger.success("Search Page Loaded.")

    # ==========================================================
    # Wait For Results
    # ==========================================================

    def wait_for_results(self) -> None:

        logger.info("Waiting For Search Results...")

        self.page.wait_for_selector(
            JobSelectors.JOB_CARD,
            timeout=DEFAULT_TIMEOUT,
        )

        logger.success("Search Results Loaded.")

    # ==========================================================
    # Get Job Cards
    # ==========================================================

    def get_job_cards(self) -> Locator:

        cards = self.page.locator(
            JobSelectors.JOB_CARD
        )

        logger.success(
            f"Total Jobs Found : {cards.count()}"
        )

        return cards

    # ==========================================================
    # Extract Jobs
    # ==========================================================
    def extract_jobs(self) -> List[Job]:

        logger.info("Extracting Jobs...")

        cards = self.get_job_cards()

        jobs: List[Job] = []

        total = cards.count()

        logger.info(f"Processing {total} Jobs")

        for i in range(total):

            try:

                card = cards.nth(i)

                title_locator = card.locator(JobSelectors.TITLE)

                company_locator = card.locator(JobSelectors.COMPANY)

                experience_locator = card.locator(JobSelectors.EXPERIENCE)

                location_locator = card.locator(JobSelectors.LOCATION)

                description_locator = card.locator(JobSelectors.DESCRIPTION)

                skills_locator = card.locator(JobSelectors.SKILLS)

                posted_locator = card.locator(JobSelectors.POSTED_DATE)

                title = title_locator.inner_text().strip()

                company = company_locator.inner_text().strip()

                experience = experience_locator.inner_text().strip()

                location = location_locator.inner_text().strip()

                description = description_locator.inner_text().strip()

                posted_date = posted_locator.inner_text().strip()

                job_url = title_locator.get_attribute("href") or ""

                job_id = card.get_attribute("data-job-id") or ""

                skills = []

                for j in range(skills_locator.count()):

                    skills.append(
                        skills_locator.nth(j).inner_text().strip()
                    )

                jobs.append(

                    Job(

                        job_id=job_id,

                        title=title,

                        company=company,

                        experience=experience,

                        location=location,

                        description=description,

                        skills=skills,

                        posted_date=posted_date,

                        job_url=job_url,
                    )

                )

            except Exception as e:

                logger.error(f"Unable to Parse Job {i+1}")

                logger.exception(e)

        logger.success(f"Successfully Parsed {len(jobs)} Jobs")

        return jobs



    # ==========================================================
    # Search Jobs
    # ==========================================================

    def search_jobs(
        self,
        keyword: str,
        location: str,
        experience: int,
    ) -> List[Job]:

        self.open_search_page(
            keyword,
            location,
            experience,
        )

        self.wait_for_results()

        return self.extract_jobs()