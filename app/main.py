from app.config.settings import settings
from app.core.browser import BrowserManager
from app.core.logger import logger

from app.services.login_service import LoginService
from app.services.job_search_service import JobSearchService


def main():
    logger.info("=" * 70)
    logger.info("Starting Naukri Auto Apply Bot")
    logger.info("=" * 70)

    browser = BrowserManager()

    try:
        # ---------------------------------------------------------
        # Start Browser
        # ---------------------------------------------------------
        page = browser.start()

        # ---------------------------------------------------------
        # Login
        # ---------------------------------------------------------
        login_service = LoginService(page, browser)
        login_service.login()

        logger.success("Login Module Completed Successfully.")

        # ---------------------------------------------------------
        # Search Jobs
        # ---------------------------------------------------------
        job_search_service = JobSearchService(page)

        jobs = job_search_service.search_jobs(
            keyword=settings.SEARCH_KEYWORDS[0],
            location=settings.SEARCH_LOCATION[0],
            experience=settings.EXPERIENCE,
        )

        logger.success(f"Total Jobs Found : {len(jobs)}")

        # ---------------------------------------------------------
        # Print Jobs (Temporary)
        # ---------------------------------------------------------
        for index, job in enumerate(jobs, start=1):
            print("=" * 80)

            print(f"Job {index}")

            print(f"Title       : {job.title}")

            print(f"Company     : {job.company}")

            print(f"Experience  : {job.experience}")

            print(f"Location    : {job.location}")

            print(f"Posted      : {job.posted_date}")

            print(f"Skills      : {', '.join(job.skills)}")

            print(f"URL         : {job.job_url}")

            print("=" * 80)
            
            logger.info(f"{index}. {job.title} | {job.company}")

    except Exception as e:
        logger.exception(f"Application Error : {e}")

    finally:
        input("\nPress ENTER to close browser...")
        browser.close()


if __name__ == "__main__":
    main()