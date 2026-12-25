import requests


USER_AGENT = "UniParser 0.1, + (https://github.com/sirius1516/uniparser)"


def fetch_page(url):
    """Download a web page and return its HTML as a string."""
    headers = {'User-Agent': USER_AGENT}
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    return response.text


if __name__ == '__main__':
    try:
        html = fetch_page('https://books.toscrape.com/')
        print(html[:500])
    except requests.exceptions.RequestException as error:
        print('Failed to download the page:', error)
