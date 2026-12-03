# Prática 6 - Inversor de nome
# Recebe um nome e imprime invertido usando slicing [::-1].

nome = input("Digite um nome: ")

nome_invertido = nome[::-1]   # começa do fim e anda de trás pra frente

print(f"Nome invertido: {nome_invertido}")
