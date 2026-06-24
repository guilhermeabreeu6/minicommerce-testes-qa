"""Gera o arquivo Apresentacao_Tabela_de_Decisao.pptx para a Atividade 03."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

AZUL = RGBColor(0x1F, 0x2A, 0x6E)
CINZA = RGBColor(0x33, 0x33, 0x33)

prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)

LAYOUT_TITULO = prs.slide_layouts[0]
LAYOUT_TITULO_CONTEUDO = prs.slide_layouts[1]
LAYOUT_TITULO_APENAS = prs.slide_layouts[5]


def slide_titulo(titulo, subtitulo):
    slide = prs.slides.add_slide(LAYOUT_TITULO)
    slide.shapes.title.text = titulo
    slide.placeholders[1].text = subtitulo
    return slide


def slide_bullets(titulo, bullets, nivel0_negrito=False):
    slide = prs.slides.add_slide(LAYOUT_TITULO_CONTEUDO)
    slide.shapes.title.text = titulo
    corpo = slide.placeholders[1].text_frame
    corpo.clear()
    for i, (texto, nivel) in enumerate(bullets):
        p = corpo.paragraphs[0] if i == 0 else corpo.add_paragraph()
        p.text = texto
        p.level = nivel
    return slide


def slide_codigo(titulo, codigo):
    slide = prs.slides.add_slide(LAYOUT_TITULO_APENAS)
    slide.shapes.title.text = titulo
    box = slide.shapes.add_textbox(Inches(0.6), Inches(1.4), Inches(12.0), Inches(5.6))
    tf = box.text_frame
    tf.word_wrap = True
    linhas = codigo.strip("\n").split("\n")
    for i, linha in enumerate(linhas):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = linha if linha.strip() else " "
        for run in p.runs:
            run.font.name = "Consolas"
            run.font.size = Pt(16)
            run.font.color.rgb = CINZA
    return slide


def slide_tabela(titulo, cabecalho, linhas):
    slide = prs.slides.add_slide(LAYOUT_TITULO_APENAS)
    slide.shapes.title.text = titulo
    n_linhas = len(linhas) + 1
    n_colunas = len(cabecalho)
    largura = Inches(12.0)
    altura = Inches(0.6) * n_linhas
    tabela_shape = slide.shapes.add_table(
        n_linhas, n_colunas, Inches(0.6), Inches(1.5), largura, altura
    )
    tabela = tabela_shape.table

    for c, texto in enumerate(cabecalho):
        cell = tabela.cell(0, c)
        cell.text = texto
        for p in cell.text_frame.paragraphs:
            for run in p.runs:
                run.font.bold = True
                run.font.size = Pt(16)

    for r, linha in enumerate(linhas, start=1):
        for c, texto in enumerate(linha):
            cell = tabela.cell(r, c)
            cell.text = texto
            for p in cell.text_frame.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(16)
    return slide


# 1 - Capa
slide_titulo(
    "Tabela de Decisão",
    "Técnica de teste de caixa-preta aplicada em Python\n"
    "Atividade 03 — Aula 04: Técnicas de Teste Funcional (Caixa-Preta)",
)

# 2 - O que é
slide_bullets(
    "O que é uma Tabela de Decisão?",
    [
        ("Técnica de teste de caixa-preta usada quando o comportamento do sistema depende da COMBINAÇÃO de várias condições de negócio.", 0),
        ("Organiza condições de entrada e resultados esperados em uma matriz: linhas (ou colunas) representam regras de negócio testáveis.", 0),
        ("Cada regra da tabela vira, de forma direta e rastreável, um caso de teste.", 0),
    ],
)

# 3 - Por que usar
slide_bullets(
    "Por que usar Tabela de Decisão?",
    [
        ("Quando há múltiplas condições combinadas (booleanas/categóricas), o número de combinações cresce rapidamente — o problema da explosão combinatória visto na Aula 04.", 0),
        ("A técnica obriga o testador a enumerar combinações relevantes e identificar quais condições são irrelevantes (\"don't care\") para uma regra específica.", 0),
        ("Reduz casos de teste sem perder poder de detecção de defeitos.", 0),
        ("Garante rastreabilidade direta entre regra de negócio e caso de teste — essencial quando a especificação tem várias regras combinadas.", 0),
    ],
)

# 4 - Estrutura
slide_bullets(
    "Estrutura da Técnica",
    [
        ("Condições: variáveis de entrada relevantes para a decisão.", 0),
        ("Ex.: Cliente é VIP? Valor do pedido ≥ R$200? Cupom é válido?", 1),
        ("Regras: cada combinação relevante das condições.", 0),
        ("Ações/Resultados: o que o sistema deve produzir para aquela combinação.", 0),
        ("Valor \"—\" (don't care): indica que a condição é irrelevante para aquela regra específica.", 0),
    ],
)

# 5 - Exemplo de regra de negócio
slide_bullets(
    "Exemplo prático: desconto no checkout do MiniCommerce",
    [
        ("Cliente VIP recebe 20% de desconto se o pedido for ≥ R$200, senão 10%.", 0),
        ("Cliente não-VIP com cupom válido recebe 15% (pedido ≥ R$200) ou 5% (pedido < R$200).", 0),
        ("Cliente não-VIP sem cupom válido não recebe desconto.", 0),
        ("3 condições binárias → 8 combinações possíveis, mas o cupom é irrelevante quando o cliente é VIP.", 0),
    ],
)

# 6 - A tabela de decisão
slide_tabela(
    "A Tabela de Decisão",
    ["Regra", "Cliente VIP", "Valor ≥ R$200", "Cupom válido", "Desconto"],
    [
        ["R1", "Sim", "Sim", "—", "20%"],
        ["R2", "Sim", "Não", "—", "10%"],
        ["R3", "Não", "Sim", "Sim", "15%"],
        ["R4", "Não", "Sim", "Não", "0%"],
        ["R5", "Não", "Não", "Sim", "5%"],
        ["R6", "Não", "Não", "Não", "0%"],
    ],
)

# 7 - Implementação em Python
slide_codigo(
    "Implementação em Python",
    '''
def calcular_desconto(cliente_vip: bool, valor_pedido: float,
                       cupom_valido: bool) -> float:
    valor_alto = valor_pedido >= 200.0

    if cliente_vip:
        return 0.20 if valor_alto else 0.10

    if cupom_valido:
        return 0.15 if valor_alto else 0.05

    return 0.0
''',
)

# 8 - Testes derivados
slide_codigo(
    "Testes derivados da Tabela (pytest.parametrize)",
    '''
@pytest.mark.parametrize(
    "regra, vip, valor, cupom, desconto_esperado",
    [
        ("R1", True,  250.0, False, 0.20),
        ("R2", True,   80.0, False, 0.10),
        ("R3", False, 300.0, True,  0.15),
        ("R4", False, 300.0, False, 0.00),
        ("R5", False,  50.0, True,  0.05),
        ("R6", False,  50.0, False, 0.00),
    ],
)
def test_calcular_desconto(regra, vip, valor, cupom, desconto_esperado):
    assert calcular_desconto(vip, valor, cupom) == desconto_esperado
''',
)

# 9 - Execução
slide_bullets(
    "Execução dos testes",
    [
        ("Cada linha do parametrize corresponde a exatamente uma regra (coluna) da tabela de decisão.", 0),
        ("Resultado: 6 passed in 0.03s — as 6 regras de negócio validadas automaticamente.", 0),
        ("Se a especificação mudar (ex.: nova faixa de desconto), basta atualizar a tabela e os testes ficam sincronizados com a regra de negócio.", 0),
    ],
)

# 10 - Vantagens
slide_bullets(
    "Vantagens",
    [
        ("Cobertura sistemática de combinações de regras de negócio.", 0),
        ("Ajuda a detectar lacunas e contradições na especificação (ex.: combinação não prevista).", 0),
        ("Reduz ambiguidade na comunicação entre QA, desenvolvimento e área de negócio.", 0),
        ("Facilita rastreabilidade: cada teste cita a regra que ele valida.", 0),
    ],
)

# 11 - Limitações
slide_bullets(
    "Limitações",
    [
        ("Não trata bem variáveis contínuas — combine com Análise de Valor Limite para os números (ex.: R$199,99 vs R$200,00).", 0),
        ("Com muitas condições, a tabela ainda pode crescer bastante (mitigado com regras \"don't care\").", 0),
        ("Não substitui o Particionamento de Equivalência para definir as classes de valor de cada condição.", 0),
    ],
)

# 12 - Relação com outras técnicas / conclusão
slide_bullets(
    "Relação com as demais técnicas de caixa-preta",
    [
        ("Particionamento de equivalência: define as classes de valor de cada condição da tabela.", 0),
        ("Análise de valor limite: refina as fronteiras numéricas dentro de cada condição.", 0),
        ("Tabela de decisão: organiza a combinação lógica entre as condições e os resultados esperados.", 0),
        ("BDD (Given-When-Then): expressa cada regra da tabela como um cenário de comportamento legível por todos.", 0),
        ("Conclusão: as técnicas são complementares — juntas, reduzem a explosão combinatória sem perder cobertura.", 0),
    ],
)

prs.save("Apresentacao_Tabela_de_Decisao.pptx")
print("Apresentacao gerada com sucesso.")
