from pyspark.sql import functions as F
import re
from anp_combustiveis.config.settings import Settings
settings = Settings(catalog=dbutils.widgets.get("catalog"))



def discovery_arq_zip_anp(spark, table_name):
    return (spark.table(table_name).filter((F.col("file_name").endswith(".zip")))\
                                    .select("file_path"))

def unzip_arq_anp():

    return



def read_csv(spark, path: str):

    return (spark.read\
              .format("csv")\
              .option("sep",";")\
              .option("Header","true")\
              .option("inferSchema","true")\
              .option("rescuedDataColumn", "_rescued_data")\
              .load(path)\
              .select("_metadata.file_path","_metadata.file_modification_time")
        )



def normalize_column_name(name: str) -> str:
    return '_'.join(re.sub(r'[^a-zA-Z0-9]',' ',name.lower()).split())

