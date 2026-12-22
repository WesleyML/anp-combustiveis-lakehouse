import urllib
from anp_combustiveis.utils.logger import get_logger

logger = get_logger(__name__)


def download_file(
    url: str,
    destination: str,
) -> bool:
    """
    Faz download de um arquivo.

    Retorna:
        True  -> arquivo baixado
        False -> arquivo inexistente ou inválido
    """

    logger.info(f"Iniciando download: {url}")

    try:

        urllib.request.urlretrieve(url,destination)


        logger.info(
            f"Download concluído: {destination}"
        )

        return "SUCCESS", None

    except Exception as e:
        logger.error(f"Erro ao baixar {url}: {e}")
        return "ERROR", str(e)

