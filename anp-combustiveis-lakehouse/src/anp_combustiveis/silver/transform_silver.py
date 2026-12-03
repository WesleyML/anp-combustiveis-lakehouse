from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F

from anp_combustiveis.utils.data_quality import assert_no_nulls, assert_not_empty
from anp_combustiveis.utils.logger import get_logger

log = get_logger(__name__)

CHAVE_NEGOCIO = ["cnpj_da_revenda", "produto", "data_da_coleta"]


def _to_decimal(col: str):
    return F.regexp_replace(F.trim(F.col(col)), ",", ".").cast("decimal(10,3)")


def transform(df: DataFrame) -> DataFrame:
    return (
        df.select(
            F.col("regiao_sigla").alias("regiao"),
            F.col("estado_sigla").alias("uf"),
            F.upper(F.trim("municipio")).alias("municipio"),
            F.trim("revenda").alias("revenda"),
            F.regexp_replace("cnpj_da_revenda", r"\D", "").alias("cnpj_da_revenda"),
            F.upper(F.trim("produto")).alias("produto"),
            F.to_date("data_da_coleta", "dd/MM/yyyy").alias("data_da_coleta"),
            _to_decimal("valor_de_venda").alias("valor_venda"),
            _to_decimal("valor_de_compra").alias("valor_compra"),
            F.trim("unidade_de_medida").alias("unidade_medida"),
            F.upper(F.trim("bandeira")).alias("bandeira"),
            "_source_file",
            "_ingestion_ts",
        )
        .filter(F.col("valor_venda").isNotNull())
        .dropDuplicates(CHAVE_NEGOCIO)
        .withColumn("ano_mes", F.date_format("data_da_coleta", "yyyy-MM"))
    )


def build_silver(spark: SparkSession, bronze_table: str, silver_table: str) -> None:
    silver = transform(spark.table(bronze_table))
    assert_not_empty(silver, silver_table)
    assert_no_nulls(silver, ["uf", "produto", "data_da_coleta", "valor_venda"], silver_table)

    silver.write.format("delta").mode("overwrite").option("overwriteSchema", True).saveAsTable(
        silver_table
    )
    log.info("Silver atualizada: %s", silver_table)
