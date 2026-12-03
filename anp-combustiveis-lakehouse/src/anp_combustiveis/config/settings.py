from dataclasses import dataclass

# Padrão de URL da série histórica semestral de preços (dados abertos da ANP).
# Confirme/ajuste em docs/fontes_anp.md caso a ANP altere o endereço.
ANP_URL_TEMPLATE = (
    "https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/"
    "shpc/dsas/ca/ca-{ano}-{semestre:02d}.csv"
)


@dataclass(frozen=True)
class Settings:
    catalog: str = "anp_dev"
    schema_landing: str = "landing"
    schema_bronze: str = "bronze"
    schema_silver: str = "silver"
    schema_gold: str = "gold"
    volume: str = "anp_raw"

    @property
    def landing_path(self) -> str:
        return f"/Volumes/{self.catalog}/{self.schema_landing}/{self.volume}"

    @property
    def t_bronze(self) -> str:
        return f"{self.catalog}.{self.schema_bronze}.precos_combustiveis"

    @property
    def t_silver(self) -> str:
        return f"{self.catalog}.{self.schema_silver}.precos_combustiveis"

    @property
    def t_gold_preco_medio(self) -> str:
        return f"{self.catalog}.{self.schema_gold}.preco_medio_uf_produto_mes"
