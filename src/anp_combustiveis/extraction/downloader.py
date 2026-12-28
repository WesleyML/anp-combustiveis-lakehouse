from pypdl import Pypdl
from pathlib import Path
from anp_combustiveis.utils.logger import get_logger

logger = get_logger(__name__)


def download_file(
    url: str,
    destination: str,
    max_retries: int = 5,
    segments: int = 5
):
    

    try:

        logger.info(f"Iniciando download: {url}")

        dest = Path(destination)
        dest.parent.mkdir(parents=True, exist_ok=True)

        dl = Pypdl(max_concurrent=5)

        result = dl.start(
            url=url,
            file_path=str(dest),
            multisegment=True,
            segments=segments,
            retries=max_retries,
            block=True,
            display=False, 
        )

        if result is None:
            logger.error(f"Download falhou: {url}")
            return "ERROR", "pypdl returned None (download failed)"

        logger.info(f"Download concluído: {destination}")
        return "SUCCESS", None

    except Exception as e:
        logger.error(f"Erro ao baixar {url}: {e}")
        return "ERROR", str(e)
