"""Cenário 3 - Validador de Formulário.

Lê formularios.csv, valida telefone, data e CEP com regex e salva o
resultado em resultado_validacao.txt.
"""
import csv
import re
from datetime import datetime
from pathlib import Path

PASTA = Path(__file__).parent
ARQUIVO_ENTRADA = PASTA / "formularios.csv"
ARQUIVO_SAIDA = PASTA / "resultado_validacao.txt"

# (98) 98765-4321, 98 3232-1234, 98987654321...
PADRAO_TELEFONE = re.compile(r"^\(?\d{2}\)?\s?9?\d{4}-?\d{4}$")
PADRAO_DATA = re.compile(r"^(\d{2})/(\d{2})/(\d{4})$")  # dd/mm/aaaa
PADRAO_CEP = re.compile(r"^\d{5}-?\d{3}$")  # 65000-000 ou 65000000


class CampoInvalidoError(Exception):
    """Exceção personalizada: campo do formulário inválido."""

    def __init__(self, campo, valor):
        self.campo = campo
        self.valor = valor
        super().__init__(f"campo {campo} inválido ({valor})")


def validar_telefone(telefone):
    if not PADRAO_TELEFONE.match(telefone):
        raise CampoInvalidoError("telefone", telefone)


def validar_data(data):
    if not PADRAO_DATA.match(data):
        raise CampoInvalidoError("data", data)
    try:
        datetime.strptime(data, "%d/%m/%Y")  # pega datas como 31/02
    except ValueError:
        raise CampoInvalidoError("data", data) from None


def validar_cep(cep):
    if not PADRAO_CEP.match(cep):
        raise CampoInvalidoError("CEP", cep)


def validar_formulario(formulario):
    """Valida todos os campos e devolve a lista de problemas encontrados."""
    problemas = []
    validacoes = [
        (validar_telefone, formulario["telefone"]),
        (validar_data, formulario["data_nascimento"]),
        (validar_cep, formulario["cep"]),
    ]
    for funcao_validacao, valor in validacoes:
        try:
            funcao_validacao(valor)
        except CampoInvalidoError as erro:
            problemas.append(str(erro))
    return problemas


def main():
    linhas_relatorio = ["=== RESULTADO DA VALIDAÇÃO ==="]
    total_validos = 0

    try:
        with open(ARQUIVO_ENTRADA, encoding="utf-8") as arquivo:
            formularios = list(csv.DictReader(arquivo))
    except FileNotFoundError:
        print(f"Arquivo não encontrado: {ARQUIVO_ENTRADA.name}")
    else:
        for formulario in formularios:
            problemas = validar_formulario(formulario)
            if problemas:
                linhas_relatorio.append(f"[X] {formulario['nome']:<15} {'; '.join(problemas)}")
            else:
                total_validos += 1
                linhas_relatorio.append(f"[OK] {formulario['nome']:<14} todos os campos válidos")
        linhas_relatorio.append("")
        linhas_relatorio.append(f"Formulários válidos: {total_validos} de {len(formularios)}")

        relatorio = "\n".join(linhas_relatorio)
        with open(ARQUIVO_SAIDA, "w", encoding="utf-8") as arquivo:
            arquivo.write(relatorio + "\n")
        print(relatorio)
        print(f"\nResultado salvo em {ARQUIVO_SAIDA.name}")
    finally:
        print("Validação finalizada.")


if __name__ == "__main__":
    main()
