from bs4 import BeautifulSoup


def parse_page(soup: BeautifulSoup) -> list:
    """Parse the HTML content of a page and extract relevant data."""
    parts = []

    # parts are sections of page that are under class="Part"
    # each part contains
    # heading -> span with class="HTitleText1"
    # paragraph heading -> p tag with class="MarginalNote" | replace "Marginal note:"
    # get everything from subsequent text parts

    return parts
