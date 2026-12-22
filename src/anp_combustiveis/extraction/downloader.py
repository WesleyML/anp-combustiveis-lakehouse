import urllib
from anp_combustiveis.utils.logger import get_logger
from pathlib import Path

logger = get_logger(__name__)


def download_file(
    url: str,
    destination: str,
):


    logger.info(f"Iniciando download: {url}")

    try:

        Path(destination).parent.mkdir(
            parents=True,
            exist_ok=True,
        )


        urllib.request.urlretrieve(url,destination)


        logger.info(
            f"Download concluído: {destination}"
        )

        return "SUCCESS", None

    except Exception as e:
        logger.error(f"Erro ao baixar {url}: {e}")
        return "ERROR", str(e)

