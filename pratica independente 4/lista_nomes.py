# Prática Independente 4 - Lista de nomes (versão Python)
# Etapas 1 a 5 do enunciado, uma depois da outra.

# 1. Criar lista de nomes com input() e append()
nomes = []
print("Digite os nomes (digite 'fim' para terminar):")
while True:
    nome = input("Nome: ").strip()
    if nome.lower() == "fim":
        break
    if nome != "":
        nomes.append(nome.title())   # .title() padroniza: "ana" e "ANA" viram "Ana"

if len(nomes) == 0:
    print("Nenhum nome foi digitado.")
else:
    # 2. Remover duplicatas convertendo a lista em conjunto com set()
    nomes_unicos = set(nomes)

    # 3. Voltar para lista e ordenar de A a Z com sorted()
    nomes_ordenados = sorted(nomes_unicos)

    # 4. Criar tupla (primeiro_nome, ultimo_nome) com os índices [0] e [-1]
    extremos = (nomes_ordenados[0], nomes_ordenados[-1])

    # 5. Relatório final
    print("\n=== RELATÓRIO FINAL ===")
    print(f"Nomes digitados: {len(nomes)}")
    print(f"Nomes únicos:    {len(nomes_ordenados)}")
    print(f"Lista ordenada:  {nomes_ordenados}")
    print(f"Tupla (primeiro, último): {extremos}")
