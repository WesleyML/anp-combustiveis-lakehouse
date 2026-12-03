# Databricks notebook source
import os
import sys

sys.path.append(os.path.abspath("../src"))

from anp_combustiveis.config.settings import Settings
from anp_combustiveis.silver.transform_silver import build_silver

# COMMAND ----------
dbutils.widgets.text("catalog", "anp_dev")
cfg = Settings(catalog=dbutils.widgets.get("catalog"))

# COMMAND ----------
build_silver(spark, cfg.t_bronze, cfg.t_silver)
