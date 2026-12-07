import csv


def _converter_decimal(valor: str) -> float:
    """Converte texto numérico com vírgula ou ponto para float."""
    return float(valor.replace(",", "."))


def carregar_produtos(caminho_arquivo: str) -> list[dict]:
    """Lê o arquivo CSV de produtos e converte os tipos numéricos."""
    produtos = []

    with open(caminho_arquivo, mode="r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            produto = {
                "id": int(linha["id"]),
                "nome": linha["nome"],
                "categoria": linha["categoria"],
                "custo": _converter_decimal(linha["custo"]),
                "unidade": linha["unidade"],
                "quantidade_min": _converter_decimal(linha["quantidade_min"]),
                "quantidade_atual": _converter_decimal(linha["quantidade_atual"]),
            }
            produtos.append(produto)

    return produtos


def exportar_lista_compras(caminho_saida: str, produtos_repor: list[dict]) -> None:
    """Grava os produtos que precisam de reposição em um arquivo CSV."""
    colunas = [
        "id",
        "nome",
        "categoria",
        "unidade",
        "quantidade_atual",
        "quantidade_min",
        "custo",
    ]

    with open(caminho_saida, mode="w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(
            arquivo, fieldnames=colunas, extrasaction="ignore"
        )
        escritor.writeheader()
        escritor.writerows(produtos_repor)