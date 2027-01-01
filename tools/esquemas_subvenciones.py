#!/usr/bin/env python3
"""Esquemas de Subvenciones (Ley 38/2003): convierte los PDF a imagen y los enlaza con las preguntas.

Uso: python3 -I tools/esquemas_subvenciones.py <carpeta Subvenciones_Esquemas>

Genera img/esquemas/s<bloque>-<hoja>-<n>.webp y data/esquemas_subv.js, que se carga DESPUÉS de
data/esquemas.js y le añade los esquemas (window.ESQUEMAS), los bloques de la pestaña Apuntes
(window.APUNTES) y la relación pregunta a esquemas (window.ESQ_PREG).
No toca data/esquemas.js: así no hace falta volver a generar los esquemas de contratos.

La relación se hace por artículo de la Ley 38/2003 (HOJAS declara qué artículos cubre cada hoja).
Las preguntas cuyo precepto no cita un artículo (concepto de fomento, etc.) van por TEMAS.
"""
import json, os, re, sys, glob
import fitz  # PyMuPDF
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANCHO = 2400
MAX_POR_PREGUNTA = 4

# prefijo del PDF -> (título, artículos que cubre). Las hojas van de la más concreta a la más general
# dentro de cada artículo, según el orden de esta lista.
HOJAS = [
    ("1_01", "Policía, servicio público y fomento", "1"),
    ("1_02", "Cuándo hay subvención, art. 2", "2"),
    ("1_03", "Lo que queda fuera de la ley, arts. 2 y 4", "2,4"),
    ("1_04", "A quién se aplica y con qué normas, arts. 3 a 7", "3,5-7"),
    ("2_01", "Plan estratégico, principios y requisitos, arts. 8 y 9", "8-9"),
    ("2_02", "Quién concede y hasta cuánto, art. 10", "10"),
    ("2_03", "Beneficiario y entidad colaboradora, arts. 11 y 12", "11-12"),
    ("2_04", "Quién no puede recibir subvención, art. 13", "13"),
    ("2_05", "Obligaciones del beneficiario y de la entidad colaboradora, arts. 14 y 15", "14-15"),
    ("2_06", "El convenio y las cifras del bloque, arts. 10 y 16", "10,16"),
    ("3_01", "Las bases reguladoras, art. 17", "17"),
    ("3_02", "Financiación y compatibilidad, arts. 19 y 21", "19,21"),
    ("3_03", "Publicidad y BDNS, arts. 18 y 20", "18,20"),
    ("4_01", "Concurrencia o concesión directa, arts. 22 y 28", "22,28"),
    ("4_02", "De la convocatoria a la resolución, arts. 23 a 27", "23-27"),
    ("4_03", "Qué lleva la convocatoria, art. 23", "23"),
    ("4_04", "Quién hace qué y plazos, arts. 22 a 27", "22-27"),
    ("5_01", "Aprobar, conceder, pagar: A, D y OK, art. 34", "34"),
    ("5_02", "A cuenta, anticipado y cuándo no se paga, arts. 34 y 35", "34-35"),
    ("5_03", "La subcontratación, art. 29", "29"),
    ("5_04", "La justificación, art. 30", "30"),
    ("5_05", "Qué gastos valen y cuáles no, art. 31", "31"),
    ("5_06", "Cifras y trampas de la gestión, arts. 29 a 35", "29-35"),
    ("6_01", "Nulidad y anulabilidad, art. 36", "36"),
    ("6_02", "Las causas de reintegro, art. 37", "37"),
    ("6_03", "Interés, prescripción y obligados, arts. 38 a 40", "38-40"),
    ("6_04", "El procedimiento de reintegro, arts. 41 a 43", "41-43"),
    ("7_01", "El control financiero, arts. 44 a 48", "44-48"),
    ("7_02", "Del control al reintegro, arts. 49 a 51", "49-51"),
    ("7_03", "Infracciones y responsables, arts. 52 a 55", "52-55"),
    ("7_04", "Leves, graves y muy graves, arts. 56 a 58", "56-58"),
    ("7_05", "Sanciones y sus cuantías, arts. 59 a 63", "59-63"),
    ("7_06", "Quién sanciona y cuándo prescribe, arts. 64 a 69", "64-69"),
]

BLOQUES = {
    "1": ("Fomento y ámbito", "Arts. 1 a 7. Qué es fomento, qué es una subvención y a qué subvenciones se aplica la ley."),
    "2": ("Quién interviene", "Arts. 8 a 16. Plan estratégico, órganos concedentes, beneficiarios y entidades colaboradoras."),
    "3": ("Bases, financiación y publicidad", "Arts. 17 a 21. Bases reguladoras, compatibilidad de ayudas y Base de Datos Nacional de Subvenciones."),
    "4": ("Procedimiento de concesión", "Arts. 22 a 28. Concurrencia competitiva, concesión directa, convocatoria y resolución."),
    "5": ("Gestión y pago", "Arts. 29 a 35. Subcontratación, justificación, gastos subvencionables y pagos."),
    "6": ("Nulidad y reintegro", "Arts. 36 a 43. Cuándo se anula la concesión y cuándo hay que devolver el dinero."),
    "7": ("Control, infracciones y sanciones", "Arts. 44 a 69. Control financiero, infracciones, sanciones y su procedimiento."),
}

