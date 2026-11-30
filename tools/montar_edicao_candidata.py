#!/usr/bin/env python3
"""Exporta a edição candidata e sua comparação em HTML autônomo."""
import argparse
import base64
import json
import re
from io import BytesIO
from pathlib import Path

from lxml import etree, html
from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
INDEX = (DOCS / "indice-auditoria-editorial.md").read_text(encoding="utf-8")
HISTORY = {
    int(number): ROOT / path
    for number, path in re.findall(r"^\| (\d{3}) \| \[[^\]]+\]\(\.\./([^\)]+)\)", INDEX, re.M)
}
BASE = json.loads((DOCS / "inventario-v40.json").read_text(encoding="utf-8"))["images"]

# Coordenadas relativas à prancha inteira: esquerda, topo, largura, altura.
PROLOGUE = [
    (3, "Ren termina o último projeto do dia", None),
    (155, "O site oficial mostra Eldoria por R$ 299,90", (.498, .460, .502, .177)),
    (155, "Ren decide baixar a versão alternativa da página com a caveira", (0, .643, 1, .165)),
    (17, "Download completo e instalação com arquivos ausentes", None),
    (11, "Ren coloca o visor", None),
    (1, "O jogo carrega e Ren entra em Eldoria", None),
    (8, "Ren vê Eldoria em perspectiva subjetiva", (.19, 0, .81, 1)),
    (13, "Sem ver as próprias mãos, Ren tenta chamar o vendedor", None),
    (2, "A cidade não percebe a presença de Ren", None),
    (4, "Falha de inicialização do avatar. Ambiente de recuperação disponível.", None),
    (113, "Ren levanta o visor no quarto", (.165, 0, .59, .239)),
    (16, "No mundo real, Ren reage à falta de um avatar", (0, 0, 1, .175)),
    (201, "Ren pede ajuda à sua IA habitual", (.654, .520, .346, .168)),
    (16, "Ren reage à resposta da IA habitual", (.779, .368, .221, .224)),
    (16, "Ren se pergunta se vai ficar sem jogar", (0, .790, .432, .210)),
    (167, "Ren põe o visor de novo", (.006, .359, .311, .115)),
    (189, "Ren volta a se conectar a Eldoria", (.51, .019, .166, .088)),
    (14, "No ambiente de recuperação, Ren seleciona o suporte", (0, 0, 1, .32)),
    (15, "A fada Lyra aparece e abre o editor de recuperação", None),
]
EPILOGUE = [
    (113, "Ren tira o visor no quarto, ao amanhecer", (0, 0, 1, .239)),
    (113, "Me mostra por onde começar. O resto eu tento.", (0, .701, 1, .299)),
]
COMPARISONS = [
    ("Prólogo · descoberta e download", [2], PROLOGUE[1:4], "A motivação do preço, a página com a caveira e a instalação passam a ocupar quadros distintos."),
    ("Prólogo · ponto de vista", [6], PROLOGUE[6:7], "O recorte retira a silhueta anterior a Kael e preserva a paisagem e a reação de Ren."),
    ("Prólogo · saída, IA, retorno e suporte", [9, 10], PROLOGUE[9:18], "O limite aparece na IA habitual. A reação, o visor e a conexão mostram a decisão de retornar antes de abrir o suporte."),
    ("Capítulo 1 · instanciação", [13], [(166, "Lyra explica o modelo e pede a execução", None)], "A chamada Personagem() fica visível antes da materialização já existente."),
    ("Capítulo 3 · confirmação em cena", [26, 27], [(54, "Dano efetivo e vida restante", None), (51, "O reteste vai de 5 a 0 HP", None), (49, "Recompensa e mistério", None)], "A correção no console tem consequência visível antes da recompensa."),
    ("Capítulo 5 · espada, empréstimo e carta", [34, 35, 36], [(78, "Referência", None), (81, "Empréstimo", None), (82, "Igualdade e identidade", None), (83, "Cinto, mochila e carta", None)], "O desgaste tem demonstração no console e a carta passa de um capítulo ao outro."),
    ("Capítulo 6 · lista da guilda", [], [(90, "Referências na lista", (0, .330, 1, .670))], "O recorte preserva a demonstração e evita o balão ambíguo de autorregistro."),
    ("Capítulo 7 · cura, mapa e Null", [40], [(94, "Falha na floresta", None), (95, "Reteste e pista", None)], "A cura a 100 HP e a assinatura na floresta voltam a aparecer depois do traceback existente."),
    ("Capítulo 8 · valor inválido e reparo", [42, 43], [(100, "Falha", None), (101, "Energia negativa", None), (99, "O quinto cristal", None)], "Distingue o resultado matemático permitido da regra de Eldoria e da ação física de Darius."),
    ("Capítulo 9 · do guardião à passagem", [44, 45], [(105, "Nomes e despertar", None), (103, "Guardião caído, cela e voz", None)], "O guardião do último quadro já desfaz a necessidade do retrato conceitual em outro estilo."),
    ("Capítulo 10 · Null e o resgate", [46, 47], [(110, "Null diante do portal", None), (109, "Os três registros", None), (115, "A abertura deve falhar se faltar um registro", None), (108, "Resgate", None)], "Os registros e a escolha de Ren antecedem a abertura. O retrato solto é substituído pela ação."),
    ("Capítulo 10 · amanhecer", [48], EPILOGUE, "Conserva a retirada do visor e a fala de Ren sem mostrar a fada como a IA habitual."),
]


