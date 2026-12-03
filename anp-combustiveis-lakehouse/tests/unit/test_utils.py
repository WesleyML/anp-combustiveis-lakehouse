from anp_combustiveis.utils.spark_helpers import normalize_column_name


def test_normalize_column_name():
    assert normalize_column_name("Estado - Sigla") == "estado_sigla"
    assert normalize_column_name("Município") == "municipio"
    assert normalize_column_name("Valor de Venda") == "valor_de_venda"
