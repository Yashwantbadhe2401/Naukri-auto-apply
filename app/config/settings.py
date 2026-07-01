from dotenv import load_dotenv
import os

load_dotenv()


class Settings:

    EMAIL = os.getenv("NAUKRI_EMAIL")
    print("EMAIL IN CONFIG FILE : ", EMAIL)

    PASSWORD = os.getenv("NAUKRI_PASSWORD")

    HEADLESS = os.getenv("HEADLESS", "False").lower() == "true"

    SEARCH_KEYWORDS = [
        keyword.strip()
        for keyword in os.getenv("SEARCH_KEYWORDS", "").split(",")
        if keyword.strip()
    ]

    SEARCH_LOCATION = [
        location.strip()
        for location in os.getenv("SEARCH_LOCATION", "").split(",")
        if location.strip()
    ]

    EXPERIENCE = int(os.getenv("EXPERIENCE", 1))

    DATABASE = os.getenv("DATABASE", "data/naukri.db")

    MAX_APPLY_PER_DAY = int(os.getenv("MAX_APPLY_PER_DAY", 20))

    BROWSER = os.getenv("BROWSER", "chrome")

    CHROME_PROFILE = os.getenv(
    "CHROME_PROFILE",
    "browser_data/chrome_profile"
    )
#     SESSION_FILE = os.getenv(
#     # "SESSION_FILE",
#     "browser_data/state.json"
# )


settings = Settings()