# Test de oposición C1 AGE: contratos y subvenciones

Exámenes tipo test con todas las respuestas explicadas. Tres acordeones: Contratos (Ley 9/2017, LCSP), Subvenciones (Ley 38/2003) y Supuestos mixtos (casos que mezclan Ley 39, contratos y otras leyes; solo en Supuestos).

Se publica tal cual en GitHub Pages: no necesita compilar nada. Solo hay que subir `index.html`, `css`, `js` y `data`.

## Añadir o actualizar preguntas

1. `tools/normalizar.py` limpia `ley-contratos-todo.json` y crea `tools/preguntas.json`.
2. Las respuestas razonadas van en `tools/respuestas/*.json`, por id de pregunta (método en `tools/trabajo/INSTRUCCIONES.md`).
3. Los cambios sueltos sobre una respuesta ya escrita van en `tools/ajustes/*.json`, por id, sin tocar su lote: `en_clase`, `truco` y `razona` (listas de textos) se añaden a los apartados «En clase», «Truco para el examen» y «Cómo se razona» de la nota «Ojo»; cualquier otro campo (`justificaciones`, `ojo`, `precepto`, `revisar`...) sustituye al del lote. `tools/notas.py` da forma de apartados y viñetas a la nota, y `js/app.js` la pinta. Hecho: garantías (arts. 106 a 111) en `garantias-106-111.json` abierto simplificado (art. 159) en `abierto-simplificado-159.json` recurso especial (art. 44) en `recurso-especial-44.json` duración de los contratos (art. 29) en `duracion-29.json`, suministro (art. 16) en `suministro-16.json`, ámbito subjetivo (art. 3) en `ambito-subjetivo-3.json`, umbrales y concesión (art. 22) en `umbrales-concesion-22.json` contratos administrativos y privados (art. 25) en `contratos-administrativos-25.json`, valor estimado (art. 101) en `valor-estimado-101.json`, umbrales de regulación armonizada y BDNS (art. 20) en `umbrales-sara-20.json` y contratos menores (art. 118) en `contratos-menores-118.json`, jurisdicción (art. 27) en `jurisdiccion-27.json`, obras y prohibiciones de beneficiarios (art. 13) en `obras-13.json`, perfección (art. 36) en `perfeccion-36.json`, plazos del abierto (art. 156) en `abierto-plazos-156.json`, competencia para conceder subvenciones (art. 10 LGS) en `competencia-subvenciones-10.json` y recepción (art. 210) en `recepcion-210.json`, ámbito de la LGS (art. 2) en `ambito-2.json`, pago del precio (art. 198) en `pago-198.json` y gasto, pactos e indemnización (art. 34) en `gasto-pactos-34.json`, `bases-servicios-17.json`, `objeto-lotes-99.json` y `urgencia-119.json`, `reintegro-nulidad-42.json`, `exclusiones-requisitos-9.json` y `nulidad-prescripcion-39.json` y los `contenido-N.json` (arts. 1, 4, 11, 12, 14, 15, 18, 21, 23, 24, 26, 28, 30, 31, 32, 37, 40, 50, 57, 62, 63, 65, 66, 69, 71, 77, 82, 84, 87, 88, 89, 90, 100, 102, 103, 116, 117, 120, 121, 122, 131, 135, 139, 145, 146, 149, 150, 152, 153, 157, 158, 160, 167, 191, 192, 193, 196, 204, 205, 208, 211, 212, 214, 219, 223, 229, 231, 232, 235, 236, 237, 242, 243, 246, 307, 308, 313, 323, 324 y 326).
4. `python3 tools/construir.py` valida y genera `data/contratos.js`, `data/subvenciones.js` y `data/mixtos.js`. Un supuesto que mezcla leyes se añade a `MIXTOS` en `construir.py`. Solo entran las preguntas con respuesta.

## Lo que más cae

El profesor marca en `LCSP_apuntes_fuente.html` lo que más se pregunta (recuadros «Pregunta de examen», «La pregunta estrella», frases como «muy preguntado») y lo que casi no cae. Esas marcas están en `tools/marcas.py`, cada una atada a sus artículos, y `construir.py` se las pone a las preguntas cuyo precepto los cite. Hay tres niveles: Estrella del profesor, Clave de examen y Poco preguntado.

No es una procedencia: la pregunta sigue siendo Oficial, de Votaciones o la que sea, y además lleva la marca. En Examen, la casilla «Solo estrella y clave de examen» deja solo esas preguntas; sin marcarla, salen mezcladas con el resto. La marca se ve en la cabecera de la pregunta y en Soluciones, donde la justificación dice además qué comentó el profesor. Para añadir o quitar una marca, se edita `MARCAS` en `tools/marcas.py` y se vuelve a ejecutar `construir.py`.

## Estadísticas

