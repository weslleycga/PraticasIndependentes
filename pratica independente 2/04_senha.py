# Prática 4 - WHILE
# Pede a senha até o usuário acertar, conta as tentativas
# e bloqueia depois de 3 erros.

SENHA_CORRETA = "1234"
MAX_TENTATIVAS = 3

tentativas = 0
acertou = False

while tentativas < MAX_TENTATIVAS and not acertou:
    senha = input("Digite a senha: ")
    tentativas = tentativas + 1

    if senha == SENHA_CORRETA:
        acertou = True
    else:
        restantes = MAX_TENTATIVAS - tentativas
        print(f"Senha incorreta! Tentativas restantes: {restantes}")

if acertou:
    print(f"Acesso liberado! Você acertou em {tentativas} tentativa(s).")
else:
    print("Acesso BLOQUEADO após 3 tentativas erradas.")
