from delta.tables import DeltaTable
from pyspark.sql.types import StructType, StructField, StringType , TimestampType
from pyspark.sql import functions as F
from datetime import datetime, timezone


def insert_discovered_files(spark, table_name, urls, granularity_level):

    urls = list(dict.fromkeys(urls))

    if not urls:
        return

    schema = StructType([
        StructField("file_name", StringType(), False),
        StructField("url", StringType(), False),
        StructField("status", StringType(), False),
        StructField("granularity_level", StringType(), False),
        StructField("discovered_at", TimestampType(), True),
        StructField("downloaded_at", TimestampType(), True),
        StructField("error_message", StringType(), True)
])

    data = [("".join(url.split("/")[-2:]), url, "PENDING", granularity_level, datetime.now(timezone.utc), None, None) for url in urls]

    df = spark.createDataFrame(data, schema)

    delta_table = DeltaTable.forName(spark, table_name)

    (
        delta_table.alias("target")
        .merge(
            df.alias("source"),
            "target.url = source.url"
        )
        .whenNotMatchedInsertAll()
        .execute()
    )


def get_pending_files(spark, table_name, granularity_level):

    return (
        spark.table(table_name)
        .filter(
            (F.col("status") == "PENDING") &
            (F.col("status") == "ERROR") &
            (F.col("granularity_level") == granularity_level)
        )
        .select("url")
    )


def update_download_status(spark, table_name, url, status, error_message=None):

    delta_table = DeltaTable.forName(spark, table_name)

    updates = {
        "status": F.lit(status)
    }

    if status == "SUCCESS":
        updates["downloaded_at"] = F.current_timestamp()
        updates["error_message"] = F.lit(None).cast("string")

    elif status == "ERROR":
        updates["error_message"] = F.lit(error_message)

    delta_table.update(
        condition=F.col("url") == F.lit(url),
        set=updates
    )