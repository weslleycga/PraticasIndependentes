"""Cenário 5 - Sistema de Estoque.

Lê produtos.csv, filtra por categoria e salva o relatório em
relatorio_<categoria>.txt.
"""
import csv
import re
from pathlib import Path

PASTA = Path(__file__).parent
ARQUIVO_PRODUTOS = PASTA / "produtos.csv"

PADRAO_CODIGO = re.compile(r"^P\d{3}$")  # P001, P002...
ESTOQUE_MINIMO = 5


class ProdutoInvalidoError(Exception):
    """Exceção personalizada: linha de produto com dado inválido."""


class CategoriaNaoEncontradaError(Exception):
    """Exceção personalizada: categoria pedida não existe no estoque."""


def ler_produto(linha):
    if not PADRAO_CODIGO.match(linha["codigo"]):
        raise ProdutoInvalidoError(f"código inválido: {linha['codigo']}")
    try:
        quantidade = int(linha["quantidade"])
        preco = float(linha["preco"])
    except ValueError:
        raise ProdutoInvalidoError(f"{linha['codigo']}: quantidade ou preço não numérico") from None
    return {
        "codigo": linha["codigo"],
        "nome": linha["nome"],
        "categoria": linha["categoria"],
        "quantidade": quantidade,
        "preco": preco,
    }


def filtrar_por_categoria(produtos, categoria):
    filtrados = [p for p in produtos if p["categoria"].lower() == categoria.lower()]
    if not filtrados:
        raise CategoriaNaoEncontradaError(f"categoria '{categoria}' não encontrada")
    return filtrados


def montar_relatorio(categoria, produtos):
    linhas = [f"=== RELATÓRIO DE ESTOQUE: {categoria.upper()} ===",
              f"{'Código':<7}{'Produto':<24}{'Qtd':>5}{'Preço':>11}{'Total':>12}"]
    valor_total = 0
    for produto in produtos:
        subtotal = produto["quantidade"] * produto["preco"]
        valor_total += subtotal
        alerta = "  <- repor" if produto["quantidade"] < ESTOQUE_MINIMO else ""
        linhas.append(f"{produto['codigo']:<7}{produto['nome']:<24}{produto['quantidade']:>5}"
                      f"{produto['preco']:>11.2f}{subtotal:>12.2f}{alerta}")
    valor_formatado = f"{valor_total:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
    linhas.append(f"\nValor total em estoque: R$ {valor_formatado}")
    return "\n".join(linhas)


def main():
    produtos = []
    erros = []

    try:
        with open(ARQUIVO_PRODUTOS, encoding="utf-8") as arquivo:
            for linha in csv.DictReader(arquivo):
                try:
                    produtos.append(ler_produto(linha))
                except ProdutoInvalidoError as erro:
                    erros.append(str(erro))
    except FileNotFoundError:
        print(f"Arquivo não encontrado: {ARQUIVO_PRODUTOS.name}")
        return
    finally:
        print("Leitura do arquivo de produtos finalizada.")

    if erros:
        print(f"Linhas ignoradas ({len(erros)}):")
        for erro in erros:
            print(f"  - {erro}")

    categorias = sorted({produto["categoria"] for produto in produtos})
    print(f"\nCategorias disponíveis: {', '.join(categorias)}")
    categoria = input("Digite a categoria: ").strip()

    try:
        filtrados = filtrar_por_categoria(produtos, categoria)
    except CategoriaNaoEncontradaError as erro:
        print(f"Erro: {erro}")
    else:
        relatorio = montar_relatorio(categoria, filtrados)
        arquivo_relatorio = PASTA / f"relatorio_{categoria.lower()}.txt"
        with open(arquivo_relatorio, "w", encoding="utf-8") as arquivo:
            arquivo.write(relatorio + "\n")
        print("\n" + relatorio)
        print(f"\nRelatório salvo em {arquivo_relatorio.name}")


if __name__ == "__main__":
    main()
