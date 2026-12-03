# Fontes de dados — ANP

- **Dataset:** Série histórica de preços de combustíveis (Levantamento de Preços de Combustíveis)
- **Portal:** https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos
- **Formato:** CSV, separador `;`, decimal `,`, datas `dd/MM/yyyy`
- **Periodicidade:** arquivos semestrais (`ca-AAAA-SS.csv`)
- **URL (padrão usado no código):** definida em `src/anp_combustiveis/config/settings.py`

> Valide a URL e o encoding no portal antes da primeira carga; a ANP pode alterar o endereço.
