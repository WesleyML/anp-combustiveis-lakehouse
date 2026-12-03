import pytest

from anp_combustiveis.extraction.anp_downloader import build_url


def test_build_url():
    assert build_url(2024, 1).endswith("ca-2024-01.csv")


def test_build_url_semestre_invalido():
    with pytest.raises(ValueError):
        build_url(2024, 3)
