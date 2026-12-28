# ANP Combustíveis Lakehouse

Pipeline de dados de preços de combustíveis da ANP no **Databricks**, seguindo a **arquitetura medalhão** (Bronze → Silver → Gold).

## Arquitetura
Ver [docs/arquitetura.md](docs/arquitetura.md).

## Estrutura
- `src/anp_combustiveis/` — lógica por camada (testável)
- `notebooks/` — notebooks finos que orquestram o código
- `resources/jobs/` — workflow do Databricks (Asset Bundle)
- `tests/` — testes unitários
- `docs/` — documentação

## Pré-requisitos no Databricks
Execute uma vez no workspace (ajuste o catálogo):

```sql
CREATE CATALOG IF NOT EXISTS anp_dev;
CREATE SCHEMA IF NOT EXISTS anp_dev.landing;
CREATE SCHEMA IF NOT EXISTS anp_dev.bronze;
CREATE SCHEMA IF NOT EXISTS anp_dev.silver;
CREATE SCHEMA IF NOT EXISTS anp_dev.gold;
CREATE VOLUME IF NOT EXISTS anp_dev.landing.anp_raw;
CREATE SCHEMA IF NOT EXISTS anp_dev.control;
CREATE TABLE IF NOT EXISTS anp_dev.control.extraction_files (
    file_name STRING NOT NULL,
    file_path STRING,
    url STRING NOT NULL,
    status STRING NOT NULL,
    granularity_level STRING NOT NULL,
    discovered_at TIMESTAMP,
    downloaded_at TIMESTAMP,
    error_message STRING,
    processed_bronze BOOLEAN NOT NULL,
    processed_bronze_at TIMESTAMP
)
USING DELTA;
```

## Desenvolvimento local
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pre-commit install
pytest
```

## Deploy
```bash
databricks bundle validate -t dev
databricks bundle deploy -t dev
databricks bundle run pipeline_anp -t dev
```
Antes, edite o `host` em `databricks.yml`. Para CI/CD, configure os secrets `DATABRICKS_HOST` e `DATABRICKS_TOKEN` no GitHub.

## Convenções
- Branches: `main`, `feature/*`
- Commits: Conventional Commits (`feat:`, `fix:`, `docs:`)
- PR com CI verde antes do merge
