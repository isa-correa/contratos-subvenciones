#!/usr/bin/env python3
"""Convierte un lote escrito en texto corto en tools/ajustes/zz-didactico-NN.json.

Formato de tools/didactico/NN.txt (una pregunta tras otra):
    @au-15-024
    r: Primer paso para razonar, en tono de amigo.
    r: Segundo paso.
    t: Truco: una regla para razonar o una mnemotecnia.
    t: Otro truco si hace falta.
r: = «Cómo se razona» (pasos numerados), t: = «Truco para el examen» (viñetas).
Las líneas que empiezan por «+ » continúan la anterior. Sustituye los «razona» y «truco» que hubiera de esa pregunta.
Uso: python3 tools/didactico/lote_txt.py tools/didactico/NN.txt"""
import json, os, re, sys, glob
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
f = sys.argv[1]
n = re.search(r"(\d+)", os.path.basename(f)).group(1)
R = {}
for g in sorted(glob.glob(os.path.join(RAIZ, "tools", "respuestas", "*.json"))):
    R.update(json.load(open(g, encoding="utf8")))
out, cur, ult = {}, None, None
for i, l in enumerate(open(f, encoding="utf8").read().split("\n"), 1):
    l = l.rstrip()
    if not l or l.startswith("#"):
        continue
    if l.startswith("@"):
        cur = l[1:].strip()
        if cur not in R:
            sys.exit(f"línea {i}: id desconocido {cur}")
        out[cur] = {"razona": [], "truco": []}
    elif l.startswith("+ ") and ult is not None:
        ult[-1] += " " + l[2:].strip()
    elif re.match(r"[rt]: ", l):
        ult = out[cur]["razona" if l[0] == "r" else "truco"]
        ult.append(l[3:].strip())
    else:
        sys.exit(f"línea {i}: no entiendo «{l[:50]}»")
for k, v in out.items():
    if not v["razona"] or not v["truco"]:
        sys.exit(f"{k}: falta razona o truco")
    if re.search("[—–]", json.dumps(v, ensure_ascii=False)):
        sys.exit(f"{k}: lleva raya")
dest = os.path.join(RAIZ, "tools", "ajustes", "zz-didactico-%s.json" % n)
json.dump(out, open(dest, "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(len(out), "preguntas →", dest)
