from pyspark.sql import SparkSession
from pyspark.sql import functions as F

from anp_combustiveis.utils.logger import get_logger

log = get_logger(__name__)


def build_preco_medio(spark: SparkSession, silver_table: str, gold_table: str) -> None:
    gold = (
        spark.table(silver_table)
        .groupBy("uf", "produto", "ano_mes")
        .agg(
            F.round(F.avg("valor_venda"), 3).alias("preco_medio"),
            F.min("valor_venda").alias("preco_minimo"),
            F.max("valor_venda").alias("preco_maximo"),
            F.countDistinct("cnpj_da_revenda").alias("qtd_revendas"),
        )
    )
    gold.write.format("delta").mode("overwrite").option("overwriteSchema", True).saveAsTable(
        gold_table
    )
    log.info("Gold atualizada: %s", gold_table)
