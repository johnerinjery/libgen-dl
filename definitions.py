from bs4 import BeautifulSoup
import requests
base_url = "https://libgen.bz/"

def search_url(query:str):
    return base_url + "index.php?" + "req=" + "+".join(query.split()) + "&res=100"

def return_markdown(url):
    r = requests.get(url)
    return r.content

def table_dict_generator(html):
    table_dict = {}
    soup = BeautifulSoup(html, "html.parser")
    table = soup.find("tbody")
    tr = table.find_all("tr")
    for i in enumerate(tr):
        tr_ = i[1]
        seq = i[0] + 1
        td = tr_.find_all("td")
        
        name = str(td[0].find_all("a", recursive=False)[0].text)
        authors = str(td[1].text)
        publisher = str(td[2].text)
        year = str(td[3].text)
        lang = str(td[4].text)
        pages = str(td[5].text)
        size = str(td[6].text)
        ext = str(td[7].text)
        link = str(td[8].find("a")["href"])
        
        table_dict[seq] = [name, authors, publisher, year, lang, pages, size, ext, link]

    return table_dict

def scrape_download_link(html):
    soup = BeautifulSoup(html, "html.parser")
    link = soup.find("a", string="GET")["href"]
    return link

def download_as_pdf(name,url):
    r = requests.get(base_url + url, headers = {"User-Agent": "Mozilla/5.0"}, stream=True)
    r.raise_for_status()
    with open(f"{name}.pdf", "wb") as f:
        for chunk in r.iter_content(chunk_size=8192):
            if chunk:
                print("-",end="")
                f.write(chunk)


