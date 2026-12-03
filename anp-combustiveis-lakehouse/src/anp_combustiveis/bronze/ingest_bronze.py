from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F

from anp_combustiveis.utils.logger import get_logger
from anp_combustiveis.utils.spark_helpers import normalize_column_name, table_exists

log = get_logger(__name__)


def read_raw_csv(spark: SparkSession, path: str) -> DataFrame:
    """Lê o CSV da ANP sem inferir tipos (tudo string = dado cru)."""
    df = (
        spark.read.option("header", True)
        .option("sep", ";")
        .option("encoding", "UTF-8")  # se vier com caracteres quebrados, teste ISO-8859-1
        .csv(path)
    )
    # Delta não aceita espaços/hífens em nomes: só renomeia, não altera valores.
    for c in df.columns:
        df = df.withColumnRenamed(c, normalize_column_name(c))
    return df


def ingest_bronze(spark: SparkSession, path: str, table: str, ano: int, semestre: int) -> None:
    df = (
        read_raw_csv(spark, path)
        .withColumn("_ano_arquivo", F.lit(ano))
        .withColumn("_semestre_arquivo", F.lit(semestre))
        .withColumn("_source_file", F.col("_metadata.file_path"))
        .withColumn("_ingestion_ts", F.current_timestamp())
    )

    writer = df.write.format("delta")
    if table_exists(spark, table):
        # idempotente: reprocessar o mesmo semestre substitui só ele
        writer = writer.mode("overwrite").option(
            "replaceWhere", f"_ano_arquivo = {ano} AND _semestre_arquivo = {semestre}"
        )
    else:
        writer = writer.mode("overwrite").partitionBy("_ano_arquivo", "_semestre_arquivo")
    writer.saveAsTable(table)
    log.info("Bronze atualizada: %s (%s/%s)", table, ano, semestre)
