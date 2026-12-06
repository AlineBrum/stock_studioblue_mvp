import csv
import sys

# Garante que os acentos apareçam corretamente no terminal do Windows
sys.stdout.reconfigure(encoding="utf-8")

caminho_arquivo = "data/produtos.csv"
produtos = []

# 1. Lê o arquivo e converte textos em números
with open(caminho_arquivo, mode="r", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        linha["id"] = int(linha["id"])
        linha["custo"] = float(linha["custo"].replace(",", "."))
        linha["quantidade_min"] = float(linha["quantidade_min"].replace(",", "."))
        linha["quantidade_atual"] = float(linha["quantidade_atual"].replace(",", "."))
        
        # Regras de negócio da v0.1.0
        linha["valor_estoque"] = linha["quantidade_atual"] * linha["custo"]
        if linha["quantidade_atual"] <= linha["quantidade_min"]:
            linha["status"] = "REPOR"
        else:
            linha["status"] = "OK"
            
        produtos.append(linha)

# 2. Indicadores gerais
valor_total_estoque = sum(p["valor_estoque"] for p in produtos)
produtos_repor = [p for p in produtos if p["status"] == "REPOR"]

# 3. Valor imobilizado por categoria
valor_por_categoria = {}
for p in produtos:
    cat = p["categoria"]
    valor_por_categoria[cat] = valor_por_categoria.get(cat, 0.0) + p["valor_estoque"]

# 4. Top 5 itens de maior valor imobilizado
top_5_itens = sorted(produtos, key=lambda p: p["valor_estoque"], reverse=True)[:5]

print("=== RESUMO DO ESTOQUE - STUDIO BLUE (v0.1.0) ===")
print(f"Total de produtos cadastrados: {len(produtos)}")
print(f"Valor total imobilizado em estoque: R$ {valor_total_estoque:.2f}")
print(f"Produtos precisando de reposição: {len(produtos_repor)}")

print("\n--- VALOR POR CATEGORIA ---")
for cat, valor in sorted(valor_por_categoria.items(), key=lambda x: x[1], reverse=True):
    print(f"- {cat}: R$ {valor:.2f}")

print("\n--- TOP 5 ITENS DE MAIOR VALOR EM ESTOQUE ---")
for p in top_5_itens:
    print(f"- {p['nome']} ({p['categoria']}): R$ {p['valor_estoque']:.2f}")

print("\n--- LISTA PARA REPOSIÇÃO ---")
for p in produtos_repor:
    print(f"- {p['nome']} (Atual: {p['quantidade_atual']} | Mínimo: {p['quantidade_min']})")