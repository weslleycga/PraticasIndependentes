"""Prática Independente 7 - Mini-Desafio: Banco.

Classes: Conta (base), ContaCorrente e ContaPoupanca (herdam de Conta).

Conceitos usados:
  - classes com atributos e métodos
  - __init__ para inicializar e __str__ para exibir
  - encapsulamento com @property (saldo só muda por depósito/saque)
  - herança (ContaCorrente e ContaPoupanca herdam de Conta)
  - polimorfismo (sacar() e atualizar_mes() fazem coisas diferentes em cada conta)
"""


class SaldoInsuficienteError(Exception):
    """Erro lançado quando não há saldo (ou limite) para a operação."""


class Conta:
    """Conta bancária básica, base para os outros tipos de conta."""

    def __init__(self, numero, titular, saldo_inicial=0.0):
        """Cria a conta com número, nome do titular e saldo inicial."""
        self._numero = numero
        self.titular = titular  # usa o setter abaixo, que valida o nome
        self._saldo = 0.0
        if saldo_inicial > 0:
            self.depositar(saldo_inicial)

    # ---------- encapsulamento ----------
    @property
    def numero(self):
        """Número da conta (somente leitura)."""
        return self._numero

    @property
    def saldo(self):
        """Saldo atual (somente leitura: muda só por depósito e saque)."""
        return self._saldo

    @property
    def titular(self):
        """Nome do titular da conta."""
        return self._titular

    @titular.setter
    def titular(self, nome):
        if not nome or not nome.strip():
            raise ValueError("O nome do titular não pode ficar vazio.")
        self._titular = nome.strip().title()

    # ---------- operações ----------
    def depositar(self, valor):
        """Adiciona dinheiro na conta. O valor precisa ser positivo."""
        if valor <= 0:
            raise ValueError("O valor do depósito precisa ser positivo.")
        self._saldo += valor

    def sacar(self, valor):
        """Retira dinheiro da conta, se houver saldo."""
        if valor <= 0:
            raise ValueError("O valor do saque precisa ser positivo.")
        if valor > self._saldo:
            raise SaldoInsuficienteError(f"Saldo insuficiente na conta {self.numero}.")
        self._saldo -= valor

    def transferir(self, valor, conta_destino):
        """Saca desta conta e deposita na conta de destino."""
        self.sacar(valor)
        conta_destino.depositar(valor)

    def atualizar_mes(self):
        """Aplica as regras de fim de mês. Na conta básica, nada muda."""

    def tipo(self):
        """Nome do tipo da conta, usado na exibição."""
        return "Conta"

    def __str__(self):
        return f"[{self.tipo()}] Nº {self.numero} | {self.titular} | Saldo: R$ {self.saldo:.2f}"


class ContaCorrente(Conta):
    """Conta com limite de cheque especial e tarifa mensal."""

    TARIFA_MENSAL = 15.00

    def __init__(self, numero, titular, saldo_inicial=0.0, limite=500.0):
        """Cria a conta corrente com um limite de cheque especial."""
        super().__init__(numero, titular, saldo_inicial)
        self._limite = limite

    @property
    def limite(self):
        """Limite do cheque especial."""
        return self._limite

    def sacar(self, valor):
        """Polimorfismo: permite sacar usando também o limite."""
        if valor <= 0:
            raise ValueError("O valor do saque precisa ser positivo.")
        if valor > self._saldo + self._limite:
            raise SaldoInsuficienteError(
                f"Saldo + limite insuficientes na conta {self.numero}."
            )
        self._saldo -= valor

    def atualizar_mes(self):
        """Polimorfismo: na corrente, o fim do mês cobra a tarifa."""
        self._saldo -= self.TARIFA_MENSAL

    def tipo(self):
        return "Corrente"

    def __str__(self):
        return f"{super().__str__()} | Limite: R$ {self.limite:.2f}"


class ContaPoupanca(Conta):
    """Conta que rende juros todo mês e não tem limite."""

    def __init__(self, numero, titular, saldo_inicial=0.0, taxa_rendimento=0.005):
        """Cria a poupança com a taxa de rendimento mensal (0.005 = 0,5%)."""
        super().__init__(numero, titular, saldo_inicial)
        self._taxa_rendimento = taxa_rendimento

    @property
    def taxa_rendimento(self):
        """Taxa de rendimento mensal."""
        return self._taxa_rendimento

    def atualizar_mes(self):
        """Polimorfismo: na poupança, o fim do mês rende juros."""
        self._saldo += self._saldo * self._taxa_rendimento

    def tipo(self):
        return "Poupança"

    def __str__(self):
        return f"{super().__str__()} | Rende {self.taxa_rendimento * 100:.1f}% a.m."


def main():
    """Testa as classes com prints."""
    corrente = ContaCorrente(1001, "ana souza", saldo_inicial=300, limite=500)
    poupanca = ContaPoupanca(2001, "bruno lima", saldo_inicial=1000)

    print("=== CONTAS CRIADAS ===")
    print(corrente)
    print(poupanca)

    print("\n=== OPERAÇÕES ===")
    corrente.depositar(200)
    print(f"Ana depositou R$ 200,00 -> saldo R$ {corrente.saldo:.2f}")

    corrente.sacar(800)  # usa R$ 300 do limite
    print(f"Ana sacou R$ 800,00 (usou o limite) -> saldo R$ {corrente.saldo:.2f}")

    poupanca.transferir(250, corrente)
    print("Bruno transferiu R$ 250,00 para Ana")

    print("\n=== TRATAMENTO DE ERROS ===")
    try:
        poupanca.sacar(5000)
    except SaldoInsuficienteError as erro:
        print(f"Erro esperado: {erro}")

    try:
        corrente.depositar(-50)
    except ValueError as erro:
        print(f"Erro esperado: {erro}")

    try:
        poupanca.saldo = 1_000_000  # @property sem setter: não deixa alterar
    except AttributeError:
        print("Erro esperado: o saldo não pode ser alterado diretamente.")

    print("\n=== POLIMORFISMO: FIM DO MÊS ===")
    # Mesmo método, comportamento diferente em cada tipo de conta
    for conta in [corrente, poupanca]:
        saldo_antes = conta.saldo
        conta.atualizar_mes()
        print(f"{conta.tipo():<9} R$ {saldo_antes:>8.2f} -> R$ {conta.saldo:>8.2f}")

    print("\n=== SITUAÇÃO FINAL ===")
    print(corrente)
    print(poupanca)


if __name__ == "__main__":
    main()
