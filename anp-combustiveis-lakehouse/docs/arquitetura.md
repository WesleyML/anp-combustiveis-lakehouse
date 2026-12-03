# Arquitetura Medalhão

```
ANP (CSV) -> Volume (landing) -> Bronze -> Silver -> Gold
```

| Camada | Tabela | Descrição |
|--------|--------|-----------|
| Landing | Volume `anp_raw` | Arquivo original baixado |
| Bronze | `bronze.precos_combustiveis` | Dado cru (strings) + metadados de ingestão |
| Silver | `silver.precos_combustiveis` | Tipado, padronizado, deduplicado, validado |
| Gold | `gold.preco_medio_uf_produto_mes` | Preço médio/mín/máx por UF, produto e mês |
