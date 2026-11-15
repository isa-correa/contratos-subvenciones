#!/usr/bin/env python3
"""Importa el volumen "Contratos por bloques" (carpeta contratos_volumen) a la web.

Uso: python3 -I tools/volumen.py <carpeta contratos_volumen>

Lee volumen/index.html, copia cada hoja nueva a img/esquemas/v-<hoja>.webp y escribe
tools/volumen.json, que luego lee tools/esquemas.py para el catálogo, la pestaña Apuntes
y la relación pregunta -> apuntes.

Las hojas que ya estaban en la web (los ejes del curso, las 8 "intocables" del bloque 5
y las tres hojas del curso del bloque 8) no se duplican: apuntan al esquema que ya existe.
"""
import html, json, os, re, shutil, sys
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# imagen del volumen -> id del esquema que ya existe en la web (mismas hojas, comprobado imagen a imagen)
YA_EXISTEN = {
    "01_Eje_Duracion_y_prorrogas_p1.webp": "eje-duracion",
    "02_Eje_Recurso_especial_y_formalizacion_p1.webp": "eje-recurso",
    "12_Eje_Abierto_simplificado_y_supersimplificado_p1.webp": "eje-simplificado",
    "i01_p1.webp": "agil", "i02_p1.webp": "abierto-uso", "i03_p1.webp": "abierto-plazos",
    "i04_p1.webp": "abierto-3", "i05_p1.webp": "abierto-linea", "i06_p1.webp": "abierto-espec",
    "i07_p1.webp": "restringido-uso", "i08_p1.webp": "cinco-proc",
    "recepcion_p1.webp": "obra-recepcion", "causas1_p1.webp": "resol-espec", "causas2_p1.webp": "resol-indem",
}


def numeros(texto):
    """'arts. 19 a 23 y 36 a 60' -> {19..23, 36..60}; 'arts. 156, 159.1 y 22' -> {156, 159, 22}"""
    res = set()
    for m in re.finditer(r"\barts?\.?\s*((?:\d+(?:\.\w+)*(?:\s*(?:,|y|a|-|al)\s*)?)+)", texto, re.I):
        for n in re.finditer(r"(\d+)(?:\.\w+)*(?:\s*(?:a|-|al)\s*(\d+))?", m.group(1)):
            a = int(n.group(1)); b = int(n.group(2)) if n.group(2) else a
            if 0 < b - a <= 60: res.update(range(a, b + 1))
            elif a <= 347: res.add(a)
    return res


def compactar(nums):
    """{29,30,31,44} -> '29-31,44'"""
    nums = sorted(nums); partes = []; i = 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1: j += 1
        partes.append(str(nums[i]) if i == j else "%d-%d" % (nums[i], nums[j])); i = j + 1
    return ",".join(partes)


def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    carpeta = sys.argv[1]
    h = open(os.path.join(carpeta, "volumen", "index.html"), encoding="utf-8").read()
    salida = os.path.join(RAIZ, "img", "esquemas"); os.makedirs(salida, exist_ok=True)
    bloques = []
    for sec in re.split(r'(?=<section class="bloque)', h)[1:]:
        sid = re.search(r'id="([^"]+)"', sec).group(1)
        if sid == "entrada":
            nombre, arts = "Hojas de entrada", ""
            num = 0
        else:
            num = int(sid[1:])
            nombre = html.unescape(re.search(r"<h2>(.*?)</h2>", sec).group(1))
            arts = html.unescape(re.search(r'<p class="arts">(.*?)</p>', sec).group(1))
        rango = numeros(arts)
        paginas = []
        for k, a in enumerate(re.split(r"(?=<article )", sec)[1:], 1):
            practica = 'class="pag test"' in a
            titulo = html.unescape(re.search(r"<h3>(.*?)</h3>", a).group(1))
            img = re.search(r'<img src="paginas/([^"]+)"', a).group(1)
            texto = re.search(r"<details><summary>.*?</summary><p>(.*?)</p>", a, re.S)
            texto = html.unescape(texto.group(1)) if texto else ""
            nums = numeros(texto) or rango  # sin artículos citados: los de su bloque
            if img in YA_EXISTEN:
                pagina = {"id": YA_EXISTEN[img], "existente": True}
            else:
                eid = "v%d-%d" % (num, k)
                im = Image.open(os.path.join(carpeta, "volumen", "paginas", img))
                shutil.copyfile(os.path.join(carpeta, "volumen", "paginas", img), os.path.join(salida, eid + "-1.webp"))
                pagina = {"id": eid, "titulo": titulo, "w": im.width, "h": im.height,
                          "a": compactar(nums), "practica": practica, "entrada": num == 0}
            paginas.append(pagina)
        bloques.append({"n": num, "nombre": nombre, "arts": arts, "paginas": paginas})
    json.dump(bloques, open(os.path.join(RAIZ, "tools", "volumen.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    nuevas = sum(1 for b in bloques for p in b["paginas"] if not p.get("existente"))
    print("bloques:", len(bloques), "· hojas:", sum(len(b["paginas"]) for b in bloques), "· nuevas:", nuevas)


if __name__ == "__main__":
    main()
