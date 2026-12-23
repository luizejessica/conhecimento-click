"""Gera o Manual de Perguntas e Respostas webPosto em PDF a partir do espaço webPosto do Confluence.

Uso:
  python3 scripts/manual_qa_pdf.py PASTA_COM_PAGINAS
    PASTA_COM_PAGINAS: arquivos p_*.json baixados da API do Confluence
    (GET /wiki/rest/api/content?spaceKey=webPosto&type=page&limit=100&start=N&expand=body.view,ancestors)
  Saída: guia/manual-perguntas-respostas-webposto.pdf (arquivo único)
         guia/manual-por-modulo/NN-modulo.pdf (um arquivo por módulo)
  Com --texto: base-ia/*.json, *.csv e *.md (texto puro, para importar em bases de conhecimento de IA)

Cada página vira uma pergunta principal (a partir do título) e perguntas extras a partir das seções
(Visão geral, Filtros, Colunas, Passo a passo...). Notas de atualização e seções internas são ignoradas.
"""
import glob
import json
import os
import re
import sys
from xml.sax.saxutils import escape

from bs4 import BeautifulSoup, NavigableString, Tag
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, CondPageBreak, Frame, KeepTogether, NextPageTemplate,
                                PageBreak, PageTemplate, Paragraph, Spacer)
from reportlab.platypus.tableofcontents import TableOfContents

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = f"{ROOT}/guia/manual-perguntas-respostas-webposto.pdf"
OUT_DIR = f"{ROOT}/guia/manual-por-modulo"
BASE = "https://qualityautomacao.atlassian.net/wiki"

NAVY = colors.HexColor("#000B3D")
NAVY2 = colors.HexColor("#001350")
RED = colors.HexColor("#E30A0A")
GREY = colors.HexColor("#5A6382")
LIGHT = colors.HexColor("#EEF1F8")

W, H = A4
M = 18 * mm

MAX_WORDS = 280        # palavras por resposta
MAX_PARA_WORDS = 140   # palavras por parágrafo
MAX_SECTIONS = 7       # perguntas extras por página
MAX_ROWS = 25          # linhas de tabela por resposta

SKIP_HEADINGS = ("apoio visual", "links de referência", "checklist de revisão", "melhoria técnica", "melhorias",
                 "correções", "incidentes", "índice", "sumário", "conteúdo", "nesta página", "vídeo", "video")
SKIP_ANCESTORS = ("notas de atualização", "release notes", "notas de versão")

# ---------------------------------------------------------------- texto

CHARMAP = {"→": ">", "⇒": ">", "➜": ">", "➡": ">", "←": "<", "≥": ">=", "≤": "<=", "✔": "", "✓": "",
           "\u00a0": " ", "\u200b": "", "\ufe0f": ""}


def clean(s, strip=True):
    s = "".join(CHARMAP.get(ch, ch) for ch in s)
    # Helvetica (WinAnsi): descarta emojis e símbolos fora do Latin-1, mantendo a pontuação tipográfica comum
    keep = "–—“”‘’…•€"
    s = "".join(ch for ch in s if ord(ch) < 256 or ch in keep)
    s = re.sub(r"\s+", " ", s)
    return s.strip() if strip else s


def inline(node):
    """HTML inline -> marcação do reportlab (negrito e código)."""
    out = []
    for ch in node.children:
        if isinstance(ch, NavigableString):
            out.append(escape(clean(str(ch), strip=False)))
        elif isinstance(ch, Tag):
            if ch.name in ("ul", "ol", "table", "img", "script", "style"):
                continue
            if ch.name == "br":
                out.append(" ")
                continue
            inner = inline(ch)
            if not inner.strip():
                continue
            if ch.name in ("strong", "b"):
                out.append(f" <b>{inner.strip()}</b> ")
            elif ch.name == "code":
                out.append(f'<font name="Courier">{inner.strip()}</font> ')
            else:
                out.append(inner)
    txt = re.sub(r"\s+", " ", "".join(out))
    txt = re.sub(r"\s+([,.;:!?)])", r"\1", txt)
    return txt.replace("</b> <b>", " ").strip()


