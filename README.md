# Práticas Independentes

Exercícios práticos de Python (e alguns em Portugol) feitos durante o curso de
**Análise e Desenvolvimento de Sistemas**. Cada pasta é uma prática independente.

| Prática | Tema |
|---|---|
| [Prática 1](#prática-independente-1--entrada-saída-e-operadores) | Entrada, saída e operadores |
| [Prática 2](#prática-independente-2--estruturas-de-controle) | Estruturas de controle (Python e Portugol) |
| [Prática 3](#prática-independente-3--funções-e-módulos) | Funções e módulos |
| [Prática 4](#prática-independente-4--listas-conjuntos-e-tuplas) | Listas, conjuntos e tuplas |
| [Prática 5](#prática-independente-5--arquivos-regex-e-exceções) | Arquivos, regex e exceções |
| [Prática 6](#prática-independente-6--sistema-de-entregas) | Dicionário, Counter e Heap |
| [Prática 7](#prática-independente-7--orientação-a-objetos-banco) | Orientação a objetos |

## Como rodar

É preciso ter o **Python 3.10 ou mais novo** (a prática 2 usa `match-case`).
Entre na pasta da prática e execute o arquivo:

```bash
cd "pratica independente 1"
python3 01_calculadora_troco.py
```

Os arquivos `.por` são da versão em Portugol e abrem no **Portugol Studio**.

---

## Prática Independente 1 — Entrada, saída e operadores

Programas simples que recebem dados com `input()`, fazem contas e mostram o resultado com f-strings.

| Arquivo | O que faz |
|---|---|
| `01_calculadora_troco.py` | Recebe o valor da compra e o valor pago e calcula o troco (avisa se faltar dinheiro) |
| `02_conversor_tempo.py` | Converte segundos em horas, minutos e segundos usando `//` e `%` |
| `03_par_ou_impar.py` | Diz se um número é par ou ímpar com o operador `%` |
| `04_media_notas.py` | Lê 3 notas e mostra a média com 2 casas decimais |
| `05_calculadora_desconto.py` | Recebe preço e percentual de desconto e mostra o preço final |
| `06_inversor_nome.py` | Inverte um nome usando slicing `[::-1]` |

## Prática Independente 2 — Estruturas de controle

Cada exercício tem uma versão em **Python** (`.py`) e outra em **Portugol** (`.por`).

| Arquivo | Estrutura | O que faz |
|---|---|---|
| `01_classificacao_cliente` | `if / elif / else` | Classifica o cliente como Bronze, Prata, Ouro ou Diamante pela idade e renda |
| `02_menu_operacoes` | `match-case` / `escolha-caso` | Menu com 4 operações matemáticas (trata divisão por zero) |
| `03_cinco_numeros` | `for` / `para` | Lê 5 números e calcula soma, média, maior e menor |
| `04_senha` | `while` / `enquanto` | Pede a senha até acertar, conta as tentativas e bloqueia após 3 erros |

## Prática Independente 3 — Funções e módulos

| Arquivo | O que faz |
|---|---|
| `01_conversor.py` | Função `celsius_para_fahrenheit(c)` que devolve o valor com `return` |
| `02_validador.py` | Função que retorna `True` se a senha tiver 8 ou mais caracteres |
| `03_caixa.py` | Função com `*precos` que retorna total, item mais caro e média |
| `04_ficha_aluno.py` | Função com `**dados` que imprime uma informação por linha |
| `utilidades.py` + `05_usa_utilidades.py` | Módulo com três funções e um script que o importa |
| `06_lista_segura.py` | Adiciona um item a uma lista sem alterar a original (usa `.copy()`) |

## Prática Independente 4 — Listas, conjuntos e tuplas

Um único programa que lê nomes digitados pelo usuário (digite `fim` para parar) e:

1. guarda os nomes em uma **lista** com `append()`;
2. remove os repetidos convertendo para **conjunto** com `set()`;
3. ordena de A a Z com `sorted()`;
4. monta a **tupla** `(primeiro_nome, ultimo_nome)` com os índices `[0]` e `[-1]`;
5. mostra um relatório com o total digitado, os únicos, a lista ordenada e a tupla.

`lista_nomes.por` é a versão em Portugol: usa vetor, laços para remover repetidos e
ordenação pelo **método da bolha**.

## Prática Independente 5 — Arquivos, regex e exceções

Cinco mini-desafios. Cada um lê um arquivo de dados, valida com **expressões regulares**,
trata erros com `try/except/else/finally`, tem pelo menos uma **exceção personalizada**
e gera um relatório com f-strings.

| Pasta | O que faz | Gera |
|---|---|---|
| `01_cadastro_clientes` | Lê um CSV e valida email e CPF (incluindo os dígitos verificadores) | `clientes_validos.json` |
| `02_analise_log` | Extrai IPs, datas e erros de um arquivo de log | `resumo_log.txt` |
| `03_validador_formulario` | Valida telefone, data e CEP | `resultado_validacao.txt` |
| `04_processador_notas` | Calcula a média de cada aluno e trata notas inválidas | `boletim.txt` |
| `05_sistema_estoque` | Filtra produtos por categoria e indica o que precisa repor | `relatorio_<categoria>.txt` |

Os arquivos de entrada têm algumas linhas com erro de propósito, para mostrar o tratamento de exceções.

## Prática Independente 6 — Sistema de Entregas

Sistema da empresa fictícia **DeliveryMax** que integra três estruturas:

- **Dicionário** — guarda os dados de cada pedido (cliente, bairro e prioridade);
- **Counter** — conta quantas entregas existem por bairro;
- **Heap** (`heapq`) — fila de prioridade que atende primeiro as entregas urgentes
  (em caso de empate, quem chegou antes).

O programa mostra a demanda por bairro, atende a primeira entrega e exibe os dados completos dela.

## Prática Independente 7 — Orientação a objetos (Banco)

Cenário escolhido: **Banco**, com as classes `Conta`, `ContaCorrente` e `ContaPoupanca`.

- **`__init__`** e **`__str__`** em todas as classes;
- **Encapsulamento** com `@property`: o saldo só pode ser lido, e só muda por depósito ou saque;
- **Herança**: `ContaCorrente` e `ContaPoupanca` herdam de `Conta`;
- **Polimorfismo**: `sacar()` (a corrente pode usar o limite) e `atualizar_mes()`
  (a corrente cobra tarifa e a poupança rende juros);
- Exceção personalizada `SaldoInsuficienteError`;
- Testes com prints na função `main()` e **docstrings** em classes e métodos.
