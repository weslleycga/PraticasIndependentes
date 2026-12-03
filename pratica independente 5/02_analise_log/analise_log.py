"""Cenário 2 - Análise de Log.

Lê servidor.log, extrai IPs, datas e erros com regex e salva um resumo
em resumo_log.txt.
"""
import re
from collections import Counter
from pathlib import Path

PASTA = Path(__file__).parent
ARQUIVO_LOG = PASTA / "servidor.log"
ARQUIVO_RESUMO = PASTA / "resumo_log.txt"

PADRAO_LINHA = re.compile(
    r"^(?P<data>\d{4}-\d{2}-\d{2}) (?P<hora>\d{2}:\d{2}:\d{2}) "
    r"(?P<nivel>INFO|WARNING|ERROR) "
    r"(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) (?P<mensagem>.+)$"
)


class LinhaLogInvalidaError(Exception):
    """Exceção personalizada: linha fora do formato esperado."""


def analisar_linha(linha):
    """Retorna os dados da linha ou lança LinhaLogInvalidaError."""
    resultado = PADRAO_LINHA.match(linha.strip())
    if resultado is None:
        raise LinhaLogInvalidaError(f"formato inválido: {linha.strip()!r}")
    return resultado.groupdict()


def montar_resumo(registros, linhas_invalidas):
    contagem_ips = Counter(registro["ip"] for registro in registros)
    contagem_niveis = Counter(registro["nivel"] for registro in registros)
    datas = sorted({registro["data"] for registro in registros})
    erros = [registro for registro in registros if registro["nivel"] == "ERROR"]

    linhas = ["=== RESUMO DO LOG ===",
              f"Período: {datas[0]} a {datas[-1]}",
              f"Registros válidos: {len(registros)}",
              f"Linhas inválidas: {len(linhas_invalidas)}",
              "",
              "Registros por nível:"]
    for nivel, quantidade in contagem_niveis.most_common():
        linhas.append(f"  {nivel:<8}{quantidade:>3}")
    linhas.append("")
    linhas.append("Acessos por IP:")
    for ip, quantidade in contagem_ips.most_common():
        linhas.append(f"  {ip:<15}{quantidade:>3}")
    linhas.append("")
    linhas.append("Erros encontrados:")
    for erro in erros:
        linhas.append(f"  [{erro['data']} {erro['hora']}] {erro['ip']} - {erro['mensagem']}")
    return "\n".join(linhas)


def main():
    registros = []
    linhas_invalidas = []

    try:
        with open(ARQUIVO_LOG, encoding="utf-8") as arquivo:
            for linha in arquivo:
                if not linha.strip():
                    continue
                try:
                    registros.append(analisar_linha(linha))
                except LinhaLogInvalidaError as erro:
                    linhas_invalidas.append(str(erro))
    except FileNotFoundError:
        print(f"Arquivo não encontrado: {ARQUIVO_LOG.name}")
    else:
        if not registros:
            print("Nenhum registro válido no log.")
            return
        resumo = montar_resumo(registros, linhas_invalidas)
        with open(ARQUIVO_RESUMO, "w", encoding="utf-8") as arquivo:
            arquivo.write(resumo + "\n")
        print(resumo)
        print(f"\nResumo salvo em {ARQUIVO_RESUMO.name}")
    finally:
        print("Análise do log finalizada.")


if __name__ == "__main__":
    main()
