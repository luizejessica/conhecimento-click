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
