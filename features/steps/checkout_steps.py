from behave import given, when, then

from minicommerce.domain import (
    Carrinho,
    Produto,
    Checkout,
    PaymentGateway,
    calcular_frete,
    parcelamento_disponivel,
    CepInvalidoError,
    GatewayIndisponivelError,
    CarrinhoVazioError,
)


class FakeGateway(PaymentGateway):
    def __init__(self, comportamento="APROVADO"):
        self.comportamento = comportamento

    def cobrar(self, valor):
        if self.comportamento == "INDISPONIVEL":
            raise ConnectionError("gateway fora do ar")
        return self.comportamento


@given("que o carrinho possui produtos")
def step_carrinho_com_produtos(context):
    context.carrinho = Carrinho()
    context.carrinho.adicionar(Produto("Mouse", 50.0), 1)


@given("que o carrinho esta vazio")
def step_carrinho_vazio(context):
    context.carrinho = Carrinho()


@given('que o usuario informa o CEP nacional valido "{cep}"')
def step_cep_valido(context, cep):
    context.cep = cep


@given('que o usuario informa o CEP invalido "{cep}"')
def step_cep_invalido(context, cep):
    context.cep = cep


@given("que o carrinho possui valor total de R$ {valor}")
def step_valor_total(context, valor):
    valor_float = float(valor.replace(".", "").replace(",", "."))
    context.carrinho = Carrinho()
    context.carrinho.adicionar(Produto("Produto unico", valor_float), 1)


@given("que o gateway de pagamento aprovara a cobranca")
def step_gateway_aprova(context):
    context.gateway = FakeGateway("APROVADO")


@given("que o gateway de pagamento esta indisponivel")
def step_gateway_indisponivel(context):
    context.gateway = FakeGateway("INDISPONIVEL")


@when("o sistema calcula o frete")
def step_calcula_frete(context):
    context.erro = None
    context.frete = None
    try:
        context.frete = calcular_frete(context.carrinho, context.cep)
    except Exception as e:
        context.erro = e


@when("o sistema tenta calcular o frete")
def step_tenta_calcular_frete(context):
    step_calcula_frete(context)


@when("o cliente acessa as opcoes de pagamento")
def step_acessa_pagamento(context):
    context.parcelamento_disponivel = parcelamento_disponivel(
        context.carrinho.valor_total()
    )


@when("o cliente finaliza a compra")
def step_finaliza_compra(context):
    context.erro = None
    context.pedido = None
    checkout = Checkout(context.gateway)
    try:
        context.pedido = checkout.finalizar_compra(context.carrinho)
    except Exception as e:
        context.erro = e


@when("o cliente tenta finalizar a compra")
def step_tenta_finalizar_compra(context):
    context.erro = None
    context.pedido = None
    checkout = Checkout(FakeGateway("APROVADO"))
    try:
        context.pedido = checkout.finalizar_compra(context.carrinho)
    except Exception as e:
        context.erro = e


@then("o valor do frete deve ser retornado com sucesso")
def step_frete_sucesso(context):
    assert context.erro is None
    assert context.frete is not None


@then("o sistema deve informar que o CEP e invalido")
def step_cep_invalido_erro(context):
    assert isinstance(context.erro, CepInvalidoError)


@then("o sistema deve oferecer parcelamento")
def step_oferece_parcelamento(context):
    assert context.parcelamento_disponivel is True


@then("o pedido deve ser criado com sucesso")
def step_pedido_criado(context):
    assert context.erro is None
    assert context.pedido is not None
    assert context.pedido.status == "CRIADO"


@then("o sistema deve informar falha de comunicacao")
def step_falha_comunicacao(context):
    assert isinstance(context.erro, GatewayIndisponivelError)


@then("o pedido nao deve ser criado")
def step_pedido_nao_criado(context):
    assert context.pedido is None


@then("o sistema deve impedir o checkout")
def step_impede_checkout(context):
    assert isinstance(context.erro, CarrinhoVazioError)


@then("deve informar que o carrinho esta vazio")
def step_informa_carrinho_vazio(context):
    assert "vazio" in str(context.erro).lower()
