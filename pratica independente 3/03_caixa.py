# Prática 3 - Caixa
# Função com *precos que retorna total, item mais caro e média.


def caixa(*precos):
    # *precos junta todos os valores passados em uma tupla
    if len(precos) == 0:
        return 0, 0, 0
    total = sum(precos)
    mais_caro = max(precos)
    media = total / len(precos)
    return total, mais_caro, media   # retorna três valores de uma vez


total, mais_caro, media = caixa(12.50, 8.90, 35.00, 4.75)

print(f"Total: R$ {total:.2f}")
print(f"Item mais caro: R$ {mais_caro:.2f}")
print(f"Média: R$ {media:.2f}")
