# Prática 5 - Calculadora de desconto
# Recebe o preço e o percentual de desconto, e imprime o preço final.

preco = float(input("Preço do produto: R$ "))
percentual = float(input("Desconto (%): "))

desconto = preco * percentual / 100
preco_final = preco - desconto

print(f"Desconto: R$ {desconto:.2f}")
print(f"Preço final: R$ {preco_final:.2f}")