def plain(markup):
    return re.sub(r"<[^>]+>", "", markup).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")


def blocks(html):
    """Lista de blocos: ('h', nível, texto) | ('p', texto) | ('li', texto, ordenada, prof.) | ('row', [células], cab)."""
    soup = BeautifulSoup(html, "html.parser")
    res = []

    def walk(n, depth=0):
        for ch in n.children:
            if isinstance(ch, NavigableString):
                t = clean(str(ch))
                if len(t) > 2:
                    res.append(("p", escape(t)))
                continue
            if not isinstance(ch, Tag) or ch.name in ("script", "style", "img"):
                continue
            cls = " ".join(ch.get("class", []))
            if "toc-macro" in cls or "expand-control" in cls:
                continue
            if ch.name in ("h1", "h2", "h3", "h4", "h5", "h6"):
                t = plain(inline(ch))
                if t:
                    res.append(("h", int(ch.name[1]), t))
            elif ch.name == "p":
                t = inline(ch)
                if plain(t).strip():
                    res.append(("p", t))
                walk_lists(ch, depth)
            elif ch.name in ("ul", "ol"):
                for li in ch.find_all("li", recursive=False):
                    t = inline(li)
                    if not plain(t).strip():
                        # conteúdo do item dentro de <p>
                        t = " ".join(inline(p) for p in li.find_all("p", recursive=False))
                    if plain(t).strip():
                        res.append(("li", t, ch.name == "ol", depth))
                    for sub in li.find_all(["ul", "ol"], recursive=False):
                        walk(BeautifulSoup(str(sub), "html.parser"), depth + 1)
            elif ch.name == "table":
                for tr in ch.find_all("tr"):
                    cells = [inline(td) or " ".join(inline(p) for p in td.find_all("p")) for td in tr.find_all(["td", "th"], recursive=False)]
                    head = bool(tr.find("th")) and not tr.find("td")
                    if any(plain(c).strip() for c in cells):
                        res.append(("row", cells, head))
            else:
                walk(ch, depth)

    def walk_lists(p, depth):
        for sub in p.find_all(["ul", "ol"], recursive=False):
            walk(BeautifulSoup(str(sub), "html.parser"), depth)

    walk(soup)
    return res


def words(markup):
    return len(plain(markup).split())


def cut_words(markup, n):
    """Corta um parágrafo em ~n palavras, sem quebrar a marcação (remove o negrito se cortar)."""
    if words(markup) <= n:
        return markup
    t = escape(" ".join(plain(markup).split()[:n]))
    return t.rstrip(",;:") + "…"


# ---------------------------------------------------------------- perguntas

def norm_heading(h):
    h = clean(h)
    h = re.sub(r"^\s*\d+(\.\d+)*[.)]?\s*", "", h)   # "3. Guia rápido" -> "Guia rápido"
    return h.strip(" :-–—")


def subject(title):
    s = re.sub(r"\s*\((relatório|retaguarda|wp pdv|pdv|contábil|configurações contábeis|filial|mobile|tef|pay)\)\s*",
               " ", title, flags=re.I)
    return clean(s).strip(" .")


def lower_first(s):
    return s[:1].lower() + s[1:] if s[:2] != s[:2].upper() else s


def question_for_page(title, path):
    t = clean(title).strip(" .")
    s = subject(t)
    tl = t.lower()
    pl = " ".join(path).lower()
    if re.match(r"^(como|o que|qual|quais|quando|onde|por que|porque|posso|é possível)\b", tl):
        return t if t.endswith("?") else t + "?"
    if re.search(r"\b(erro|rejeição|falha|problema|não (abre|conecta|imprime|aparece|emite))\b", tl):
        return f"Como resolver «{s}»?"
    if "relatório" in tl or "relatórios" in pl and not tl.startswith("relatórios"):
        return f"O que mostra o relatório «{s}» e como gerá-lo?"
    if "integra" in pl or "integração" in tl:
        return f"Como funciona a integração «{s}» com o webPosto?"
    if tl.startswith("cadastro"):
        return f"Como fazer o {lower_first(s)}?"
    if tl.startswith(("instalação", "configuração", "implantação", "conciliação", "importação", "exportação",
                      "geração", "emissão", "consulta", "transferência", "migração")):
        return f"Como fazer a {lower_first(s)}?"
    if tl.startswith(("configurar", "instalar", "gerar", "emitir", "consultar", "cadastrar", "cancelar", "liberar",
                      "desbloquear", "ativar", "alterar", "incluir", "excluir", "importar", "exportar", "acessar")):
        return f"Como {lower_first(s)}?"
    if tl.startswith("bi ") or tl.startswith("bi-"):
        return f"O que mostra o painel «{s}»?"
    return f"O que é «{s}» e como funciona?"


