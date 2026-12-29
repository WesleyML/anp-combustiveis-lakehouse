from pypdl import Pypdl
from pathlib import Path
from anp_combustiveis.utils.logger import get_logger
from delta.tables import DeltaTable
from pyspark.sql import functions as F, DataFrame
from anp_combustiveis.config.settings import Settings

logger = get_logger(__name__)
settings = Settings(catalog=dbutils.widgets.get("catalog"))


def download_file(url: str, destination: str, max_retries: int = 5, segments: int = 5) -> list[str]:
    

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

        logger.info(f"Download concluído: {destination}")
        return "SUCCESS", None

    except Exception:
        logger.warning(f"Erro no download. URL: {url}")
        return "ERROR", Exception 

def get_file_urls_by_status(spark, granularity_level: str, status:list[str]) -> DataFrame:

    try:
        
        logger.info(f"Iniciando recuperação URLs de arquivos {granularity_level} para download ")
        table_name = settings.control_files

        urls = (spark.table(table_name)
                     .filter(
                         (F.col("status").isin(status)) &
                         (F.col("granularity_level") == granularity_level)
                    )
                     .select("url")
                )
        
        logger.info(f"Iniciando recuperação das URLs para download dos arquivos. Granularidade: {granularity_level}")

        return urls

    except Exception:
        logger.exception(f"Erro na recuperação das URLs para download dos arquivos. Granularidade: {granularity_level}")
        raise

def update_download_status(spark, url: str, status: str, destination: str, error_message: str=None) -> None:

    try:
        logger.info(f"Iniciando update de status na tabela control_files. URL:{url}")

        table_name = settings.control_files

        delta_table = DeltaTable.forName(spark, table_name)

        updates = {
            "status": F.lit(status)
        }

        if status == "SUCCESS":
            updates["downloaded_at"] = F.current_timestamp()
            updates["error_message"] = F.lit(None).cast("string")
            updates["file_path"]     = F.lit(destination)   

        elif status == "ERROR":
            updates["error_message"] = F.lit(error_message)

        delta_table.update(
            condition=F.col("url") == F.lit(url),
            set=updates
        )

        logger.info(f"Update realizado com sucesso em control_files. URL:{url}")

    except Exception:
        logger.exception(f"Erro no update do status na control_files. URL:{url}")
        raise