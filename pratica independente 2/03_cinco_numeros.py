# Prática 3 - FOR
# Lê 5 números e calcula: soma, média, maior e menor.

soma = 0
maior = None
menor = None

for i in range(1, 6):   # repete 5 vezes (i vai de 1 a 5)
    numero = float(input(f"Digite o {i}º número: "))
    soma = soma + numero

    if maior is None or numero > maior:
        maior = numero
    if menor is None or numero < menor:
        menor = numero

media = soma / 5

print(f"Soma: {soma}")
print(f"Média: {media:.2f}")
print(f"Maior: {maior}")
print(f"Menor: {menor}")
