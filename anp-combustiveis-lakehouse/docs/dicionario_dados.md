# Dicionário de dados

## Silver — `precos_combustiveis`
| Coluna | Tipo | Descrição |
|--------|------|-----------|
| regiao | string | Sigla da região |
| uf | string | Sigla do estado |
| municipio | string | Município (maiúsculo) |
| revenda | string | Nome da revenda |
| cnpj_da_revenda | string | CNPJ apenas números |
| produto | string | Combustível |
| data_da_coleta | date | Data da coleta |
| valor_venda | decimal(10,3) | Preço de venda |
| valor_compra | decimal(10,3) | Preço de compra |
| unidade_medida | string | Unidade (R$/litro etc.) |
| bandeira | string | Bandeira do posto |
| ano_mes | string | `yyyy-MM` |

## Gold — `preco_medio_uf_produto_mes`
uf, produto, ano_mes, preco_medio, preco_minimo, preco_maximo, qtd_revendas