SECTION_Q = [
    (("visão geral", "conceito", "introdução", "sobre", "descrição", "o que é", "definição"), "O que é «{s}»?"),
    (("finalidade", "objetivo", "para que serve"), "Para que serve «{s}»?"),
    (("benefícios", "vantagens"), "Quais são os benefícios de «{s}»?"),
    (("filtros", "filtro"), "Quais filtros posso usar em «{s}»?"),
    (("parâmetros de consulta", "parâmetros"), "Quais parâmetros são usados em «{s}»?"),
    (("colunas",), "O que significa cada coluna de «{s}»?"),
    (("campos", "descrição dos campos"), "Quais são os campos de «{s}» e como preenchê-los?"),
    (("caminho de acesso", "acesso", "como acessar", "onde encontrar", "localização"), "Como acessar «{s}»?"),
    (("guia rápido", "resumo rápido"), "Qual é o resumo rápido para usar «{s}»?"),
    (("passo a passo", "como gerar", "como usar", "como utilizar", "como fazer", "procedimento", "utilização"),
     "Qual é o passo a passo de «{s}»?"),
    (("pré-requisitos", "requisitos", "pré requisitos"), "Quais são os pré-requisitos de «{s}»?"),
    (("permissões", "permissão"), "Quais permissões são necessárias para «{s}»?"),
    (("configurações", "configuração", "parametrização", "configurar"), "Como configurar «{s}»?"),
    (("cuidados", "observações", "observação", "importante", "atenção", "validações", "dicas"),
     "Que cuidados devo ter com «{s}»?"),
    (("exemplos práticos", "exemplos", "exemplo"), "Quais são exemplos práticos de «{s}»?"),
    (("fonte dos dados", "origem dos dados"), "De onde vêm os dados de «{s}»?"),
    (("legenda", "legendas"), "O que significa cada campo de «{s}»?"),
    (("regras",), "Quais são as regras de «{s}»?"),
    (("problema", "sintoma"), "Qual problema pode acontecer em «{s}»?"),
    (("solução", "correção esperada", "como resolver"), "Como resolver o problema em «{s}»?"),
]


def question_for_section(h, s):
    hl = h.lower()
    if hl.endswith("?"):
        return h
    for keys, tpl in SECTION_Q:
        for k in keys:
            if hl == k or hl.startswith(k + " ") or hl.startswith(k + ",") or (len(k) > 8 and k in hl):
                return tpl.format(s=s)
    if re.match(r"^(como|o que|qual|quais|quando|onde|por que)\b", hl):
        return h + "?"
    return f"Como funciona «{h}» em «{s}»?"


# ---------------------------------------------------------------- montagem

