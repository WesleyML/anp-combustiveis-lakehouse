# Databricks notebook source
import os
import sys

sys.path.append(os.path.abspath("../src"))

from anp_combustiveis.bronze.ingest_bronze import ingest_bronze
from anp_combustiveis.config.settings import Settings
from anp_combustiveis.extraction.anp_downloader import download_period

# COMMAND ----------
dbutils.widgets.text("catalog", "anp_dev")
dbutils.widgets.text("ano", "2024")
dbutils.widgets.text("semestre", "1")

cfg = Settings(catalog=dbutils.widgets.get("catalog"))
ano = int(dbutils.widgets.get("ano"))
semestre = int(dbutils.widgets.get("semestre"))

# COMMAND ----------
# Pré-requisito: schemas e volume criados (ver README)
arquivo = download_period(ano, semestre, cfg.landing_path)

# COMMAND ----------
ingest_bronze(spark, str(arquivo), cfg.t_bronze, ano, semestre)
