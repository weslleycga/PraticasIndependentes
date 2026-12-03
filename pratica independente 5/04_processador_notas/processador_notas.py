"""Cenário 4 - Processador de Notas.

Lê notas.txt (aluno;nota1;nota2;nota3), calcula a média de cada aluno,
trata os erros e salva o boletim em boletim.txt.
"""
import re
from pathlib import Path

PASTA = Path(__file__).parent
ARQUIVO_NOTAS = PASTA / "notas.txt"
ARQUIVO_BOLETIM = PASTA / "boletim.txt"

MEDIA_APROVACAO = 7.0
PADRAO_NOTA = re.compile(r"^\d{1,2}([.,]\d{1,2})?$")  # 8, 8.5, 7,25


class NotaInvalidaError(Exception):
    """Exceção personalizada: nota fora do formato ou do intervalo 0 a 10."""


def converter_nota(texto):
    texto = texto.strip()
    if not PADRAO_NOTA.match(texto):
        raise NotaInvalidaError(f"nota não numérica: {texto!r}")
    nota = float(texto.replace(",", "."))
    if not 0 <= nota <= 10:
        raise NotaInvalidaError(f"nota fora de 0 a 10: {nota}")
    return nota


def processar_linha(linha):
    """Devolve (aluno, media) ou lança NotaInvalidaError / ValueError."""
    partes = linha.strip().split(";")
    if len(partes) != 4:
        raise ValueError(f"esperava 3 notas, veio {len(partes) - 1}")
    aluno = partes[0]
    notas = [converter_nota(nota) for nota in partes[1:]]
    return aluno, sum(notas) / len(notas)


def main():
    resultados = []
    erros = []

    try:
        with open(ARQUIVO_NOTAS, encoding="utf-8") as arquivo:
            for numero_linha, linha in enumerate(arquivo, start=1):
                if not linha.strip() or linha.startswith("#"):
                    continue
                try:
                    resultados.append(processar_linha(linha))
                except (NotaInvalidaError, ValueError) as erro:
                    erros.append(f"linha {numero_linha}: {erro}")
    except FileNotFoundError:
        print(f"Arquivo não encontrado: {ARQUIVO_NOTAS.name}")
    else:
        linhas = ["=== BOLETIM ===", f"{'Aluno':<18}{'Média':>6}  Situação"]
        for aluno, media in resultados:
            situacao = "Aprovado" if media >= MEDIA_APROVACAO else "Reprovado"
            linhas.append(f"{aluno:<18}{media:>6.2f}  {situacao}")
        if resultados:
            media_turma = sum(media for _, media in resultados) / len(resultados)
            linhas.append(f"\nMédia da turma: {media_turma:.2f}")
        linhas.append(f"Linhas com erro: {len(erros)}")
        linhas.extend(f"  - {erro}" for erro in erros)

        boletim = "\n".join(linhas)
        with open(ARQUIVO_BOLETIM, "w", encoding="utf-8") as arquivo:
            arquivo.write(boletim + "\n")
        print(boletim)
        print(f"\nBoletim salvo em {ARQUIVO_BOLETIM.name}")
    finally:
        print("Processamento de notas finalizado.")


if __name__ == "__main__":
    main()
