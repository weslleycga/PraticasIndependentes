# Prática 1 - IF / ELIF / ELSE
# Recebe idade e renda e classifica o cliente como Bronze, Prata, Ouro ou Diamante.
#
# Regras usadas (podem ser ajustadas):
#   - Menor de 18 anos: não pode ser cliente
#   - Renda a partir de R$ 10.000 e idade a partir de 25: Diamante
#   - Renda a partir de R$ 5.000: Ouro
#   - Renda a partir de R$ 2.000: Prata
#   - Abaixo disso: Bronze

idade = int(input("Idade: "))
renda = float(input("Renda mensal: R$ "))

if idade < 18:
    print("Cliente precisa ter 18 anos ou mais.")
elif renda >= 10000 and idade >= 25:
    print("Classificação: DIAMANTE")
elif renda >= 5000:
    print("Classificação: OURO")
elif renda >= 2000:
    print("Classificação: PRATA")
else:
    print("Classificação: BRONZE")
