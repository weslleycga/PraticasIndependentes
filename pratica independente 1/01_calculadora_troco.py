# Prática 1 - Calculadora de troco
# Recebe o valor da compra e o valor pago, e calcula o troco.

valor_compra = float(input("Valor da compra: R$ "))
valor_pago = float(input("Valor pago: R$ "))

troco = valor_pago - valor_compra

if troco < 0:
    print(f"Valor insuficiente. Faltam R$ {-troco:.2f}")
else:
    print(f"Troco: R$ {troco:.2f}")
