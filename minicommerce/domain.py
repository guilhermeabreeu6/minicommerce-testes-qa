"""Regras de negocio do modulo de checkout do MiniCommerce."""
import re
from dataclasses import dataclass, field


class CepInvalidoError(Exception):
    pass


class GatewayIndisponivelError(Exception):
    pass


class CarrinhoVazioError(Exception):
    pass


@dataclass
class Produto:
    nome: str
    preco: float


@dataclass
class Carrinho:
    itens: list = field(default_factory=list)

    def adicionar(self, produto: Produto, quantidade: int = 1):
        self.itens.append((produto, quantidade))

    def esta_vazio(self) -> bool:
        return len(self.itens) == 0

    def valor_total(self) -> float:
        return sum(p.preco * q for p, q in self.itens)


def cep_nacional_valido(cep: str) -> bool:
    return bool(re.fullmatch(r"\d{5}-?\d{3}", cep or ""))


def calcular_frete(carrinho: Carrinho, cep: str) -> float:
    if carrinho.esta_vazio():
        raise CarrinhoVazioError("Carrinho vazio nao pode calcular frete")
    if not cep_nacional_valido(cep):
        raise CepInvalidoError("CEP invalido para entrega nacional")
    return 25.0


VALOR_MINIMO_PARCELAMENTO = 100.0


def parcelamento_disponivel(valor_total: float) -> bool:
    return valor_total >= VALOR_MINIMO_PARCELAMENTO


class PaymentGateway:
    """Interface a ser implementada (ou mockada nos testes)."""

    def cobrar(self, valor: float) -> str:
        raise NotImplementedError


class Pedido:
    def __init__(self, carrinho: Carrinho):
        self.carrinho = carrinho
        self.status = "PENDENTE"


class Checkout:
    def __init__(self, gateway: PaymentGateway):
        self.gateway = gateway

    def finalizar_compra(self, carrinho: Carrinho) -> Pedido | None:
        if carrinho.esta_vazio():
            raise CarrinhoVazioError("Carrinho vazio nao pode seguir para pagamento")

        try:
            resultado = self.gateway.cobrar(carrinho.valor_total())
        except ConnectionError:
            raise GatewayIndisponivelError(
                "Falha de comunicacao com o gateway de pagamento"
            )

        if resultado != "APROVADO":
            return None

        pedido = Pedido(carrinho)
        pedido.status = "CRIADO"
        return pedido