def answer_markup(blks):
    """Blocos -> lista de (estilo, markup) limitada a MAX_WORDS."""
    out, total, rows_in_table, header = [], 0, 0, None
    for b in blks:
        if total >= MAX_WORDS:
            out.append(("more", "… (resposta resumida: consulte a página completa na base de conhecimento)"))
            break
        kind = b[0]
        if kind == "p":
            m = cut_words(b[1], MAX_PARA_WORDS)
            out.append(("p", m)); total += words(m); header = None
        elif kind == "li":
            m = cut_words(b[1], MAX_PARA_WORDS)
            out.append((("ol" if b[2] else "ul", min(b[3], 2)), m)); total += words(m); header = None
        elif kind == "h":  # subtítulo (h4+) dentro da resposta
            out.append(("sub", escape(b[2]))); header = None
        elif kind == "row":
            cells = [c for c in b[1]]
            if b[2]:
                header = [plain(c) for c in cells]; rows_in_table = 0
                continue
            rows_in_table += 1
            if rows_in_table > MAX_ROWS:
                continue
            vals = [c for c in cells if plain(c).strip()]
            if not vals:
                continue
            if len(cells) >= 2 and plain(cells[0]).strip():
                first = f"<b>{plain(cells[0]).strip()}</b>"
                rest = []
                for i, c in enumerate(cells[1:], 1):
                    if plain(c).strip():
                        lab = header[i] if header and i < len(header) and len(header) > 2 else ""
                        rest.append((f"{escape(lab)}: " if lab else "") + cut_words(c, 60))
                m = first + (": " + "; ".join(rest) if rest else "")
            else:
                m = "; ".join(cut_words(c, 60) for c in vals)
            out.append((("ul", 0), m)); total += words(m)
    return out


def page_qas(page, path):
    title = page["title"]
    s = subject(title)
    blks = blocks(page["body"]["view"]["value"])
    # divide em seções pelos títulos h1-h3
    sections, cur_head, cur = [], None, []
    for b in blks:
        if b[0] == "h" and b[1] <= 3:
            nh = norm_heading(b[2])
            if nh in ("", ) or not re.search(r"[A-Za-zÀ-ú]", nh):   # títulos só com emoji: mantém na seção atual
                continue
            sections.append((cur_head, cur)); cur_head, cur = nh, []
        else:
            cur.append(b)
    sections.append((cur_head, cur))

    def useful(bl):
        return sum(words(x[1]) if x[0] in ("p", "li") else len(x[1]) * 3 if x[0] == "row" else 0 for x in bl) >= 8

    qas = []
    intro = sections[0][1]
    rest = [(h, bl) for h, bl in sections[1:] if h and not any(k in h.lower() for k in SKIP_HEADINGS)]
    if not useful(intro) and rest:
        # sem introdução: a primeira seção útil responde a pergunta principal
        for i, (h, bl) in enumerate(rest):
            if useful(bl):
                intro = bl; rest = rest[:i] + rest[i + 1:]
                break
    main_q = question_for_page(title, path)
    if useful(intro):
        qas.append((main_q, answer_markup(intro)))
    seen = {main_q}
    for h, bl in rest:
        if len(qas) > MAX_SECTIONS or not useful(bl):
            continue
        q = question_for_section(h, s)
        if q in seen:
            q = f"{q[:-1]} ({h})?"
        if q in seen:
            continue
        seen.add(q)
        qas.append((q, answer_markup(bl)))
    return qas


def load(folder):
    pages = []
    for f in sorted(glob.glob(os.path.join(folder, "p_*.json"))):
        pages += json.load(open(f, encoding="utf-8"))["results"]
    by_id = {p["id"]: p for p in pages}
    kids = {}
    for p in pages:
        parent = p["ancestors"][-1]["id"] if p["ancestors"] else None
        kids.setdefault(parent, []).append(p)
    for v in kids.values():
        v.sort(key=lambda p: (p.get("extensions", {}).get("position") or 0, p["title"]))
    ordered = []

    def dfs(pid):
        for p in kids.get(pid, []):
            ordered.append(p)
            dfs(p["id"])
    roots = [p for p in pages if not p["ancestors"] or p["ancestors"][-1]["id"] not in by_id]
    for r in sorted(roots, key=lambda p: p.get("extensions", {}).get("position") or 0):
        ordered.append(r); dfs(r["id"])
    return ordered


# ---------------------------------------------------------------- PDF

