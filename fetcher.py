import requests
import time


USER_AGENT = 'UniParser/0.1 (+https://github.com/sirius1516/uniparser)'
REQUEST_DELAY = 1
# URL = 'https://books.toscrape.com/catalogue/page-1.html'


def fetch_page(url):
    """Download a web page and return its HTML as a string."""
    headers = {'User-Agent': USER_AGENT}
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    time.sleep(REQUEST_DELAY)
    return response.text


if __name__ == '__main__':
    urls = ['https://books.toscrape.com/', 'https://books.toscrape.com/catalogue/page-2.html']
    for url in urls:
        start = time.time()
        try:
            html = fetch_page(url)
            print(html[:500])
            print(start)
        except requests.exceptions.RequestException as error:
            print('Failed to download page:', error)


# if __name__ == '__main__':
#     start = time.time()
#     try:
#         html = fetch_page('https://books.toscrape.com/')
#         print(html[:500])
#         print(time.time() - start)
#     except requests.exceptions.RequestException as error:
#         print('Failed to download the page:' error)
#     print('PAUSE')
#     start = time.time()
#     try:
#         html = fetch_page('https://books.toscrape.com/catalogue/page-2.html')
#         print(html[:500])
#         print(time.time() - start)
#     except requests.exceptions.RequestException as error:
#         print('Failed to download the page:', error)
