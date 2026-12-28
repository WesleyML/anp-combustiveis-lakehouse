import requests
from bs4 import BeautifulSoup


def discover_links_arq(url_pagina: str) -> list[str]:

    response = requests.get(url_pagina, timeout=60)
    response.raise_for_status()

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    links = []

    for tag in soup.find_all("a", href=True):

        href = tag["href"]

        if href.lower().endswith((".csv", ".xls", ".xlsx","zip","etanol")):
            links.append(href)

    return links

def filter_links(
    links: list[str],
    *padroes: str ,
    operador: callable = any
) -> list[str]:

    return [
        link
        for link in links
        if operador(
            padrao.lower() in link.lower()
            for padrao in padroes
        )
    ]
