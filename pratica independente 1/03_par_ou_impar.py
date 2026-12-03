# Prática 3 - Par ou ímpar
# Recebe um número inteiro e informa se é par ou ímpar usando o operador %.

numero = int(input("Digite um número inteiro: "))

if numero % 2 == 0:   # resto da divisão por 2 igual a 0 -> par
    print(f"{numero} é PAR")
else:
    print(f"{numero} é ÍMPAR")
