import httpx
from selectolax.parser import HTMLParser
import time
from urllib.parse import urljoin

def get_html(baseurl, page):
   
    headers = {
        'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:142.0) Gecko/20100101 Firefox/142.0'
    }
    resp = httpx.get(baseurl + str(page), headers=headers, follow_redirects=True)
    try:
        resp.raise_for_status()
    except httpx.HTTPStatusError as exc:
        print(
            f"Error response {exc.response.status_code} while requesting {exc.request.url!r}.Page Exceded"
        )
        return False
 
    html = HTMLParser(resp.text)
    return html

def parse_search_page(html: HTMLParser):
    products = html.css('li.VcGDfKKy_dvNbxUqm29K')
    for product in products:
        yield urljoin('https://www.rei.com', product.css_first('a').attributes['href'])


def scrape(html, sel):
    try:
        return html.css_first(sel).text()
    except AttributeError:
        return None

def parse(html):
    products = html.css('li.VcGDfKKy_dvNbxUqm29K')

    for product in products:
        item = {
            'brand': scrape(product, 'span[data-ui=product-brand]'),
            'title': scrape(product, 'span[data-ui=product-title]'),
            'price': scrape(product, 'span[data-ui=sale-price]'),
            'compare': scrape(product, 'span[data-ui=compare-at-price]'),
        }
        yield item

def main():
    baseurl = ('https://www.rei.com/c/camping-and-hiking/f/scd-deals?page=')
    for x in range (1, 100):
        print(f"mengambil halaman: {x}")
        html = get_html(baseurl, x)
        if html is False:
            break
        data =  parse_search_page(html)
        for item in data:
            print(item)
        time.sleep(1)

if __name__ == '__main__':
    main()
  