S = {
    "h1": ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=20, leading=24, textColor=NAVY, spaceAfter=6),
    "h1i": ParagraphStyle("h1i", fontName="Helvetica-Bold", fontSize=20, leading=24, textColor=NAVY, spaceAfter=6),
    "h2": ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=13.5, leading=17, textColor=NAVY,
                         spaceBefore=12, spaceAfter=6),
    "pt": ParagraphStyle("pt", fontName="Helvetica-Bold", fontSize=9, leading=12, textColor=GREY, spaceBefore=8,
                         spaceAfter=2),
    "q": ParagraphStyle("q", fontName="Helvetica-Bold", fontSize=10.5, leading=14.5, textColor=NAVY,
                        spaceBefore=7, spaceAfter=3, leftIndent=0),
    "p": ParagraphStyle("p", fontName="Helvetica", fontSize=9.5, leading=13.5, spaceAfter=3, leftIndent=10),
    "sub": ParagraphStyle("sub", fontName="Helvetica-Bold", fontSize=9.5, leading=13.5, spaceAfter=2, leftIndent=10),
    "more": ParagraphStyle("more", fontName="Helvetica-Oblique", fontSize=8.5, leading=12, textColor=GREY,
                           leftIndent=10, spaceAfter=3),
    "src": ParagraphStyle("src", fontName="Helvetica", fontSize=7.5, leading=10, textColor=GREY, leftIndent=10,
                          spaceAfter=4),
    "lead": ParagraphStyle("lead", fontName="Helvetica", fontSize=10.5, leading=15, textColor=GREY, spaceAfter=8),
    "body": ParagraphStyle("body", fontName="Helvetica", fontSize=10, leading=14.5, spaceAfter=5),
    "toc1": ParagraphStyle("toc1", fontName="Helvetica-Bold", fontSize=10.5, leading=17),
    "toc2": ParagraphStyle("toc2", fontName="Helvetica", fontSize=9, leading=13, leftIndent=14),
}


def li_style(kind, depth):
    return ParagraphStyle(f"li{kind}{depth}", parent=S["p"], leftIndent=22 + 12 * depth, bulletIndent=12 + 12 * depth,
                          spaceAfter=1.5)


class Doc(BaseDocTemplate):
    def afterFlowable(self, f):
        if isinstance(f, Paragraph) and f.style.name in ("h1", "h2"):
            lvl = 0 if f.style.name == "h1" else 1
            txt = f.getPlainText()
            key = f"k{id(f)}"
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(txt, key, lvl, closed=lvl == 0)
            self.notify("TOCEntry", (lvl, txt, self.page, key))


def cover(c, d):
    c.saveState()
    c.setFillColor(NAVY); c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(NAVY2); c.rect(0, 0, W, H * 0.38, stroke=0, fill=1)
    c.setFont("Helvetica-Bold", 64)
    c.setFillColor(RED); c.drawString(M, H - 70 * mm, "W")
    c.setFillColor(colors.white); c.drawString(M + c.stringWidth("W", "Helvetica-Bold", 64), H - 70 * mm, "P")
    c.setFont("Helvetica-Bold", 30); c.drawString(M, H - 100 * mm, "Manual de Perguntas")
    c.drawString(M, H - 113 * mm, "e Respostas webPosto")
    c.setFont("Helvetica", 13); c.setFillColor(colors.HexColor("#C9D1EA"))
    c.drawString(M, H - 128 * mm, d._sub)
    c.setFont("Helvetica", 11); c.setFillColor(colors.white)
    c.drawString(M, H * 0.38 - 20 * mm, f"{d._stats[0]} perguntas e respostas organizadas por assunto")
    c.drawString(M, H * 0.38 - 28 * mm, "Conteúdo baseado na base de conhecimento oficial do webPosto")
    c.restoreState()


def page_deco(c, d):
    c.saveState()
    c.setFillColor(NAVY); c.rect(0, H - 9 * mm, W, 9 * mm, stroke=0, fill=1)
    c.setFillColor(colors.white); c.setFont("Helvetica-Bold", 8.5)
    c.drawString(M, H - 6 * mm, d._head)
    c.setFillColor(GREY); c.setFont("Helvetica", 8)
    c.drawRightString(W - M, 9 * mm, f"Página {d.page}")
    c.restoreState()


