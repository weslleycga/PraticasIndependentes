// Prática 3 - PARA (versão Portugol)
// Lê 5 números e calcula: soma, média, maior e menor.
programa
{
	funcao inicio()
	{
		real numero, soma = 0.0, media, maior = 0.0, menor = 0.0
		inteiro i

		para (i = 1; i <= 5; i++)
		{
			escreva("Digite o ", i, "º número: ")
			leia(numero)
			soma = soma + numero

			se (i == 1)   // o primeiro número é o maior e o menor até agora
			{
				maior = numero
				menor = numero
			}
			senao
			{
				se (numero > maior)
				{
					maior = numero
				}
				se (numero < menor)
				{
					menor = numero
				}
			}
		}

		media = soma / 5

		escreva("Soma: ", soma, "\n")
		escreva("Média: ", media, "\n")
		escreva("Maior: ", maior, "\n")
		escreva("Menor: ", menor, "\n")
	}
}
