import sys
import unittest
from pathlib import Path

# Adiciona a pasta src ao caminho de busca do Python para importar estoque.py
CAMINHO_SRC = Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(CAMINHO_SRC))

from estoque import (
    buscar_por_nome,
    calcular_valor_por_categoria,
    calcular_valor_total,
    enriquecer_produtos,
    filtrar_reposicao,
)


class TestEstoque(unittest.TestCase):
    def setUp(self):
        """Prepara uma lista pequena e controlada de produtos antes de cada teste."""
        self.amostra = [
            {
                "id": 1,
                "nome": "acetona",
                "categoria": "quimico",
                "custo": 10.0,
                "unidade": "unidade",
                "quantidade_min": 2.0,
                "quantidade_atual": 5.0,
            },
            {
                "id": 2,
                "nome": "mascaras",
                "categoria": "descartavel",
                "custo": 15.0,
                "unidade": "pacote",
                "quantidade_min": 2.0,
                "quantidade_atual": 2.0,
            },
            {
                "id": 3,
                "nome": "pincel_po",
                "categoria": "equipamento",
                "custo": 20.0,
                "unidade": "unidade",
                "quantidade_min": 1.0,
                "quantidade_atual": 0.0,
            },
        ]

    def test_enriquecer_produtos_calcula_valor_e_status(self):
        resultado = enriquecer_produtos(self.amostra)
        # Item 1: 5 * 10 = 50.0 | 5 > 2 -> OK
        self.assertEqual(resultado[0]["valor_estoque"], 50.0)
        self.assertEqual(resultado[0]["status"], "OK")
        # Item 2: 2 * 15 = 30.0 | 2 <= 2 -> REPOR
        self.assertEqual(resultado[1]["valor_estoque"], 30.0)
        self.assertEqual(resultado[1]["status"], "REPOR")

    def test_calcular_valor_total(self):
        produtos = enriquecer_produtos(self.amostra)
        self.assertEqual(calcular_valor_total(produtos), 80.0)

    def test_filtrar_reposicao(self):
        produtos = enriquecer_produtos(self.amostra)
        repor = filtrar_reposicao(produtos)
        self.assertEqual(len(repor), 2)
        self.assertEqual(repor[0]["nome"], "mascaras")
        self.assertEqual(repor[1]["nome"], "pincel_po")

    def test_buscar_por_nome_ignora_maiusculas_e_espacos(self):
        encontrados = buscar_por_nome(self.amostra, "  ACET ")
        self.assertEqual(len(encontrados), 1)
        self.assertEqual(encontrados[0]["nome"], "acetona")


if __name__ == "__main__":
    unittest.main()