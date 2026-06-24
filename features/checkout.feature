Feature: Checkout do MiniCommerce
  Como cliente do MiniCommerce
  Quero finalizar minha compra
  Para que meu pedido seja criado corretamente

  Scenario: Calcular frete com CEP nacional valido
    Given que o carrinho possui produtos
    And que o usuario informa o CEP nacional valido "77000-000"
    When o sistema calcula o frete
    Then o valor do frete deve ser retornado com sucesso

  Scenario: Rejeitar calculo de frete com CEP invalido
    Given que o carrinho possui produtos
    And que o usuario informa o CEP invalido "ABC123"
    When o sistema tenta calcular o frete
    Then o sistema deve informar que o CEP e invalido

  Scenario: Oferecer parcelamento para pedido a partir de R$ 100,00
    Given que o carrinho possui valor total de R$ 150,00
    When o cliente acessa as opcoes de pagamento
    Then o sistema deve oferecer parcelamento

  Scenario: Criar pedido quando o pagamento e aprovado
    Given que o carrinho possui produtos
    And que o gateway de pagamento aprovara a cobranca
    When o cliente finaliza a compra
    Then o pedido deve ser criado com sucesso

  Scenario: Nao criar pedido quando o gateway esta indisponivel
    Given que o carrinho possui produtos
    And que o gateway de pagamento esta indisponivel
    When o cliente finaliza a compra
    Then o sistema deve informar falha de comunicacao
    And o pedido nao deve ser criado

  Scenario: Impedir checkout com carrinho vazio
    Given que o carrinho esta vazio
    When o cliente tenta finalizar a compra
    Then o sistema deve impedir o checkout
    And deve informar que o carrinho esta vazio
