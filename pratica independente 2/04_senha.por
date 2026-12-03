// Prática 4 - ENQUANTO (versão Portugol)
// Pede a senha até o usuário acertar, conta as tentativas
// e bloqueia depois de 3 erros.
programa
{
	funcao inicio()
	{
		const cadeia SENHA_CORRETA = "1234"
		const inteiro MAX_TENTATIVAS = 3

		cadeia senha
		inteiro tentativas = 0
		logico acertou = falso

		enquanto (tentativas < MAX_TENTATIVAS e nao acertou)
		{
			escreva("Digite a senha: ")
			leia(senha)
			tentativas = tentativas + 1

			se (senha == SENHA_CORRETA)
			{
				acertou = verdadeiro
			}
			senao
			{
				escreva("Senha incorreta! Tentativas restantes: ", MAX_TENTATIVAS - tentativas, "\n")
			}
		}

		se (acertou)
		{
			escreva("Acesso liberado! Você acertou em ", tentativas, " tentativa(s).\n")
		}
		senao
		{
			escreva("Acesso BLOQUEADO após 3 tentativas erradas.\n")
		}
	}
}