Cada tema y bloque muestra preguntas dominadas, falladas y pendientes. En Examen solo salen las pendientes: una pregunta acertada ya no vuelve a salir y una fallada solo sale en «Repasar solo las falladas» (si la aciertas ahí, pasa a dominada). Las que dejas en blanco siguen pendientes. Cuando quedan menos pendientes que el número elegido, el examen se hace con las que quedan. «Reiniciar estadísticas» lo pone todo a cero y vuelven a salir todas. Todo se guarda en el navegador con claves `contratos-*`, para no mezclarse con otros tests publicados en el mismo dominio.

## Cuestionarios de clase en Supuestos

Los "Ejercicio N" sin enunciado y los "Examen nº N" de clase salen en Examen y también en Supuestos. Se elige cuáles en `como_supuesto()` de `tools/construir.py`. Sus preguntas son las mismas, así que las estadísticas se comparten.

## Consultar apuntes

La pantalla principal tiene tres pestañas: Examen, Supuestos y Apuntes. En Apuntes están todos los esquemas ordenados por bloques del temario, con un buscador por tema o por artículo (por ejemplo 149 o plazos). Al abrir uno, la ventana permite pasar al siguiente de su bloque o de la búsqueda. El orden sale de `BLOQUES` en `tools/esquemas.py`.

En la justificación de cada pregunta de contratos puede aparecer el botón "Consultar apuntes". Abre los esquemas del tema en una ventana con zoom y arrastre (rueda y ratón en escritorio, pellizco y un dedo en móvil). En móvil de pie, la ventana se gira para ver el esquema apaisado a pantalla completa.

Los esquemas salen de dos sitios: los PDF de la carpeta `ordenado` (57) y los dibujos de `LCSP_apuntes_fuente.html` (44 que no tienen PDF). Se regeneran con:

```
python3 -I tools/esquemas.py /ruta/a/ordenado
```

Hace falta PyMuPDF y Pillow, y Google Chrome instalado para pintar los dibujos. El script guarda las imágenes en `img/esquemas/` y escribe `data/esquemas.js`. Cada esquema declara en `tools/esquemas.py` qué artículos de la LCSP cubre, y cada pregunta recibe los esquemas que cubren los artículos de su precepto (hasta 4, primero los más concretos). Para los esquemas generales (plazos, eje cronológico) hay unas reglas por contenido al principio del script.

Para añadir un esquema nuevo: ponlo en la carpeta, añade una línea a la lista `ARTICULOS` (o a `HTML`) y vuelve a ejecutar el script. Sube el número `?v=` en `index.html` para que el móvil no use la versión antigua guardada.

## Volumen por bloques (tools/volumen.py)

Además de los esquemas de `ordenado`, la web lleva el volumen «Contratos por bloques» (126 hojas: entrada y bloques 1 a 10). Se importa con:

```bash
python3 -I tools/volumen.py /ruta/a/contratos_volumen   # copia las hojas a img/esquemas/v-*.webp y escribe tools/volumen.json
python3 -I tools/esquemas.py /ruta/a/ordenado           # regenera data/esquemas.js con todo
```

Las 14 hojas que ya existían (ejes del curso, las 8 «intocables» del bloque 5, recepción y causas de resolución) no se duplican: apuntan al esquema de siempre (`YA_EXISTEN` en `volumen.py`). Cada hoja cubre los artículos que cita su texto, o los de su bloque si no cita ninguno. Las hojas de práctica y de entrada salen en Apuntes pero no cuelgan de ninguna pregunta. Cada pregunta muestra hasta 5 apuntes (`MAX_POR_PREGUNTA`); si son más de uno, el visor pone abajo a la izquierda un botón por apunte.

## Esquemas rediseñados (tools/nuevos)

Los 44 esquemas que venían del HTML de apuntes están rehechos en el estilo de los PDF de `ordenado`
(hoja A4 apaisada, color con significado, título serif). Se generan con:

```bash
python3 tools/nuevos/generar.py          # todas las hojas, a PNG con Chrome
python3 tools/nuevos/generar.py h24 h41  # solo algunas
python3 tools/esquemas.py <carpeta ordenado>   # los pasa a WebP y regenera data/esquemas.js
```

`tools/esquemas.py` usa `tools/nuevos/<id>.png` en lugar del dibujo antiguo si existe. Para cambiar un esquema,
se edita su bloque en `tools/nuevos/generar.py` (los estilos comunes están en `tools/nuevos/base.css`).

## Movimiento

Las animaciones van en `js/movimiento.js`, con GSAP 3.13 y su plugin Flip copiados en `js/vendor/` (sin CDN, se publican con el resto).
`pintar(tipo)` decide qué se anima: `"entrar"` (pantalla nueva), `"adelante"` y `"atras"` (otra pregunta), `"pestana"` y `"plegar"`.
Sin tipo es un refresco de la misma pantalla y no se mueve nada. Con "reducir movimiento" activado en el sistema no se anima nada,
y si GSAP no carga la app funciona igual.
