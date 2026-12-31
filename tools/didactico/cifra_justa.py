"""Añade a «Cómo se razona» un paso sobre si la cifra justa entra o no.
Es idempotente (usa la marca «Cifra justa»). Se ejecuta después de lote_txt.py y antes de construir.py."""
import json, glob, re, os
os.chdir(os.path.join(os.path.dirname(__file__), "..", ".."))
R = {}
for f in sorted(glob.glob("tools/respuestas/*.json")): R.update(json.load(open(f)))
TEXTO = {
 "sara": "Cifra justa: la regulación armonizada es «igual o superior», así que la cifra exacta SÍ entra. 140.000 justos ya es SARA, y lo mismo 216.000, 750.000 y 5.404.000. Truco: SARA empieza en la cifra.",
 "simpl": "Cifra justa: aquí manda «inferior» en suministros y servicios, así que 140.000 justos NO entra en el simplificado (ya es SARA). En obras es «igual o inferior» a 2.000.000, y ahí el 2.000.000 justo SÍ entra. En el supersimplificado, 60.000 (y 80.000 en obras) justos NO entran.",
 "menor": "Cifra justa: contrato menor es «inferior» a 40.000 (obras) y a 15.000 (suministros y servicios), así que la cifra exacta NO entra. 15.000 justos ya no es menor.",
 "recurso": "Cifra justa: el recurso especial pide «superior a» 100.000 (suministros y servicios) o 3.000.000 (obras y concesiones), así que la cifra exacta NO entra. 100.000 justos no se puede recurrir.",
 "clasif": "Cifra justa: la clasificación en obras es «igual o superior» a 500.000, así que 500.000 justos SÍ entra y ya es obligatoria.",
 "ctas": "Cifra justa: el Tribunal de Cuentas pide que el precio «exceda de» 600.000, 450.000 o 150.000, así que la cifra exacta NO entra.",
 "doce": "Cifra justa: la autorización del Consejo de Ministros es «igual o superior» a 12 millones, así que 12.000.000 justos SÍ entra.",
 "garant": "Cifra justa: la provisional «no podrá ser superior» al 3 %, así que el 3 % exacto SÍ vale. La definitiva es exactamente el 5 %.",
}
def fam(a, enun):
    if a in (19,20,21,22): return "sara"
    if a == 44: return "recurso"
    if a == 118: return "menor"
    if a == 77: return "clasif"
    if a == 159: return "simpl"
    if a == 335: return "ctas"
    if a == 324: return "doce"
    if a in (106,): return "garant"
    return None
n = 0
for f in sorted(glob.glob("tools/ajustes/zz-didactico-*.json")):
    d = json.load(open(f)); ch = False
    for k, v in d.items():
        if k not in R or "razona" not in v: continue
        nums = [int(x) for x in re.findall(r"\d+", R[k].get("precepto") or "")]
        t = None
        for a in nums:
            t = fam(a, "")
            if t: break
        if not t: continue
        enun = ""
        if any("Cifra justa" in x for x in v["razona"]): continue
        v["razona"].append(TEXTO[t]); ch = True; n += 1
    if ch: json.dump(d, open(f, "w"), ensure_ascii=False, indent=1)
print(n, "preguntas con paso de cifra justa")
