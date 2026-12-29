from bs4 import BeautifulSoup


def clean_html(html):
    """Return the visible text from an html page without scripts and styles."""
    soup = BeautifulSoup(html, 'html.parser')
    for tag in soup(['script', 'style']):
        tag.decompose()
    return soup.get_text(separator=' ', strip=True)
