#!/usr/bin/env python3
"""Añade a cada pregunta los esquemas de los apuntes que corresponden a lo que menciona.

esquemas.py ya enlaza por artículo (el precepto de la pregunta). Aquí se enlaza por contenido: cada vez que
el enunciado o las opciones hablan de un procedimiento (abierto, restringido, negociado...) o de un tipo de
contrato (obras, suministro, servicios, concesiones), la pregunta recibe los esquemas de ese procedimiento
o de ese tipo, aunque su precepto sea otro.

Para el procedimiento abierto y sus variantes (simplificado y abreviado) van siempre estos cinco, por este orden
según de qué trate la pregunta: «¿Cuál es el procedimiento más ágil?», «Abierto: cuándo se puede usar cada uno»,
«Abierto: plazos mínimos de presentación», «Abierto: plazo de presentación, tres variantes» y «Abierto:
especialidades de tramitación».

Uso (desde la raíz del proyecto, sin necesitar los PDF):
    python3 -I tools/vincular_contratos.py
Lee data/contratos.js, data/mixtos.js y data/esquemas.js y reescribe window.ESQ_PREG en data/esquemas.js.
Se puede repetir las veces que haga falta: parte siempre de los esquemas por artículo que ya hay."""
import json, os, re, sys, unicodedata

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_POR_PREGUNTA = 12


