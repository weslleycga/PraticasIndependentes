# Prática 2 - CASE (match-case)
# Menu com 4 operações matemáticas; executa a escolhida.
# Obs.: match-case precisa do Python 3.10 ou mais novo.

print("=== MENU ===")
print("1 - Somar")
print("2 - Subtrair")
print("3 - Multiplicar")
print("4 - Dividir")
opcao = input("Escolha uma opção: ")

a = float(input("Primeiro número: "))
b = float(input("Segundo número: "))

match opcao:
    case "1":
        print(f"Resultado: {a + b}")
    case "2":
        print(f"Resultado: {a - b}")
    case "3":
        print(f"Resultado: {a * b}")
    case "4":
        if b == 0:
            print("Não é possível dividir por zero.")
        else:
            print(f"Resultado: {a / b:.2f}")
    case _:   # qualquer outro valor
        print("Opção inválida.")
