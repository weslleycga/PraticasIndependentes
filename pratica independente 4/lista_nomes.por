// Prática Independente 4 - Lista de nomes (versão Portugol)
// Usa vetor, laços para remover repetidos e ordenação pelo método da bolha.
programa
{
	inclua biblioteca Texto --> t

	const inteiro MAXIMO = 50

	// Compara dois nomes letra por letra, sem diferenciar maiúsculas e minúsculas.
	// Retorna -1 se a vem antes de b, 0 se são iguais, 1 se a vem depois de b.
	funcao inteiro comparar(cadeia a, cadeia b)
	{
		cadeia x = t.caixa_alta(a)
		cadeia y = t.caixa_alta(b)
		inteiro tam_x = t.numero_caracteres(x)
		inteiro tam_y = t.numero_caracteres(y)
		inteiro i = 0
		caracter cx, cy

		enquanto (i < tam_x e i < tam_y)
		{
			cx = t.obter_caracter(x, i)
			cy = t.obter_caracter(y, i)
			se (cx < cy)
			{
				retorne -1
			}
			se (cx > cy)
			{
				retorne 1
			}
			i++
		}
		// as letras em comum são iguais: o nome mais curto vem antes
		se (tam_x < tam_y)
		{
			retorne -1
		}
		se (tam_x > tam_y)
		{
			retorne 1
		}
		retorne 0
	}

	funcao inicio()
	{
		cadeia nomes[MAXIMO]
		cadeia unicos[MAXIMO]
		cadeia nome, temp
		inteiro total = 0, total_unicos = 0
		inteiro i, j
		logico repetido

		// 1. Ler os nomes e guardar no vetor
		escreva("Digite os nomes (digite 'fim' para terminar):\n")
		enquanto (total < MAXIMO)
		{
			escreva("Nome: ")
			leia(nome)
			se (t.caixa_alta(nome) == "FIM")
			{
				pare
			}
			nomes[total] = nome
			total++
		}

		se (total == 0)
		{
			escreva("Nenhum nome foi digitado.\n")
		}
		senao
		{
			// 2. Remover repetidos com laços: só copia para "unicos" se ainda não estiver lá
			para (i = 0; i < total; i++)
			{
				repetido = falso
				para (j = 0; j < total_unicos; j++)
				{
					se (comparar(nomes[i], unicos[j]) == 0)
					{
						repetido = verdadeiro
					}
				}
				se (nao repetido)
				{
					unicos[total_unicos] = nomes[i]
					total_unicos++
				}
			}

			// 3. Ordenar de A a Z pelo método da bolha
			para (i = 0; i < total_unicos - 1; i++)
			{
				para (j = 0; j < total_unicos - 1 - i; j++)
				{
					se (comparar(unicos[j], unicos[j + 1]) > 0)
					{
						// troca os dois de lugar
						temp = unicos[j]
						unicos[j] = unicos[j + 1]
						unicos[j + 1] = temp
					}
				}
			}

			// 4 e 5. Relatório final (Portugol não tem tupla: mostramos o par primeiro/último)
			escreva("\n=== RELATÓRIO FINAL ===\n")
			escreva("Nomes digitados: ", total, "\n")
			escreva("Nomes únicos:    ", total_unicos, "\n")
			escreva("Lista ordenada:  ")
			para (i = 0; i < total_unicos; i++)
			{
				escreva(unicos[i])
				se (i < total_unicos - 1)
				{
					escreva(", ")
				}
			}
			escreva("\n")
			escreva("Primeiro e último: (", unicos[0], ", ", unicos[total_unicos - 1], ")\n")
		}
	}
}
