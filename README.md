# Naukri Auto Apply

Automated job search and application tool for Naukri.com using Playwright.

## Project Structure
- app/config - configuration settings
- app/core - browser and logging core utilities
- app/database - database connection and models
- app/models - data models (job, user profile)
- app/playwright - playwright browser manager
- app/scheduler - job scheduling logic
- app/services - core business logic (login, search, filter, apply, resume match, notifications)
- app/utils - helper functions and constants
- tests - unit tests

## Setup
1. Copy `.env.example` to `.env` and fill in your credentials.
2. Install dependencies: `pip install -r requirements.txt`
3. Run: `python app/main.py`
