// Prática 1 - SE / SENAO SE / SENAO (versão Portugol)
// Recebe idade e renda e classifica o cliente como Bronze, Prata, Ouro ou Diamante.
programa
{
	funcao inicio()
	{
		inteiro idade
		real renda

		escreva("Idade: ")
		leia(idade)
		escreva("Renda mensal: R$ ")
		leia(renda)

		se (idade < 18)
		{
			escreva("Cliente precisa ter 18 anos ou mais.\n")
		}
		senao se (renda >= 10000 e idade >= 25)
		{
			escreva("Classificação: DIAMANTE\n")
		}
		senao se (renda >= 5000)
		{
			escreva("Classificação: OURO\n")
		}
		senao se (renda >= 2000)
		{
			escreva("Classificação: PRATA\n")
		}
		senao
		{
			escreva("Classificação: BRONZE\n")
		}
	}
}
