from pathlib import Path
import requests
from src.anp_combustiveis.utils.logger import get_logger

logger = get_logger(__name__)


def download_file(
    url: str,
    destination: str,
    timeout: int = 30
) -> bool:
    """
    Faz download de um arquivo.

    Retorna:
        True  -> arquivo baixado
        False -> arquivo inexistente ou inválido
    """

    logger.info(f"Iniciando download: {url}")

    try:
        response = requests.get(url, timeout=timeout)

        if response.status_code != 200:
            logger.warning(f"Status HTTP {response.status_code} para {url}")
            return False

        Path(destination).parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        with open(destination, "wb") as f:
            f.write(response.content)

        logger.info(
            f"Download concluído: {destination}"
        )

        return True

    except Exception as e:
        logger.error(f"Erro ao baixar {url}: {e}")
        return False

