estoque_atual = {
    "caneta": 200,
    "lápis": 350,
    "caderno": 150,
    "borracha": 100,
    "apontador": 200,
    "mochila": 100,
    "estojo": 125,
    "garrafa": 99,
}

movimentacoes_dia = [
    ("caneta", 160, "saida"),  
    ("lápis", 5, "saida"),
    ("caderno", 5, "saida"),
    ("borracha", 12, "saida"),
    ("apontador", 8, "saida"),
    ("mochila", 4, "saida"),
    ("estojo", 7, "saida"),
    ("garrafa", 10, "saida"),
    ("caneta", 5, "entrada"),
    ("lápis", 30, "entrada"),
    ("caderno", 20, "entrada"),
    ("borracha", 15, "entrada"),
    ("apontador", 10, "entrada"),
    ("mochila", 5, "entrada"),
    ("estojo", 8, "entrada"),
    ("marca-texto", 60, "entrada"),  
    ("marca-texto", 10, "saida"),
]

produtos_atualizados = []
for produto, quantidade, tipo in movimentacoes_dia:
    if produto not in estoque_atual:
        estoque_atual[produto] = 0
        produtos_atualizados.append(produto)
    if tipo == "entrada":
        estoque_atual[produto] = estoque_atual[produto] + quantidade
    else:
        estoque_atual[produto] = max(0, estoque_atual[produto] - quantidade)

produtos_falta = []
for produto, quantidade in estoque_atual.items():
    if quantidade < 50 and produto in [
        "caneta", "lápis", "caderno", "borracha", "apontador", "mochila", "estojo", "garrafa"
    ]:
        produtos_falta.append(produto)

print("\nMovimentações do dia:")
for produto, quantidade, tipo in movimentacoes_dia:
    if tipo == "entrada":
        print(f"Entrada: {quantidade} unidades de {produto} adicionadas ao estoque.")
    else:
        print(f"Saída: {quantidade} unidades de {produto} retiradas do estoque.")

print("Status do estoque:")
for produto, quantidade in estoque_atual.items():
    print(f"{produto}: {quantidade}")

print("Produtos com menos de 50 unidades:", produtos_falta)
print("Produtos novos adicionados:", produtos_atualizados)