from urllib.parse import quote_plus


class NaukriURLBuilder:

    @staticmethod
    def build_search_url(
        keyword: str,
        location: str,
        experience: int,
    ) -> str:

        keyword_slug = keyword.lower().replace(" ", "-")
        location_slug = location.lower().replace(" ", "-")

        keyword_query = quote_plus(keyword)
        location_query = quote_plus(location)

        return (
            f"https://www.naukri.com/"
            f"{keyword_slug}-jobs-in-{location_slug}"
            f"?k={keyword_query}"
            f"&l={location_query}"
            f"&experience={experience}"
        )