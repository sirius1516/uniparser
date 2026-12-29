import requests
import time
from robots import is_allowed


USER_AGENT = 'UniParser/0.1 (+https://github.com/sirius1516/uniparser)'
REQUEST_DELAY = 1


def fetch_page(url):
    """Download a web page and return its HTML as a string."""
    if not is_allowed(url):
        raise PermissionError(f'robots.txt disallows fetching: {url}')
    headers = {'User-Agent': USER_AGENT}
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    time.sleep(REQUEST_DELAY)
    return response.text


if __name__ == '__main__':
    urls = ['https://books.toscrape.com/',
            'https://books.toscrape.com/catalogue/page-2.html',
            'https://www.python.org/~guido/orlijn/',
            ]
    start = time.time()
    for url in urls:
        try:
            html = fetch_page(url)
            print(html[:500])
            print(time.time() - start)
        except (requests.exceptions.RequestException, PermissionError) as error:
            print('Failed to download page:', error)
