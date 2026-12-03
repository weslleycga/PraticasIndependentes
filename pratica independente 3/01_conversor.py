# Prática 1 - Conversor
# Função celsius_para_fahrenheit(c) que devolve o valor com return.


def celsius_para_fahrenheit(c):
    return c * 9 / 5 + 32


celsius = float(input("Temperatura em Celsius: "))
fahrenheit = celsius_para_fahrenheit(celsius)   # guarda o valor que a função devolveu
print(f"{celsius}°C = {fahrenheit:.1f}°F")
