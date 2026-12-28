from pyspark.sql import functions as F
import re
from pathlib import Path
import zipfile
import shutil
from anp_combustiveis.utils.logger import get_logger

logger = get_logger(__name__)


def normalize_name(name: str) -> str:
    return '_'.join(re.sub(r'[^a-zA-Z0-9]',' ',name.lower()).split())


def unzip(path_zip: str, path_tmp:str, path_dest: str):

    logger.info(f"Iniciando extração do arquivo: {path_zip}")

    try:
        Path(path_tmp).mkdir(parents=True, exist_ok=True)

        with zipfile.ZipFile(path_zip, "r") as zf:
            zf.extractall(path_tmp)

        shutil.copytree(path_tmp, path_dest, dirs_exist_ok=True)
        shutil.rmtree(path_tmp)

        logger.info(f"Extração concluída em: {path_dest}")

    except Exception as e:
        logger.error(f"Erro ao Extrair {path_zip}: {e}")