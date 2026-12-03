// Prática 2 - ESCOLHA / CASO (versão Portugol)
// Menu com 4 operações matemáticas; executa a escolhida.
programa
{
	funcao inicio()
	{
		inteiro opcao
		real a, b

		escreva("=== MENU ===\n")
		escreva("1 - Somar\n")
		escreva("2 - Subtrair\n")
		escreva("3 - Multiplicar\n")
		escreva("4 - Dividir\n")
		escreva("Escolha uma opção: ")
		leia(opcao)

		escreva("Primeiro número: ")
		leia(a)
		escreva("Segundo número: ")
		leia(b)

		escolha (opcao)
		{
			caso 1:
				escreva("Resultado: ", a + b, "\n")
				pare
			caso 2:
				escreva("Resultado: ", a - b, "\n")
				pare
			caso 3:
				escreva("Resultado: ", a * b, "\n")
				pare
			caso 4:
				se (b == 0)
				{
					escreva("Não é possível dividir por zero.\n")
				}
				senao
				{
					escreva("Resultado: ", a / b, "\n")
				}
				pare
			caso contrario:
				escreva("Opção inválida.\n")
		}
	}
}