def collect(folder):
    """Agrupa as perguntas por módulo: [(módulo, [(seção, página, qas), ...]), ...]"""
    mods = []
    for p in load(folder):
        path = [a["title"] for a in p["ancestors"][1:]]
        if any(any(k in x.lower() for k in SKIP_ANCESTORS) for x in path + [p["title"]]):
            continue
        if re.match(r"^(webpostopay|webposto|wp \w+)?\s*v?\d+(\.\d+){1,3}\b", p["title"].lower()):
            continue   # páginas de versão
        if not p["ancestors"]:
            continue   # página inicial do espaço
        qas = page_qas(p, path)
        if not qas:
            continue
        mod = clean(path[0]) if path else clean(p["title"])
        sec = clean(path[1]) if len(path) > 1 else None
        if not mods or mods[-1][0] != mod:
            mods.append((mod, []))
        mods[-1][1].append((sec, p, qas))
    return mods


def render(mods, out, subtitle, head):
    story_body, nq = [], 0
    for mod, items in mods:
        story_body += [PageBreak(), Paragraph(escape(mod), S["h1"]),
                       Paragraph("Perguntas e respostas deste módulo.", S["lead"])]
        cur_sec = None
        for sec, p, qas in items:
            if sec and sec != cur_sec:
                story_body += [CondPageBreak(40 * mm), Paragraph(escape(sec), S["h2"])]
                cur_sec = sec
            story_body.append(Paragraph(escape(clean(p["title"])), S["pt"]))
            for q, ans in qas:
                nq += 1
                qp = Paragraph(f'<font color="#E30A0A">P{nq}.</font> {escape(q)}', S["q"])
                parts, n_ol = [], {}
                for st, m in ans:
                    if isinstance(st, tuple):
                        kind, depth = st
                        if kind == "ol":
                            n_ol[depth] = n_ol.get(depth, 0) + 1
                            bullet = f"{n_ol[depth]}."
                        else:
                            bullet = "•" if depth == 0 else "–"
                        parts.append(Paragraph(m, li_style(kind, depth), bulletText=bullet))
                    else:
                        n_ol = {}
                        parts.append(Paragraph(m, S[st]))
                # mantém a pergunta junto com o início da resposta
                story_body.append(KeepTogether([qp] + parts[:2]))
                story_body += parts[2:]
            url = BASE + p["_links"]["webui"] if p.get("_links", {}).get("webui") else ""
            if url:
                story_body.append(Paragraph(f'Fonte: <link href="{escape(url)}">{escape(clean(p["title"]))}</link>',
                                            S["src"]))

    os.makedirs(os.path.dirname(out), exist_ok=True)
    doc = Doc(out, pagesize=A4, leftMargin=M, rightMargin=M, topMargin=16 * mm, bottomMargin=16 * mm,
              title=head, author="Click Sistemas")
    doc._stats, doc._sub, doc._head = (nq,), subtitle, head
    fr = Frame(M, 16 * mm, W - 2 * M, H - 32 * mm, id="f")
    doc.addPageTemplates([PageTemplate("cover", [Frame(0, 0, W, H)], onPage=cover),
                          PageTemplate("body", [fr], onPage=page_deco)])
    toc = TableOfContents(levelStyles=[S["toc1"], S["toc2"]], dotsMinLevel=0)
    names = ", ".join(m for m, _ in mods[:4]) + (" e outros" if len(mods) > 4 else "")
    intro = [
        NextPageTemplate("body"), PageBreak(),
        Paragraph("Como usar este manual", S["h1i"]),
        Paragraph("Este manual reúne, em formato de perguntas e respostas, o conteúdo da base de conhecimento do "
                  f"webPosto. As perguntas estão organizadas por módulo ({escape(names)}) e, dentro de cada módulo, "
                  "por assunto.", S["body"]),
        Paragraph("<b>Para encontrar uma resposta:</b> use o sumário a seguir, os marcadores do leitor de PDF ou a "
                  "busca (Ctrl+F) com uma palavra-chave, como <i>NFC-e</i>, <i>LMC</i>, <i>caixa</i> ou "
                  "<i>sangria</i>.", S["body"]),
        Paragraph("<b>Respostas resumidas:</b> algumas respostas foram resumidas e as telas (imagens) não foram "
                  "incluídas. Ao final de cada assunto há o link da página completa.", S["body"]),
        Paragraph("<b>Não encontrou?</b> Fale com o suporte da Click Sistemas.", S["body"]),
        PageBreak(), Paragraph("Sumário", S["h1i"]), toc,
    ]
    doc.multiBuild(intro + story_body)
    return nq


