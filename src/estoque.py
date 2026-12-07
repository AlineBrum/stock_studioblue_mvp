def enriquecer_produtos(produtos: list[dict]) -> list[dict]:
    """Aplica as regras de negócio de valor_estoque e status em cada produto."""
    for produto in produtos:
        produto["valor_estoque"] = produto["quantidade_atual"] * produto["custo"]
        if produto["quantidade_atual"] <= produto["quantidade_min"]:
            produto["status"] = "REPOR"
        else:
            produto["status"] = "OK"
    return produtos


def calcular_valor_total(produtos: list[dict]) -> float:
    """Retorna a soma do valor financeiro imobilizado em todo o estoque."""
    return sum(p["valor_estoque"] for p in produtos)


def filtrar_reposicao(produtos: list[dict]) -> list[dict]:
    """Retorna apenas os produtos com status REPOR."""
    return [p for p in produtos if p["status"] == "REPOR"]


def calcular_valor_por_categoria(produtos: list[dict]) -> dict[str, float]:
    """Agrupa e soma o valor imobilizado por categoria."""
    totais: dict[str, float] = {}
    for p in produtos:
        categoria = p["categoria"]
        totais[categoria] = totais.get(categoria, 0.0) + p["valor_estoque"]
    return totais


def obter_top_itens(produtos: list[dict], limite: int = 5) -> list[dict]:
    """Retorna os N produtos de maior valor imobilizado em estoque."""
    ordenados = sorted(produtos, key=lambda p: p["valor_estoque"], reverse=True)
    return ordenados[:limite]


def buscar_por_nome(produtos: list[dict], termo: str) -> list[dict]:
    """Busca produtos cujo nome contenha o termo pesquisado (sem diferenciar maiúsculas)."""
    termo_limpo = termo.strip().lower()
    return [p for p in produtos if termo_limpo in p["nome"].lower()]


def filtrar_por_categoria(produtos: list[dict], categoria: str) -> list[dict]:
    """Filtra produtos pertencentes a uma categoria específica."""
    cat_limpa = categoria.strip().lower()
    return [p for p in produtos if p["categoria"].lower() == cat_limpa]