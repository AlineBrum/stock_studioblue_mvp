import sys

from dados import carregar_produtos, exportar_lista_compras
from estoque import (
    buscar_por_nome,
    calcular_valor_por_categoria,
    calcular_valor_total,
    enriquecer_produtos,
    filtrar_por_categoria,
    filtrar_reposicao,
    obter_top_itens,
)

sys.stdout.reconfigure(encoding="utf-8")

CAMINHO_PRODUTOS = "data/produtos.csv"
CAMINHO_COMPRAS = "data/lista_compras.csv"


def exibir_resumo_geral(produtos: list[dict]) -> None:
    """Exibe indicadores financeiros, categorias e top 5 itens no terminal."""
    valor_total = calcular_valor_total(produtos)
    repor = filtrar_reposicao(produtos)
    por_categoria = calcular_valor_por_categoria(produtos)
    top_5 = obter_top_itens(produtos, limite=5)

    print("\n=== RESUMO DO ESTOQUE - STUDIO BLUE (v0.2.0) ===")
    print(f"Total de produtos cadastrados: {len(produtos)}")
    print(f"Valor total imobilizado: R$ {valor_total:.2f}")
    print(f"Produtos precisando de reposição: {len(repor)}")

    print("\n--- VALOR POR CATEGORIA ---")
    for cat, valor in sorted(por_categoria.items(), key=lambda x: x[1], reverse=True):
        print(f"- {cat}: R$ {valor:.2f}")

    print("\n--- TOP 5 ITENS DE MAIOR VALOR ---")
    for p in top_5:
        print(f"- {p['nome']} ({p['categoria']}): R$ {p['valor_estoque']:.2f}")


def exibir_lista_compras(produtos: list[dict]) -> None:
    """Exibe os itens com status REPOR e atualiza o CSV de compras."""
    repor = filtrar_reposicao(produtos)
    exportar_lista_compras(CAMINHO_COMPRAS, repor)

    print(f"\n--- LISTA PARA REPOSIÇÃO ({len(repor)} itens) ---")
    for p in repor:
        print(
            f"- {p['nome']} | Atual: {p['quantidade_atual']} | "
            f"Mínimo: {p['quantidade_min']} | Custo unit.: R$ {p['custo']:.2f}"
        )
    print(f"\nArquivo atualizado com sucesso em: {CAMINHO_COMPRAS}")


def executar_busca_nome(produtos: list[dict]) -> None:
    """Solicita um termo ao usuário e lista os produtos encontrados."""
    termo = input("\nDigite o nome (ou parte do nome) do produto: ")
    encontrados = buscar_por_nome(produtos, termo)

    if not encontrados:
        print(f"Nenhum produto encontrado com '{termo}'.")
        return

    print(f"\n--- RESULTADOS PARA '{termo}' ({len(encontrados)}) ---")
    for p in encontrados:
        print(
            f"- [{p['status']}] {p['nome']} ({p['categoria']}) | "
            f"Qtd: {p['quantidade_atual']} (Mín: {p['quantidade_min']}) | "
            f"Valor em estoque: R$ {p['valor_estoque']:.2f}"
        )


def executar_filtro_categoria(produtos: list[dict]) -> None:
    """Solicita uma categoria e exibe todos os itens pertencentes a ela."""
    print("\nCategorias disponíveis: quimico, descartavel, acessorio, equipamento")
    categoria = input("Digite a categoria desejada: ")
    filtrados = filtrar_por_categoria(produtos, categoria)

    if not filtrados:
        print(f"Nenhum produto encontrado na categoria '{categoria}'.")
        return

    print(f"\n--- CATEGORIA: {categoria.upper()} ({len(filtrados)} itens) ---")
    for p in filtrados:
        print(
            f"- [{p['status']}] {p['nome']} | "
            f"Qtd: {p['quantidade_atual']} | Custo: R$ {p['custo']:.2f}"
        )


def iniciar_menu() -> None:
    """Carrega os dados e inicia o loop interativo no terminal."""
    try:
        produtos_brutos = carregar_produtos(CAMINHO_PRODUTOS)
    except FileNotFoundError:
        print(f"Erro: Arquivo '{CAMINHO_PRODUTOS}' não encontrado.")
        return

    produtos = enriquecer_produtos(produtos_brutos)

    while True:
        print("\n==========================================")
        print("   STOCK STUDIO BLUE - MENU PRINCIPAL")
        print("==========================================")
        print("1 - Ver resumo geral e valor por categoria")
        print("2 - Buscar produto por nome")
        print("3 - Filtrar produtos por categoria")
        print("4 - Ver e exportar lista de compras (REPOR)")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            exibir_resumo_geral(produtos)
        elif opcao == "2":
            executar_busca_nome(produtos)
        elif opcao == "3":
            executar_filtro_categoria(produtos)
        elif opcao == "4":
            exibir_lista_compras(produtos)
        elif opcao == "0":
            print("Encerrando o sistema. Até logo!")
            break
        else:
            print("Opção inválida. Digite 1, 2, 3, 4 ou 0.")


if __name__ == "__main__":
    iniciar_menu()