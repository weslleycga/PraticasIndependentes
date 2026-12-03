"""Cenário 1 - Cadastro de Clientes.

Lê clientes.csv, valida email e CPF com regex, salva os válidos em
clientes_validos.json e mostra um relatório.
"""
import csv
import json
import re
from pathlib import Path

PASTA = Path(__file__).parent
ARQUIVO_ENTRADA = PASTA / "clientes.csv"
ARQUIVO_SAIDA = PASTA / "clientes_validos.json"

PADRAO_EMAIL = re.compile(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$")
PADRAO_CPF = re.compile(r"^\d{3}\.?\d{3}\.?\d{3}-?\d{2}$")


class ClienteInvalidoError(Exception):
    """Exceção personalizada: dado de cliente inválido."""


def cpf_tem_digitos_validos(cpf):
    """Confere os dois dígitos verificadores do CPF."""
    numeros = [int(digito) for digito in re.sub(r"\D", "", cpf)]
    if len(set(numeros)) == 1:  # 000.000.000-00, 111.111.111-11...
        return False
    for posicao in (9, 10):
        soma = sum(numeros[i] * (posicao + 1 - i) for i in range(posicao))
        digito_esperado = (soma * 10) % 11 % 10
        if numeros[posicao] != digito_esperado:
            return False
    return True


def validar_cliente(cliente):
    """Lança ClienteInvalidoError se email ou CPF forem inválidos."""
    if not PADRAO_EMAIL.match(cliente["email"]):
        raise ClienteInvalidoError(f"email inválido: {cliente['email']}")
    if not PADRAO_CPF.match(cliente["cpf"]):
        raise ClienteInvalidoError(f"CPF em formato inválido: {cliente['cpf']}")
    if not cpf_tem_digitos_validos(cliente["cpf"]):
        raise ClienteInvalidoError(f"CPF inexistente: {cliente['cpf']}")


def main():
    clientes_validos = []
    erros = []

    try:
        with open(ARQUIVO_ENTRADA, encoding="utf-8") as arquivo:
            for cliente in csv.DictReader(arquivo):
                try:
                    validar_cliente(cliente)
                except ClienteInvalidoError as erro:
                    erros.append(f"{cliente['nome']}: {erro}")
                else:
                    clientes_validos.append(cliente)
    except FileNotFoundError:
        print(f"Arquivo não encontrado: {ARQUIVO_ENTRADA.name}")
        return
    else:
        with open(ARQUIVO_SAIDA, "w", encoding="utf-8") as arquivo:
            json.dump(clientes_validos, arquivo, ensure_ascii=False, indent=2)
    finally:
        print("Leitura do arquivo de clientes finalizada.")

    print("\n=== RELATÓRIO DE CADASTRO ===")
    print(f"{'Clientes lidos:':<20}{len(clientes_validos) + len(erros):>5}")
    print(f"{'Válidos:':<20}{len(clientes_validos):>5}")
    print(f"{'Inválidos:':<20}{len(erros):>5}")
    for mensagem in erros:
        print(f"  - {mensagem}")
    print(f"Válidos salvos em {ARQUIVO_SAIDA.name}")


if __name__ == "__main__":
    main()
