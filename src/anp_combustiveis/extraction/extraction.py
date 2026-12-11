from source_data import *
from downloader import download_file
from config.settings import Settings
import os

settings = Settings()

URL_PAGINA = (
    "https://www.gov.br/anp/pt-br/centrais-de-conteudo/"
    "dados-abertos/serie-historica-de-precos-de-combustiveis"
)

def baixar_arquivos(links, subpasta):
    destino_base = os.path.join(settings.landing, subpasta)

    for link in links:
        nome_arquivo = link.split("/")[-1]

        destino = os.path.join(destino_base, nome_arquivo)

        download_file(link, destino)


# Descobrir links
links = discover_links_csv(URL_PAGINA)

# Filtrar conjuntos
links_semestrais = filter_links(links, "gasolina", "etanol", "dsas", operador=all)
links_mensais = filter_links(links, "gasolina", "etanol", "dsan", operador=all)
links_ultimas = filter_links(links, "gasolina", "etanol", "ultimas", "qus", operador=all)

# Baixar
baixar_arquivos(links_semestrais, "semestrais")
baixar_arquivos(links_mensais, "mensais")
baixar_arquivos(links_ultimas, "ultimas_semanas")