from pyspark.sql import DataFrame
from pyspark.sql import functions as F


def assert_not_empty(df: DataFrame, name: str) -> None:
    if df.limit(1).count() == 0:
        raise ValueError(f"[DQ] DataFrame '{name}' está vazio.")


def assert_no_nulls(df: DataFrame, columns: list[str], name: str) -> None:
    for c in columns:
        n = df.filter(F.col(c).isNull()).count()
        if n:
            raise ValueError(f"[DQ] '{name}': coluna '{c}' tem {n} nulos.")
