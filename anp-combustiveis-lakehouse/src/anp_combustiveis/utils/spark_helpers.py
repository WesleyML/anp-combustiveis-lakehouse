import re
import unicodedata


def normalize_column_name(name: str) -> str:
    """'Estado - Sigla' -> 'estado_sigla' (sem acentos, snake_case)."""
    nfkd = unicodedata.normalize("NFKD", name)
    ascii_name = "".join(c for c in nfkd if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "_", ascii_name.lower()).strip("_")


def table_exists(spark, full_name: str) -> bool:
    return spark.catalog.tableExists(full_name)
