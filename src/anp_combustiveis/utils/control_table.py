from delta.tables import DeltaTable
from pyspark.sql.types import StructType, StructField, StringType , TimestampType,BooleanType
from pyspark.sql import functions as F
from datetime import datetime, timezone


def insert_discovered_files(spark, table_name, urls, granularity_level):

    urls = list(dict.fromkeys(urls))

    if not urls:
        return

    schema = StructType([
        StructField("file_name", StringType(), False),
        StructField("file_path", StringType(), True),
        StructField("url", StringType(), False),
        StructField("status", StringType(), False),
        StructField("granularity_level", StringType(), False),
        StructField("discovered_at", TimestampType(), True),
        StructField("downloaded_at", TimestampType(), True),
        StructField("error_message", StringType(), True),
        StructField("processed_bronze", BooleanType(), False),
        StructField("processed_bronze_at", TimestampType(), True),
])

    data = [(url.split("/")[-1], None,url, "PENDING", granularity_level, datetime.now(timezone.utc), None, None, False, None) for url in urls]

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


def get_file_urls_by_status(spark, table_name: str, granularity_level: str, status:list):

    return (
        spark.table(table_name)
        .filter(
            (F.col("status").isin(status)) &
            (F.col("granularity_level") == granularity_level)
        )
        .select("url")
    )


def update_download_status(spark, table_name, url, status, destination, error_message=None):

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