def image_data(path, crop=None):
    if crop is None and path.is_relative_to(ROOT / "assets"):
        return "data:image/jpeg;base64," + base64.b64encode(path.read_bytes()).decode()
    with Image.open(path) as image:
        if crop:
            x, y, width, height = crop
            box = x, y, x + width, y + height
            pixels = tuple(round(value * size) for value, size in zip(box, image.size * 2))
            image = image.crop(pixels)
        image = image.convert("RGB")
        image.thumbnail((1350, 1800))
        output = BytesIO()
        image.save(output, "JPEG", quality=90, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(output.getvalue()).decode()


def illustration(path, label, crop=None, caption=False):
    figure = etree.Element("figure")
    etree.SubElement(
        figure, "img", src=image_data(path, crop), alt=label,
        loading="lazy", decoding="async", role="button", tabindex="0",
        attrib={"aria-label": f"Ampliar: {label}"},
    )
    if caption:
        etree.SubElement(figure, "figcaption").text = label
    return figure


def historical(number, label, crop=None, caption=False):
    return illustration(HISTORY[number], label, crop, caption)


def original(root, number):
    source = BASE[number - 1]["path"]
    return root.xpath(f'//figure[img[@src="{source}"]]')[0]


def text_start(root, tag, start):
    matches = [el for el in root.iter(tag) if el.text_content().startswith(start)]
    if len(matches) != 1:
        raise ValueError(f"Âncora ambígua ou ausente: {start}")
    return matches[0]


def rewrite(root, start, text):
    element = text_start(root, "p", start)
    for child in list(element):
        element.remove(child)
    element.text = text


def before(target, nodes):
    for node in nodes:
        target.addprevious(node)


def display(label, lines):
    panel = etree.Element("aside", {"class": "painel-eldoria", "aria-label": label})
    etree.SubElement(panel, "strong").text = label
    for line in lines:
        etree.SubElement(panel, "code").text = line
    return panel


DISPLAY_CSS = """
.painel-eldoria{margin:.8rem auto;max-width:48rem;padding:1rem;border:2px solid #9eb3bd;
border-radius:.65rem;background:#101b22;color:#f5fafc;box-shadow:inset 0 0 0 3px #263742}
.painel-eldoria strong,.painel-eldoria code{display:block}
.painel-eldoria code{white-space:pre-wrap;overflow-wrap:anywhere;margin-top:.45rem;
font-size:clamp(.93rem,2.7vw,1.1rem);color:inherit}
"""


def quota_panel():
    return display("IA habitual · Cota esgotada",
                   ["Não consigo analisar nem corrigir os arquivos agora.",
                    "A execução está indisponível até a cota renovar."])


def traceback_panel():
    return display("Terminal · Última linha do erro",
                   ["AttributeError: 'Personagem' object has no attribute 'vida_maxima'"])


def portal_panel():
    return display("Portal · Verificação final",
                   ["Luna — ativo", "Mira — ativo", "Theo — ativo",
                    "3 registros esperados · 3 ativos · sem duplicatas",
                    "Abertura autorizada"])


def second_strike():
    return historical(51, "Segundo golpe de Kael no javali", (0, .405, 1, .269))


def guardian_fight():
    source = ROOT / "edicao-candidata" / "guardiao.png"
    return [
        illustration(source, "Kael atinge o guardião ainda de pé", (0, 0, 1, .511)),
        display("Guardião · Primeiro golpe", ["55 → 20 HP · espada: 1 uso"]),
        illustration(source, "O segundo golpe desequilibra o guardião", (0, .521, 1, .479)),
        display("Guardião · Segundo golpe", ["20 → 0 HP · espada: 0 usos"]),
    ]



def assemble():
    root = html.fromstring((ROOT / "index.html").read_bytes().decode("utf-8"))
    chapters = [root.get_element_by_id(f"c{i}") for i in range(11)]
    c0, c1, c2, c3, _, c5, c6, c7, c8, c9, c10 = chapters
    root.find(".//title").text = "Eldoria — primeira temporada · candidata final"
    root.find(".//header//h1").text = "Eldoria · Primeira temporada"
    for index, chapter in enumerate(chapters):
        eyebrow = chapter.find("./div/span")
        eyebrow.text = "Prólogo" if index == 0 else f"Capítulo {index}"
        for item in chapter.xpath('.//details[contains(concat(" ", normalize-space(@class), " "), " editorial ")]'):
            item.getparent().remove(item)
        for label in chapter.xpath('.//span[@class="eyebrow"]'):
            text = label.text or ""
            if "diagrama concluído; arte narrativa pendente" in text:
                label.text = text.split(" · ", 1)[0]
            elif "Roteiro — arte pendente" in text or "Continuação da cena em roteiro" in text:
                label.getparent().remove(label)
    for item in c0.findall("./figure"):
        c0.remove(item)
    for item in PROLOGUE:
        if item[1] == "Ren reage à resposta da IA habitual":
            c0.find("./button").addprevious(quota_panel())
        c0.find("./button").addprevious(historical(*item))
    root.find(".//head").append(etree.Element("style"))
    root.find(".//head/style[last()]").text = DISPLAY_CSS + """
.models{grid-template-columns:repeat(2,minmax(0,1fr));overflow-wrap:anywhere}
.game-map{width:100%;min-width:0}
"""

    old = original(c1, 13)
    old.getparent().replace(old, historical(166, "Lyra mostra a classe e executa Personagem()"))
    rewrite(c1, "— Então não é uma cópia", "Kael e Darius são objetos distintos. O teste não compara os atributos.")

    rewrite(c2, "No portão, o guarda pede", "A pedra do portão não reconhece Kael. Ter um corpo ainda não basta para ser registrado.")

    before(original(c3, 25), [second_strike(), display("Javali · Segundo golpe", ["25 → 5 HP"])])
    retry = text_start(c3, "p", "Após corrigir o método")
    before(retry, [historical(51, "Antes do reteste: 5 HP", (0, .065, 1, .325)),
                   historical(51, "Após a correção: 0 HP", (0, .688, 1, .312))])
    retry.getparent().remove(retry)

    for base_number, history_number, label in [
        (34, 78, "Kael equipa a espada por referência"),
        (35, 81, "Darius devolve a mesma espada com um risco"),
        (36, 83, "O cinto vazio, a mochila e a carta da guilda"),
    ]:
        old = original(c5, base_number)
        if base_number == 36:
            text_start(c5, "h3", "O cinto vazio").addnext(historical(history_number, label))
            old.getparent().remove(old)
        else:
            old.getparent().replace(old, historical(history_number, label))
    title = text_start(c5, "h3", "Igual não significa o mesmo")
    title.addnext(historical(82, "Duas espadas com os mesmos atributos e identidades distintas"))
    rewrite(c5, "Uma carta desliza", "Uma carta com o selo partido da guilda chega à ferraria.")
    # A frase de Darius está na própria prancha recuperada.
    for start in ("— Ótimo. Agora falta", "Brom aponta para uma mochila"):
        paragraph = text_start(c5, "p", start)
        paragraph.getparent().remove(paragraph)

    title = text_start(c6, "h3", "Quem vem conosco?")
    title.addnext(historical(90, "Lyra explica por que a lista guarda referências", (0, .330, 1, .670)))
    repeated = text_start(c6, "p", "— Nem precisei roubar")
    repeated.getparent().remove(repeated)

    original(c7, 40).addnext(traceback_panel())
    title = text_start(c7, "h3", "Uma falha diferente")
    title.addnext(historical(95, "A poção restaura a vida e Darius encontra o mapa, antes de Null aparecer"))
    rewrite(c7, "Kael finalmente recupera", "Com a correção, a poção recupera 20 pontos e Kael chega a 100 HP. O mapa da mochila aponta para uma masmorra fora dos registros.")
    for start in ("Algo se move entre as árvores", "A fada fecha o editor"):
        paragraph = text_start(c7, "p", start)
        paragraph.getparent().remove(paragraph)

    title = text_start(c8, "h3", "Regras antes de cálculos")
    title.addnext(historical(101, "O cálculo 100 dividido por -1 produz energia negativa"))
    repeated = text_start(c8, "p", "— Agora o programa não reclama")
    repeated.getparent().remove(repeated)

    concept = original(c9, 45)
    concept.getparent().remove(concept)
    before(text_start(c9, "p", "O guardião tem 55"), guardian_fight())
    rewrite(c9, "Kael recupera seus 25", "Kael usa outra poção, com capacidade de cura de 50. Como está com 75 HP, recupera apenas 25. A tentativa de reutilizar o mesmo frasco consumido gera ValueError, que Ren trata sem alterar a vida.")
    title = text_start(c9, "h3", "O nome escondido")
    title.addnext(historical(103, "O guardião cai, a passagem leva a uma cela vazia e uma voz questiona o grupo"))
    rewrite(c9, "O guardião desaparece", "Com o guardião derrotado, Darius encontra uma passagem. Os nomes constam como removidos da equipe; ainda pode haver referências aos aventureiros em outro lugar.")
    repeated = text_start(c9, "p", "Do fundo da passagem")
    repeated.getparent().remove(repeated)

    frame = original(c10, 46)
    frame.getparent().replace(frame, historical(110, "Null confronta o grupo diante do portal"))
    title = text_start(c10, "h3", "O que realmente está faltando")
    title.addnext(historical(109, "Três registros bloqueados. Lyra oferece ajuda e Ren assume o trabalho."))
    title = text_start(c10, "h3", "O teste final")
    title.addnext(historical(115, "Ren decide que o portal deve falhar se faltar um registro"))
    for start in ("— Você não tem autorização", "Lyra recebe uma notificação", "Ren olha para os registros", "— E se algum registro", "— A abertura deve falhar"):
        paragraph = text_start(c10, "p", start)
        paragraph.getparent().remove(paragraph)
    original(c10, 47).addprevious(portal_panel())
    dawn = original(c10, 48)
    dawn.addprevious(historical(*EPILOGUE[0]))
    paragraph = text_start(c10, "p", "De volta ao quarto")
    rewrite(c10, "De volta ao quarto", "No quarto, Ren reabre um projeto web antigo e recorre à sua IA habitual.")
    paragraph.addnext(historical(*EPILOGUE[1]))
    dawn.getparent().remove(dawn)
    repeated = text_start(c10, "p", "— Me mostra por onde começar")
    repeated.getparent().remove(repeated)

    for item in root.xpath('//img[starts-with(@src,"assets/")]'):
        path = ROOT / item.get("src")
        item.set("src", image_data(path))
    return root


def comparison():
    root = html.fromstring('''<!doctype html><html lang="pt-BR"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Eldoria — comparação visual</title><style>
body{font-family:system-ui,sans-serif;line-height:1.55;background:#f6f0e5;color:#221b16;margin:auto;max-width:74rem;padding:1rem}
section{border-top:1px solid #af9d89;margin-top:1.5rem} .pair{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,21rem),1fr));gap:1rem}
figure{margin:0 0 1rem}figure img{display:block;width:100%;height:auto}figcaption{margin-top:.25rem;font-size:.9rem}
</style><header><h1>Eldoria — comparação visual</h1><p>V40 e edição candidata</p></header><main></main></html>''')
    main = root.find(".//main")
    for title, old, new, note in COMPARISONS:
        section = etree.SubElement(main, "section")
        etree.SubElement(section, "h2").text = title
        etree.SubElement(section, "p").text = note
        pair = etree.SubElement(section, "div", {"class": "pair"})
        left = etree.SubElement(pair, "div")
        right = etree.SubElement(pair, "div")
        etree.SubElement(left, "h3").text = "V40"
        etree.SubElement(right, "h3").text = "Edição candidata"
        if not old:
            etree.SubElement(left, "p").text = "A cena é apresentada em texto no leitor V40."
        for number in old:
            record = BASE[number - 1]
            left.append(illustration(ROOT / record["path"], record["alt"], caption=True))
        for number, label, crop in new:
            right.append(historical(number, f"{number:03} · {label}", crop, caption=True))
    for title, earlier, current in [
        ("Prólogo · limite da IA habitual", [historical(16, "Aviso anterior", (0,.366,1,.229))], [quota_panel(), historical(*PROLOGUE[13])]),
        ("Capítulo 3 · segundo golpe", [display("Console anterior", ["kael.atacar(javali)", "5 HP"])], [second_strike(), display("Javali · Segundo golpe", ["25 → 5 HP"])]),
        ("Capítulo 7 · traceback", [historical(94, "Terminal anterior")], [historical(94, "Terminal preservado"), traceback_panel()]),
        ("Capítulo 9 · guardião", [display("Passagem anterior em prosa", ["O primeiro ataque retira 35, o segundo retira apenas os 20 restantes."])], guardian_fight()),
        ("Capítulo 10 · validação", [historical(109, "Registros inicialmente inacessíveis")], [portal_panel(), historical(108, "A abertura e o resgate")]),
    ]:
        section = etree.SubElement(main, "section")
        etree.SubElement(section, "h2").text = title
        pair = etree.SubElement(section, "div", {"class": "pair"})
        for label, nodes in (("Candidata anterior", earlier), ("Candidata revisada", current)):
            column = etree.SubElement(pair, "div")
            etree.SubElement(column, "h3").text = label
            column.extend(nodes)
    root.find(".//style").text += DISPLAY_CSS
    # Esta página usa ampliação nativa do navegador, sem os controles do leitor.
    for item in main.iter("img"):
        for attr in ("role", "tabindex", "aria-label"):
            del item.attrib[attr]
    return root


def save(document, path):
    path.write_bytes(etree.tostring(document, encoding="utf-8", method="html", doctype="<!doctype html>"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destino", type=Path)
    args = parser.parse_args()
    args.destino.mkdir(parents=True, exist_ok=True)
    save(assemble(), args.destino / "Eldoria-manga-candidato.html")
    save(comparison(), args.destino / "Eldoria-comparacao-visual.html")


if __name__ == "__main__":
    main()
