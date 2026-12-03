from pathlib import Path

import requests

from anp_combustiveis.config.settings import ANP_URL_TEMPLATE
from anp_combustiveis.utils.logger import get_logger

log = get_logger(__name__)


def build_url(ano: int, semestre: int) -> str:
    if semestre not in (1, 2):
        raise ValueError("semestre deve ser 1 ou 2")
    return ANP_URL_TEMPLATE.format(ano=ano, semestre=semestre)


def download_period(ano: int, semestre: int, dest_dir: str, timeout: int = 120) -> Path:
    """Baixa o CSV do semestre para dest_dir (ex.: um Volume do Unity Catalog)."""
    url = build_url(ano, semestre)
    dest = Path(dest_dir) / f"ca-{ano}-{semestre:02d}.csv"
    dest.parent.mkdir(parents=True, exist_ok=True)

    log.info("Baixando %s", url)
    with requests.get(url, stream=True, timeout=timeout) as resp:
        resp.raise_for_status()
        with open(dest, "wb") as f:
            for chunk in resp.iter_content(chunk_size=1024 * 1024):
                f.write(chunk)
    log.info("Arquivo salvo em %s", dest)
    return dest