# Preguntas sin artículo (o con un precepto que no sirve): se asignan por el tema.
# (expresión sobre precepto + enunciado, hojas)
TEMAS = [
    (r"Formas de actividad administrativa|Tipos de actividad administrativa|concepto de fomento|fomento y servicio p|actividad de fomento|t[eé]cnica de fomento|^doctrina", ["1_01"]),
    (r"concepto de subvenci[oó]n", ["1_02", "1_01"]),
    (r"Exposici[oó]n de motivos", ["1_01"]),
    (r"DA 5|Disposici[oó]n adicional quinta", ["1_02"]),
    (r"plan(es)? estrat[eé]gic|art\. 8\.1 LGS|arts\. 13 y 14 del Reglamento", ["2_01", "2_06"]),
    (r"resoluci[oó]n definitiva de concesi", ["4_02", "4_04"]),
    (r"Reglamento.*art\.? *42|garant[ií]a", ["5_02", "5_06"]),
    (r"art\.? *102 del Reglamento|procedimiento sancionador", ["7_06"]),
]


def arts_de(spec):
    res = set()
    for t in filter(None, (x.strip() for x in spec.split(","))):
        if "-" in t:
            a, b = t.split("-"); res.update(range(int(a), int(b) + 1))
        else:
            res.add(int(t))
    return res


def articulos_citados(precepto):
    """'Arts. 4 y 22.2.a de la Ley 38/2003' -> {4, 22}; 'art. 42.4 LGS' -> {42}."""
    if re.search(r"LCSP|39/2015|Reglamento", precepto): return set()
    res = set()
    for m in re.finditer(r"\barts?\b\.?\s*(.*)", precepto, re.I):
        resto = re.split(r"\sde\s|[);]|\bLey\b|\bLGS\b", m.group(1))[0]
        for n in re.finditer(r"(\d+)(?:\.[\w]+)*(?:\s*(?:a|-)\s*(\d+)(?:\.[\w]+)*)?", resto):
            a = int(n.group(1))
            if n.group(2):
                b = int(n.group(2))
                if 0 < b - a <= 40: res.update(range(a, b + 1))
            else:
                res.add(a)
    return {a for a in res if 1 <= a <= 69}


def convertir(pdf, eid):
    doc = fitz.open(pdf)
    salida = os.path.join(RAIZ, "img", "esquemas"); os.makedirs(salida, exist_ok=True)
    paginas = []
    for n, pg in enumerate(doc, 1):
        z = ANCHO / pg.rect.width
        pix = pg.get_pixmap(matrix=fitz.Matrix(z, z), alpha=False)
        img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
        archivo = "%s-%d.webp" % (eid, n)
        img.save(os.path.join(salida, archivo), "WEBP", quality=82, method=6)
        paginas.append({"src": "img/esquemas/" + archivo, "w": pix.width, "h": pix.height})
    return paginas


def preguntas():
    t = open(os.path.join(RAIZ, "data", "subvenciones.js"), encoding="utf-8").read()
    m = re.search(r'"preguntas":(\[.*?\}\])\s*[,}]', t, re.S)
    return json.loads(m.group(1))


def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    carpeta = sys.argv[1]
    catalogo, cubre, por_bloque = {}, {}, {}
    for pref, tit, arts in HOJAS:
        pdfs = glob.glob(os.path.join(carpeta, "Bloque *", pref + "_*.pdf"))
        if len(pdfs) != 1: sys.exit("falta o sobra el PDF de " + pref)
        eid = "s" + pref.replace("_", "-")
        catalogo[eid] = {"titulo": tit, "paginas": convertir(pdfs[0], eid), "a": arts}
        cubre[eid] = arts_de(arts)
        por_bloque.setdefault(pref[0], []).append(eid)
    orden = {e: n for n, e in enumerate(catalogo)}
    asignado, sin = {}, []
    for q in preguntas():
        txt = (q.get("precepto") or "")
        cit = articulos_citados(txt)
        hojas = []
        if cit:
            cand = [(-len(cit & cubre[e]), len(cubre[e]), orden[e], e) for e in cubre if cit & cubre[e]]
            hojas = [c[3] for c in sorted(cand)]
        if not hojas:
            ref = txt + " " + q.get("enunciado", "")
            for rx, hs in TEMAS:
                if re.search(rx, ref, re.I):
                    hojas = ["s" + h.replace("_", "-") for h in hs]; break
        if hojas: asignado[q["id"]] = hojas[:MAX_POR_PREGUNTA]
        else: sin.append((q["id"], txt, q.get("enunciado", "")[:70]))
    apuntes = []
    for n, (nombre, desc) in BLOQUES.items():
        apuntes.append({"id": "sub%s" % n, "etq": "S%s" % n, "nombre": "Subvenciones, bloque %s. %s" % (n, nombre),
                        "desc": desc, "grupos": [{"nombre": None, "ids": por_bloque[n]}]})
    with open(os.path.join(RAIZ, "data", "esquemas_subv.js"), "w", encoding="utf-8") as f:
        f.write("(function () {\n  window.APUNTES = (window.APUNTES || []).concat(" + json.dumps(apuntes, ensure_ascii=False) + ");\n")
        f.write("  window.ESQUEMAS = Object.assign(window.ESQUEMAS || {}, " + json.dumps(catalogo, ensure_ascii=False) + ");\n")
        f.write("  window.ESQ_PREG = Object.assign(window.ESQ_PREG || {}, " + json.dumps(asignado, ensure_ascii=False) + ");\n})();\n")
    print("hojas:", len(catalogo), "· preguntas con esquema:", len(asignado), "de", len(preguntas()))
    for s in sin: print("SIN ESQUEMA:", s)
    usadas = {e for v in asignado.values() for e in v}
    print("hojas sin ninguna pregunta:", [e for e in catalogo if e not in usadas])


if __name__ == "__main__":
    main()
