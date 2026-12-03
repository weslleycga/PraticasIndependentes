# Prática Independente 7 - Mini-Desafio: Banco

Cenário escolhido: **Banco**, com as classes `Conta`, `ContaCorrente` e `ContaPoupanca`.

| Requisito | Onde está |
|---|---|
| Classes com atributos e métodos | `Conta`, `ContaCorrente`, `ContaPoupanca` |
| `__init__` | Nas três classes (as filhas chamam `super().__init__`) |
| `__str__` | Nas três classes, para exibir a conta |
| Encapsulamento com `@property` | `saldo` e `numero` só leitura; `titular` com validação no setter |
| Herança | `ContaCorrente` e `ContaPoupanca` herdam de `Conta` |
| Polimorfismo | `sacar()` (corrente usa limite) e `atualizar_mes()` (corrente cobra tarifa, poupança rende) |
| Testes e docstrings | Função `main()` com prints; docstrings em classes e métodos |

## Como rodar

```bash
python3 banco.py
```
