"""
Regra de negocio (MiniCommerce): calculo de desconto no checkout.

- Cliente VIP recebe 20% se o pedido for >= R$200, senao 10%.
- Cliente nao-VIP com cupom valido recebe 15% (pedido >= R$200) ou 5% (pedido < R$200).
- Cliente nao-VIP sem cupom valido nao recebe desconto.

Esta funcao e o "sistema sob teste" derivado diretamente da tabela de decisao
apresentada no slide 6 da apresentacao (ver generate_apresentacao.py).
"""


def calcular_desconto(cliente_vip: bool, valor_pedido: float, cupom_valido: bool) -> float:
    valor_alto = valor_pedido >= 200.0

    if cliente_vip:
        return 0.20 if valor_alto else 0.10

    if cupom_valido:
        return 0.15 if valor_alto else 0.05

    return 0.0
