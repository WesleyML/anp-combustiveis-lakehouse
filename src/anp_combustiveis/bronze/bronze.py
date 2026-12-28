from pyspark.sql import functions as F
import re
from anp_combustiveis.config.settings import Settings
from anp_combustiveis.utils.utils_functions import normalize_name, unzip
settings = Settings(catalog=dbutils.widgets.get("catalog"))



def discovery_arq_zip_anp(spark, table_name):
    return (spark.table(table_name).filter((F.col("file_name").endswith(".zip")))\
                                    .select("file_path"))

def unzip_arq_anp():

    path_tmp = "/tmp/extract"

    arq_zip = discovery_arq_zip_anp(spark,f"{settings.control}.extraction_files")

    for arq in arq_zip.toLocalIterator():
        path_dest = arq.file_path[:-1]
        unzip(arq.file_path,path_tmp,path_dest)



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



def normalize_column_name_df(df):
    for column in df.columns:
        

    #df.write.mode
