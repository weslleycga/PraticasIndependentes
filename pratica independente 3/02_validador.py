# Prática 2 - Validador
# Função que retorna True se a senha tiver 8 ou mais caracteres.


def senha_valida(senha):
    return len(senha) >= 8   # a comparação já resulta em True ou False


senha = input("Digite uma senha: ")

if senha_valida(senha):
    print("Senha válida!")
else:
    print("Senha inválida: precisa ter pelo menos 8 caracteres.")
