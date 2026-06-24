# MiniCommerce - Testes e Qualidade de Software

Atividades práticas da disciplina de Teste e Qualidade de Software (UniCatólica),
usando o sistema fictício **MiniCommerce** como base.

## Atividades 01 e 02 — BDD no checkout

- `features/checkout.feature` — 6 cenários BDD (Gherkin) cobrindo as regras de
  negócio do checkout: cálculo de frete por CEP, parcelamento, aprovação de
  pagamento, indisponibilidade de gateway e carrinho vazio.
- `minicommerce/domain.py` — implementação das regras de negócio.
- `features/steps/checkout_steps.py` — step definitions (behave) que ligam o
  Gherkin ao código.

Como executar:

```bash
pip install behave
python -m behave
```

## Atividade 03 — Tabela de Decisão

Pasta `atividade-03-tabela-decisao/`:

- `Apresentacao_Tabela_de_Decisao.pptx` — apresentação sobre a técnica de
  Tabela de Decisão, com exemplo prático em Python.
- `decisao_desconto.py` — regra de desconto do checkout derivada da tabela.
- `test_decisao_desconto.py` — testes (`pytest.parametrize`), um por regra da
  tabela.
- `generate_apresentacao.py` — script que gera o `.pptx` (usa `python-pptx`).

Como executar os testes:

```bash
pip install pytest
cd atividade-03-tabela-decisao
python -m pytest -v
```
