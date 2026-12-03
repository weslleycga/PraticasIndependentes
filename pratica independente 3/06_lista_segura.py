# Prática 6 - Lista segura
# Adiciona um item sem alterar a lista original (usando cópia).


def adicionar_item(lista, item):
    nova_lista = lista.copy()   # cria uma cópia; a original não é tocada
    nova_lista.append(item)
    return nova_lista


frutas = ["maçã", "banana", "uva"]
frutas_novas = adicionar_item(frutas, "manga")

print(f"Lista original: {frutas}")
print(f"Lista nova:     {frutas_novas}")
