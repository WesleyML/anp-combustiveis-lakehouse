# Databricks notebook source
import os
import sys

sys.path.append(os.path.abspath("../src"))

from anp_combustiveis.config.settings import Settings
from anp_combustiveis.gold.build_gold import build_preco_medio

# COMMAND ----------
dbutils.widgets.text("catalog", "anp_dev")
cfg = Settings(catalog=dbutils.widgets.get("catalog"))

# COMMAND ----------
build_preco_medio(spark, cfg.t_silver, cfg.t_gold_preco_medio)
