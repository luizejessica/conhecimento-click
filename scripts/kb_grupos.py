"""Agrupa base-ia/webposto-perguntas-respostas.json em bases de conhecimento de tamanho prático.

Uso: python3 scripts/kb_grupos.py  ->  base-ia/importacao-mongo.json (31 bases) e importacao-mongo-unica.json (1 base)
Respostas que são só índice de subpáginas são removidas.\nRegras: módulos com mais de 150 perguntas viram uma base por assunto (assuntos com menos de 20
perguntas vão para "<módulo> - Geral"); módulos com menos de 20 perguntas vão juntos em "Outros módulos".
"""
import collections
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC = f"{ROOT}/base-ia/webposto-perguntas-respostas.json"
OUT = f"{ROOT}/base-ia/importacao-mongo.json"
BIG, SMALL = 150, 20

def so_indice(resp):
    """Resposta que é só a lista de subpáginas (índice): não ajuda a IA."""
    ls = [l.strip().lstrip("-0123456789. ").strip() for l in resp.splitlines() if l.strip()]
    if len(ls) < 4:
        return False
    curtas = [l for l in ls if len(l.split()) <= 12 and not l.endswith((".", ":", ";", "!", "?"))]
    return len(curtas) >= 0.85 * len(ls)


rows = [r for r in json.load(open(SRC, encoding="utf-8")) if not so_indice(r["resposta"])]
by_mod = collections.OrderedDict()
for r in rows:
    by_mod.setdefault(r["modulo"], []).append(r)

groups = collections.OrderedDict()
for mod, rs in by_mod.items():
    if len(rs) > BIG:
        by_sec = collections.OrderedDict()
        for r in rs:
            by_sec.setdefault(r["assunto"], []).append(r)
        for sec, srs in by_sec.items():
            key = f"{mod} - {sec}" if sec and len(srs) >= SMALL else f"{mod} - Geral"
            groups.setdefault(key, []).extend(srs)
    elif len(rs) < SMALL:
        groups.setdefault("Outros módulos", []).extend(rs)
    else:
        groups.setdefault(mod, []).extend(rs)

out = []
for name, rs in groups.items():
    mods = sorted({r["modulo"] for r in rs})
    out.append({
        "nome": f"webPosto - {name}"[:100],
        "descricao": f"Perguntas e respostas do manual webPosto ({', '.join(mods)}). {len(rs)} perguntas.",
        "faqs": [{"pergunta": r["pergunta"], "resposta": r["resposta"]} for r in rs],
    })
json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# versão com uma base só, com todas as perguntas
unica = [{"nome": "webPosto - Todas as perguntas e respostas",
          "descricao": f"Todas as perguntas e respostas do manual webPosto. {len(rows)} perguntas.",
          "faqs": [{"pergunta": r["pergunta"], "resposta": r["resposta"]} for r in rows]}]
json.dump(unica, open(OUT.replace(".json", "-unica.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for g in out:
    print(f"{len(g['faqs']):5}  {g['nome']}")
print(f"{len(out)} bases, {sum(len(g['faqs']) for g in out)} perguntas -> {OUT}")

# ---- pacotes: poucas bases maiores, para agentes que aceitam só uma base (respostas compactas)
PACOTES = [
    ("Pacote PDV", ["WP PDV - Geral", "WP PDV - Acessando e conhecendo o WP PDV",
                    "WP PDV - Instalação e Configuração (WP PDV)", "TEF", "WP Pay", "WP Restaurante", "WP Mobile",
                    "WP Android"]),
    ("Pacote Retaguarda", ["WP Retaguarda - Geral", "WP Retaguarda - Cadastros", "WP Retaguarda - Movimentos",
                           "WP Retaguarda - Financeiro", "WP Retaguarda - Utilitários"]),
    ("Pacote Fiscal, Contábil e Configurações", ["WP Retaguarda - Fiscal", "WP Retaguarda - Contábil",
                                  "WP Retaguarda - Configurações (Contábil)", "WP Retaguarda - TRR",
                                  "WP Retaguarda - Configurações (Retaguarda)", "WP Retaguarda - Administração"]),
    ("Pacote Relatórios", ["WP Retaguarda - Relatórios (Retaguarda)"]),
    ("Pacote Integrações", ["WP PDV - Integrações (WP PDV)", "WP Retaguarda - Integrações (Retaguarda)",
                            "APIs webPosto", "Parceiros", "Integração com a Mais Pagamentos"]),
    ("Pacote Outros módulos", ["Outros módulos", "WP cotações", "WP IA", "WP Oil", "WP Frota",
                               "BI (Business Intelligence)"]),
]
MAX_RESP_WORDS = 90


def compacta(resp, n=MAX_RESP_WORDS):
    out, total = [], 0
    for line in resp.splitlines():
        w = len(line.split())
        if total and total + w > n:
            out.append("(resumido)")
            break
        if not total and w > n:
            out.append(" ".join(line.split()[:n]) + "…")
            break
        out.append(line); total += w
    return "\n".join(out)


por_nome = {g["nome"].replace("webPosto - ", "", 1): g for g in out}
usados, pacotes = set(), []
for nome, partes in PACOTES:
    faqs = []
    for p in partes:
        if p in por_nome:
            usados.add(p)
            faqs += [{"pergunta": f["pergunta"], "resposta": compacta(f["resposta"])} for f in por_nome[p]["faqs"]]
    pacotes.append({"nome": f"webPosto - {nome}", "descricao": f"{', '.join(partes)}. {len(faqs)} perguntas.",
                    "faqs": faqs})
faltou = set(por_nome) - usados
assert not faltou, f"bases fora dos pacotes: {faltou}"
json.dump(pacotes, open(OUT.replace(".json", "-pacotes.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for g in pacotes:
    t = sum(len(f["pergunta"]) + len(f["resposta"]) for f in g["faqs"]) // 4
    print(f"pacote {len(g['faqs']):5} perguntas ~{t:6} tokens  {g['nome']}")
