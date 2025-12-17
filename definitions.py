from bs4 import BeautifulSoup
import requests
import textwrap

MAXWIDTH = 40
base_url = "https://libgen.bz/"

def search_url(query:str):
    return base_url + "index.php?" + "req=" + "+".join(query.split()) + "&res=100"

def return_markdown(url):
    r = requests.get(url)
    return r.content

def table_list_generator(html):
    table_list = []
    soup = BeautifulSoup(html, "html.parser")
    table = soup.find("tbody")
    tr = table.find_all("tr")
    for i in enumerate(tr):
        tr_ = i[1]
        td = tr_.find_all("td")
        try:
            name = str(td[0].find_all("a", recursive=False)[0].text)
            authors = str(td[1].text)
            publisher = str(td[2].text)
            year = str(td[3].text)
            lang = str(td[4].text)
            pages = str(td[5].text)
            size = str(td[6].text)
            ext = str(td[7].text)
            link = str(td[8].find("a")["href"])
            
            table_list.append({"title":name, "author" :authors, "publisher" :publisher, "year":year, "lang":lang, "pages": pages, "size" : size, "ext" : ext, "link" :link})
        except:
            continue

    return table_list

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
                f.write(chunk)

def wrap(s, width=MAXWIDTH):
    return "\n".join(textwrap.wrap(s, width))

def truncate(s, n=30):
    return s if len(s) <= n else s[: n - 3] + ".."

def parse_choices(s, n):
    out = []
    for i in s:
        if 0 <= i < n:
            out.append(i)
        else:
            print(f"Invalid selection: {i + 1}")
    return out