def slug(s):
    import unicodedata
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


# ---------------------------------------------------------------- exportação para importar em bases de IA

def answer_text(ans):
    lines, n_ol = [], {}
    for st, m in ans:
        t = plain(m).strip()
        if isinstance(st, tuple):
            kind, depth = st
            if kind == "ol":
                n_ol[depth] = n_ol.get(depth, 0) + 1
                lines.append("  " * depth + f"{n_ol[depth]}. {t}")
            else:
                lines.append("  " * depth + f"- {t}")
        else:
            n_ol = {}
            if st == "more":
                continue
            lines.append(t)
    return "\n".join(lines).strip()


def export_text(mods, folder):
    """Gera JSON, CSV e Markdown (texto puro) com todas as perguntas, no total e por módulo."""
    import csv
    os.makedirs(folder, exist_ok=True)

    def rows(ms):
        out = []
        for mod, items in ms:
            for sec, p, qas in items:
                for q, ans in qas:
                    out.append({"modulo": mod, "assunto": sec or "", "pagina": clean(p["title"]),
                                "pergunta": q, "resposta": answer_text(ans)})
        return out

    def write(ms, base, title):
        rs = rows(ms)
        with open(f"{base}.json", "w", encoding="utf-8") as f:
            json.dump(rs, f, ensure_ascii=False, indent=1)
        with open(f"{base}.csv", "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rs[0]), delimiter=";")
            w.writeheader(); w.writerows(rs)
        with open(f"{base}.md", "w", encoding="utf-8") as f:
            f.write(f"# {title}\n\n")
            cur = (None, None)
            for r in rs:
                if (r["modulo"], r["assunto"]) != cur:
                    cur = (r["modulo"], r["assunto"])
                    f.write(f"\n## {r['modulo']}" + (f" > {r['assunto']}" if r["assunto"] else "") + "\n\n")
                f.write(f"### {r['pergunta']}\n\n{r['resposta']}\n\n")
        return len(rs)

    n = write(mods, f"{folder}/webposto-perguntas-respostas", "webPosto - Perguntas e Respostas")
    print(f"{folder}: {n} perguntas (arquivo completo)")
    for mod, items in mods:
        k = write([(mod, items)], f"{folder}/{slug(mod)}", f"webPosto - {mod} - Perguntas e Respostas")
        print(f"  {slug(mod)}: {k}")


MIN_QUESTIONS = 40   # módulos menores que isso vão juntos em "Outros módulos"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    mods = collect(sys.argv[1])
    if "--texto" in sys.argv:
        export_text(mods, f"{ROOT}/base-ia")
        sys.exit()
    # 1) arquivo único
    n = render(mods, OUT, "Retaguarda, PDV, Pay, BI, Mobile e demais módulos",
               "Manual de Perguntas e Respostas webPosto")
    print(f"{OUT}: {n} perguntas")
    # 2) um arquivo por módulo
    big = [m for m in mods if sum(len(q) for _, _, q in m[1]) >= MIN_QUESTIONS]
    small = [m for m in mods if m not in big]
    groups = [([m], m[0]) for m in big] + ([(small, "Outros módulos")] if small else [])
    for i, (ms, name) in enumerate(groups, 1):
        out = f"{OUT_DIR}/{i:02d}-{slug(name)}.pdf"
        sub = name if len(ms) == 1 else ", ".join(m for m, _ in ms)[:70] + ("…" if len(", ".join(m for m, _ in ms)) > 70 else "")
        n = render(ms, out, sub, f"Perguntas e Respostas webPosto - {name}")
        print(f"{out}: {n} perguntas")