def llano(t):
    """Minúsculas y sin tildes, para que la búsqueda no dependa de cómo esté escrita la palabra."""
    t = unicodedata.normalize("NFD", t.lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn")


def cargar_banco(nombre):
    s = open(os.path.join(RAIZ, "data", nombre + ".js"), encoding="utf8").read()
    return json.loads(s[s.index("push(") + 5:s.rindex(");")])


# Cada regla: (nombre, expresión sobre enunciado y opciones, esquemas). Si una pregunta encaja con varias,
# los esquemas se juntan en el orden de las reglas. Los esquemas que no existan en el catálogo se ignoran.
ABIERTO = r"\babiert[oa]s?\b|simplificad|supersimplificad|abreviad|procedimiento mas agil|tramitacion mas agil"
NO_ABIERTO = r"formatos? abiert|datos abiert|a puerta abierta|abierta? al publico|plazo abierto|lista abierta|abierto a |sin ser abierto"
CINCO = ["agil", "abierto-uso", "abierto-plazos", "abierto-3", "abierto-espec"]

REGLAS_PROC = [
    # Procedimiento abierto y variantes. Se ordenan abajo según el asunto de la pregunta.
    ("abierto", ABIERTO, CINCO + ["abierto-linea", "eje-simplificado", "h30", "h31", "h32", "v5-16"]),
    ("restringido", r"restringid", ["restringido-uso", "eje-restringido", "h33", "v5-11", "cinco-proc", "trampas-proc"]),
    ("negociado", r"negociado sin publicidad|procedimiento negociado|negociado\b", ["negociado", "eje-negociacion", "v5-13", "cinco-proc"]),
    ("licitacion-negociacion", r"licitacion con negociacion|con negociacion", ["h34", "eje-negociacion", "v5-12", "cinco-proc"]),
    ("dialogo", r"dialogo competitivo", ["dialogo", "eje-negociacion", "v5-12", "cinco-proc"]),
    ("asociacion", r"asociacion para la innovacion", ["h35", "eje-negociacion", "v5-12", "cinco-proc"]),
    ("menor", r"contratos? menor|contratacion menor", ["menor-118", "v3-4"]),
    ("urgencia", r"emergencia|tramitacion urgente|urgencia", ["v3-4"]),
    ("acuerdo-marco", r"acuerdos? marco|contratos? basados?", ["cb-221", "v8-2", "v8-3", "v8-4"]),
    ("sda", r"sistemas? dinamicos? de adquisicion", ["sda", "v8-2", "v8-5"]),
    ("centrales", r"centrales? de contratacion|contratacion centralizada", ["v8-2", "v8-5"]),
    ("procedimientos", r"procedimientos? de adjudicacion|elegir el procedimiento|que procedimiento|cual de los procedimientos|procedimientos? ordinario|procedimientos? extraordinario", ["cinco-proc", "restringido-uso", "v5-10", "v5-15"]),
]
REGLAS_TIPO = [
    ("concesion-obras", r"concesion(es)? de obras", ["conc-obras", "v8-13", "v8-14"]),
    ("concesion-servicios", r"concesion(es)? de servicios", ["conc-serv", "v8-13", "v8-14"]),
    ("obras", r"contratos? de obras|\bobras?\b", ["obra-tipos", "obra-ejec", "obra-recepcion", "v8-6", "v8-8"]),
    ("suministro", r"suministr|arrendamiento de bienes|bienes muebles", ["suministro", "eje-suministro", "v8-15"]),
    ("servicios", r"contratos? de servicios|\bservicios\b", ["servicios", "eje-servicios", "v8-16"]),
    ("cinco-contratos", r"tipos? de contrato|contratos? tipicos?|contratos? mixtos?|calificacion del contrato|que contrato es", ["h46", "v2-2", "v2-1"]),
]
# Asuntos finos: si además de un tipo se habla de esto, esos esquemas van delante.
FINOS = [
    ("obras", r"proyecto|replanteo|supervision|elaboracion|oficina de supervision", ["obra-pesar", "obra-separada", "obra-conjunta", "h40"]),
    ("obras", r"tipos? de obra|conservacion|mantenimiento|reparacion|primer establecimiento|reforma|restauracion|demolicion", ["obra-conserv", "v8-7"]),
    ("obras", r"recepcion|plazo de garantia|vicios ocultos|liquidacion", ["obra-recepcion", "v8-10", "garantia-210"]),
    ("obras", r"certificacion|modificacion|modificar|modificado", ["v8-9", "modif-204"]),
    ("suministro", r"entrega|fabricacion|arrendamiento|garantia|resolucion", ["eje-suministro"]),
    ("servicios", r"propiedad intelectual|actividades docentes|personal|prohibicion|resolucion", ["eje-servicios"]),
    ("concesion-obras", r"secuestro|rescate|reversion|tarifa|peaje|estudio de viabilidad", ["v8-14"]),
    ("concesion-servicios", r"secuestro|rescate|reversion|tarifa|estudio de viabilidad", ["v8-14"]),
]
# Para el abierto: el asunto de la pregunta decide cuál de los cinco va primero.
ASUNTOS_ABIERTO = [
    (r"\bplazos?\b|\bdias\b|\bdia\b|proposiciones|presentacion|ofertas", ["abierto-plazos", "abierto-3", "abierto-linea"]),
    (r"cuando|puede utilizarse|se puede|podra|valor estimado|umbral|inferior|igual o superior|cuantia|importe|criterios? (de|cuya|de juicio)", ["abierto-uso", "agil"]),
    (r"agil|abreviado|supersimplificado|159\.6|reduccion|mas rapido", ["agil", "abierto-3", "abierto-uso"]),
    (r"mesa|sobre|registro|rolecsp|garantia|solvencia|declaracion responsable|apertura|tramit|subasta|ofertas anormal|clasificacion|formaliz", ["abierto-espec", "eje-simplificado", "abierto-linea"]),
]


def texto_pregunta(p):
    return llano(p.get("enunciado", "") + " \n " + " \n ".join(p.get("opciones", [])))


def texto_tipo(p):
    """Para los tipos de contrato basta el enunciado y la opción correcta: una opción falsa que cita «obras» no hace la pregunta de obras."""
    ok = p.get("opciones", [""])[p.get("correcta", 0)] if p.get("opciones") else ""
    return llano(p.get("enunciado", "") + " \n " + ok)


def esquemas_de(p, existentes):
    t = texto_pregunta(p)
    tt = texto_tipo(p)
    res = []
    suma = lambda lst: [res.append(e) for e in lst if e not in res]
    if re.search(ABIERTO, t) and not re.search(NO_ABIERTO, t):
        for rx, lst in ASUNTOS_ABIERTO:
            if re.search(rx, t):
                suma(lst)
        suma(CINCO)
    for nombre, rx, lst in REGLAS_PROC:
        if nombre == "abierto":
            continue
        # «con negociación» solo cuenta si no es el negociado sin publicidad: se afina con la propia regla.
        if re.search(rx, t):
            suma(lst)
    # En un tipo de contrato, lo fino va delante. «Obras» suelta no cuenta si lo que hay es una concesión de obras.
    t_tipo = re.sub(r"concesion(es)? de obras", " ", tt)
    for nombre, rx, lst in REGLAS_TIPO:
        base = t_tipo if nombre == "obras" else tt
        if re.search(rx, base):
            for tipo, rf, fino in FINOS:
                if tipo == nombre and re.search(rf, base):
                    suma(fino)
            suma(lst)
    return [e for e in res if e in existentes]


def main():
    ruta = os.path.join(RAIZ, "data", "esquemas.js")
    s = open(ruta, encoding="utf8").read()
    m = re.search(r"window\.ESQ_PREG = (.*);\n?", s)
    catalogo = json.loads(re.search(r"window\.ESQUEMAS = (.*);\n", s).group(1))
    previo = json.loads(m.group(1))
    # Lo que ya viene por artículo se separa de lo que añadió una pasada anterior: se guarda en tools/esq_articulos.json.
    base_ruta = os.path.join(RAIZ, "tools", "esq_articulos.json")
    if os.path.exists(base_ruta):
        por_articulo = json.load(open(base_ruta, encoding="utf8"))
    else:
        por_articulo = previo
        json.dump(por_articulo, open(base_ruta, "w", encoding="utf8"), ensure_ascii=False, separators=(",", ":"))
    existentes = set(catalogo)
    nuevo = {}
    anadidos = 0
    for banco in ("contratos", "mixtos"):
        for p in cargar_banco(banco)["preguntas"]:
            if not p["bloque"].startswith("lcsp-"):
                continue
            primaria = p.get("dup") or p["id"]
            base = list(por_articulo.get(p["id"]) or por_articulo.get(primaria) or [])
            extra = esquemas_de(p, existentes)
            # Lo del contenido va delante si es del abierto (los cinco que pidió la profesora), si no, detrás de lo del artículo.
            delante = [e for e in extra if e in CINCO]
            detras = [e for e in extra if e not in CINCO]
            lista = []
            for e in delante + base + detras:
                if e not in lista:
                    lista.append(e)
            # El tope no debe cortar nunca lo que se ha añadido por contenido: los generales de la cola son lo primero que sobra.
            if len(lista) > MAX_POR_PREGUNTA:
                prot = set(extra)
                sobran = len(lista) - MAX_POR_PREGUNTA
                for e in reversed(list(lista)):
                    if sobran and e not in prot:
                        lista.remove(e); sobran -= 1
                lista = lista[:MAX_POR_PREGUNTA]
            if lista:
                nuevo[p["id"]] = lista
            if set(lista) - set(base):
                anadidos += 1
    s = s[:m.start()] + "window.ESQ_PREG = " + json.dumps(nuevo, ensure_ascii=False) + ";\n" + s[m.end():]
    open(ruta, "w", encoding="utf8").write(s)
    print("preguntas con esquemas:", len(nuevo), "· con esquemas nuevos por contenido:", anadidos)


if __name__ == "__main__":
    main()
