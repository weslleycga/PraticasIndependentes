"""Prática Independente 6 - Sistema de Entregas (DeliveryMax).

Integração: Dicionário + Counter + Heap
  1. Contar quantas entregas existem por bairro   -> Counter
  2. Atender primeiro as entregas urgentes        -> heapq (fila de prioridade)
  3. Exibir os dados completos da entrega atendida -> dicionário
"""
import heapq
from collections import Counter

URGENTE = 1
NORMAL = 2
NOMES_PRIORIDADE = {URGENTE: "Urgente", NORMAL: "Normal"}

# Cada pedido é um dicionário com os dados da entrega
pedidos = [
    {"id": 101, "cliente": "Ana Souza", "bairro": "Cohama", "prioridade": NORMAL},
    {"id": 102, "cliente": "Bruno Lima", "bairro": "Renascença", "prioridade": URGENTE},
    {"id": 103, "cliente": "Carla Mendes", "bairro": "Cohama", "prioridade": URGENTE},
    {"id": 104, "cliente": "Daniel Costa", "bairro": "Centro", "prioridade": NORMAL},
    {"id": 105, "cliente": "Eduarda Rocha", "bairro": "Renascença", "prioridade": NORMAL},
    {"id": 106, "cliente": "Felipe Alves", "bairro": "Cohama", "prioridade": NORMAL},
    {"id": 107, "cliente": "Gabriela Nunes", "bairro": "Centro", "prioridade": URGENTE},
]


def contar_por_bairro(lista_pedidos):
    """1. Usa Counter para contar as entregas de cada bairro."""
    return Counter(pedido["bairro"] for pedido in lista_pedidos)


def montar_fila(lista_pedidos):
    """2. Monta a heap: menor prioridade sai primeiro (1 = urgente).

    A tupla é (prioridade, ordem_de_chegada, pedido). A ordem de chegada
    desempata dois pedidos com a mesma prioridade: quem chegou antes sai antes.
    """
    fila = []
    for ordem_chegada, pedido in enumerate(lista_pedidos):
        heapq.heappush(fila, (pedido["prioridade"], ordem_chegada, pedido))
    return fila


def exibir_entrega(pedido):
    """3. Mostra os dados completos da entrega atendida."""
    print("=== ENTREGA ATENDIDA ===")
    print(f"Pedido:     #{pedido['id']}")
    print(f"Cliente:    {pedido['cliente']}")
    print(f"Bairro:     {pedido['bairro']}")
    print(f"Prioridade: {pedido['prioridade']} ({NOMES_PRIORIDADE[pedido['prioridade']]})")


def main():
    # 1. Demanda por bairro
    entregas_por_bairro = contar_por_bairro(pedidos)
    print("=== ENTREGAS POR BAIRRO ===")
    for bairro, quantidade in entregas_por_bairro.most_common():
        print(f"{bairro:<12}{quantidade:>3}")
    print()

    # 2. Fila de prioridade e atendimento da primeira entrega
    fila = montar_fila(pedidos)
    _, _, entrega_atendida = heapq.heappop(fila)

    # 3. Dados completos da entrega atendida
    exibir_entrega(entrega_atendida)
    print()

    # Extra: próximas da fila, na ordem em que serão atendidas
    print("=== PRÓXIMAS DA FILA ===")
    while fila:
        _, _, pedido = heapq.heappop(fila)
        prioridade = NOMES_PRIORIDADE[pedido["prioridade"]]
        print(f"#{pedido['id']}  {pedido['cliente']:<16}{pedido['bairro']:<12}{prioridade}")


if __name__ == "__main__":
    main()
