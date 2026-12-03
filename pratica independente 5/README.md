# Prática Independente 5 - Mini-Desafios

Cinco cenários em Python usando arquivos (`with open()`), expressões regulares,
tratamento de exceções (`try/except/else/finally`), exceções personalizadas e
relatórios com f-strings.

| Pasta | Cenário | Lê | Gera |
|---|---|---|---|
| `01_cadastro_clientes` | Valida email e CPF | `clientes.csv` | `clientes_validos.json` |
| `02_analise_log` | Extrai IPs, datas e erros | `servidor.log` | `resumo_log.txt` |
| `03_validador_formulario` | Valida telefone, data e CEP | `formularios.csv` | `resultado_validacao.txt` |
| `04_processador_notas` | Calcula médias e trata erros | `notas.txt` | `boletim.txt` |
| `05_sistema_estoque` | Filtra produtos por categoria | `produtos.csv` | `relatorio_<categoria>.txt` |

## Como rodar

Entre na pasta do cenário e execute o script, por exemplo:

```bash
cd 01_cadastro_clientes
python3 cadastro_clientes.py
```

Os arquivos de entrada trazem de propósito algumas linhas com erro, para mostrar
o tratamento de exceções funcionando.
