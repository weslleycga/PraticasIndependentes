# Prática 4 - Ficha do aluno
# Função com **dados que imprime uma informação por linha.


def ficha_aluno(**dados):
    # **dados junta os argumentos nomeados em um dicionário
    print("=== FICHA DO ALUNO ===")
    for chave, valor in dados.items():
        print(f"{chave}: {valor}")


ficha_aluno(nome="Weslley", curso="Análise e Desenvolvimento de Sistemas", periodo=3, turno="Noite")
