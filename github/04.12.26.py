import requests
from bs4 import BeautifulSoup as BS
from urllib.parse import urljoin

URL = 'https://www.studiovaguedamour.com/'
HEADERS = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36'
}

def get_html(url, params=None):
    return requests.get(url, headers=HEADERS, params=params, timeout=15)

def get_data(html, base_url):
    bs = BS(html, features='html.parser')
    data = {
        'title': bs.title.get_text(strip=True) if bs.title else '',
        'headings': [],
        'paragraphs': [],
        'links': [],
        'images': [],
    }

    for tag in bs.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6']):
        text = tag.get_text(strip=True)
        if text:
            data['headings'].append({'tag': tag.name, 'text': text})
    for p in bs.find_all('p'):
        text = p.get_text(strip=True)
        if text:
            data['paragraphs'].append(text)

    for a in bs.find_all('a', href=True):
        text = a.get_text(strip=True)
        data['links'].append({'text': text, 'url': urljoin(base_url, a['href'])})

    for img in bs.find_all('img'):
        src = img.get('src') or img.get('data-src')
        if src:
            data['images'].append({'alt': img.get('alt', ''), 'src': urljoin(base_url, src)})

    return data

def parsing_site():
    response = get_html(URL)
    if response.status_code == 200:
        return get_data(response.text, URL)
    else:
        raise Exception(f'Ошибка парсинга! Код: {response.status_code}')

if __name__ == '__main__':
    result = parsing_site()
    print('Title:', result['title'])
    for key in ('headings', 'paragraphs', 'links', 'images'):
        print(f'\n=== {key} ({len(result[key])}) ===')
        for item in result[key]:
            print(item)