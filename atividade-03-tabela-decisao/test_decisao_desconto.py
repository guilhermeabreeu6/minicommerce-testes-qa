"""
Cada caso de teste corresponde a UMA regra (coluna) da tabela de decisao,
garantindo rastreabilidade direta entre regra de negocio e teste.

Regra | Cliente VIP | Valor >= R$200 | Cupom valido | Desconto
  R1  |      S      |        S        |      -       |   20%
  R2  |      S      |        N        |      -       |   10%
  R3  |      N      |        S        |      S       |   15%
  R4  |      N      |        S        |      N       |    0%
  R5  |      N      |        N        |      S       |    5%
  R6  |      N      |        N        |      N       |    0%
"""
import pytest

from decisao_desconto import calcular_desconto


@pytest.mark.parametrize(
    "regra, vip, valor, cupom, desconto_esperado",
    [
        ("R1", True, 250.0, False, 0.20),
        ("R2", True, 80.0, False, 0.10),
        ("R3", False, 300.0, True, 0.15),
        ("R4", False, 300.0, False, 0.00),
        ("R5", False, 50.0, True, 0.05),
        ("R6", False, 50.0, False, 0.00),
    ],
)
def test_calcular_desconto_segundo_tabela_de_decisao(regra, vip, valor, cupom, desconto_esperado):
    assert calcular_desconto(vip, valor, cupom) == desconto_esperado
