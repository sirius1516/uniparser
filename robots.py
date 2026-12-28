from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser

USER_AGENT = 'UniParser'


def is_allowed(url):
    """Return True if robots.txt of the site allows fetching the url."""
    parts = urlparse(url)
    robots_url = f'{parts.scheme}://{parts.netloc}/robots.txt'
    parser = RobotFileParser()
    parser.set_url(robots_url)
    parser.read()
    return parser.can_fetch(USER_AGENT, url)


if __name__ == '__main__':
    print(is_allowed('https://books.toscrape.com/catalogue/page-2.html'))
    print(is_allowed('https://books.toscrape.com/'))
    print(is_allowed('https://www.python.org/~guido/orlijn/'))
