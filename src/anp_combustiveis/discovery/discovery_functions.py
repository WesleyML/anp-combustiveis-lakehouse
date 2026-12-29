import requests
from bs4 import BeautifulSoup
from delta.tables import DeltaTable
from pyspark.sql.types import StructType, StructField, StringType , TimestampType,BooleanType
from datetime import datetime, timezone
from anp_combustiveis.utils.logger import get_logger
from anp_combustiveis.config.settings import Settings


settings = Settings(catalog=dbutils.widgets.get("catalog"))
logger = get_logger(__name__)


def discover_links_arq(url_pagina: str) -> list[str]:

    try:

        logger.info(f"Iniciando descoberta dos links de download da página: {url_pagina}")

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

        logger.info(f"Links descobertos com sucesso: {url_pagina}")

        return links

    except Exception:
        logger.exception(f"Erro na descoberta de links. Página: {url_pagina}")
        raise


def filter_links(links: list[str], *padroes: str , operador: callable = all) -> list[str]:

    try:
        logger.info(f"Iniciando filtragem dos links descobertos. Filtragem por links que contem {operador} {padroes}")

        filtered_links =  [
        link
        for link in links
        if operador(
            padrao.lower() in link.lower()
            for padrao in padroes
        )
        ]

        logger.info(f"Fltragem concluída com sucesso")

        return filtered_links


    except Exception:
        logger.exception(f"Erro na filtragem dos links")
        raise



def insert_discovered_files(spark, urls: list, granularity_level: str) -> None:

    try:
        logger.info(f"Iniciando insert dos novos links descobertos na tabela control_files. Granularidade: {granularity_level}")

        table_name = settings.control_files
        urls = list(dict.fromkeys(urls))

        if not urls:
            return

        schema = StructType([
            StructField("file_name", StringType(), False),
            StructField("file_path", StringType(), True),
            StructField("url", StringType(), False),
            StructField("status", StringType(), False),
            StructField("granularity_level", StringType(), False),
            StructField("discovered_at", TimestampType(), True),
            StructField("downloaded_at", TimestampType(), True),
            StructField("error_message", StringType(), True),
            StructField("processed_bronze", BooleanType(), False),
            StructField("processed_bronze_at", TimestampType(), True),
        ])  

        data = [(url.split("/")[-1], None,url, "PENDING", granularity_level, datetime.now(timezone.utc), None, None, False, None) for url in urls]

        df = spark.createDataFrame(data, schema)

        delta_table = DeltaTable.forName(spark, table_name)

        (
            delta_table.alias("target")
            .merge(
                df.alias("source"),
                "target.url = source.url"
            )
            .whenNotMatchedInsertAll()
            .execute()
        )

        logger.info(f"Novos Links inseridos com sucesso. Granularidade: {granularity_level}")

    except Exception:
        logger.exception(f"Erro na inserção de novos links na tabela control_files: {granularity_level}")
        raise
