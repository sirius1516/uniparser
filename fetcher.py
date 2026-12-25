import requests


def fetch_page(url):
    """Download a web page and return its HTML as a string."""
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.text


if __name__ == '__main__':
    try:
        html = fetch_page('https://books.toscrape.com/')
        print(html[:500])
    except requests.exceptions.RequestException as error:
        print('Failed to download the page:', error)
