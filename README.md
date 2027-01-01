# Test de oposición C1 AGE: contratos y subvenciones

Exámenes tipo test con todas las respuestas explicadas. Tres acordeones: Contratos (Ley 9/2017, LCSP), Subvenciones (Ley 38/2003) y Supuestos mixtos (casos que mezclan Ley 39, contratos y otras leyes; solo en Supuestos).

Se publica tal cual en GitHub Pages: no necesita compilar nada. Solo hay que subir `index.html`, `css`, `js` y `data`.

## Añadir o actualizar preguntas

1. `tools/normalizar.py` limpia `ley-contratos-todo.json` y crea `tools/preguntas.json`.
2. Las respuestas razonadas van en `tools/respuestas/*.json`, por id de pregunta (método en `tools/trabajo/INSTRUCCIONES.md`).
3. Los cambios sueltos sobre una respuesta ya escrita van en `tools/ajustes/*.json`, por id, sin tocar su lote: `en_clase`, `truco` y `razona` (listas de textos) se añaden a los apartados «En clase», «Truco para el examen» y «Cómo se razona» de la nota «Ojo»; cualquier otro campo (`justificaciones`, `ojo`, `precepto`, `revisar`...) sustituye al del lote. `tools/notas.py` da forma de apartados y viñetas a la nota, y `js/app.js` la pinta. Hecho: garantías (arts. 106 a 111) en `garantias-106-111.json` abierto simplificado (art. 159) en `abierto-simplificado-159.json` recurso especial (art. 44) en `recurso-especial-44.json` duración de los contratos (art. 29) en `duracion-29.json`, suministro (art. 16) en `suministro-16.json`, ámbito subjetivo (art. 3) en `ambito-subjetivo-3.json`, umbrales y concesión (art. 22) en `umbrales-concesion-22.json` contratos administrativos y privados (art. 25) en `contratos-administrativos-25.json`, valor estimado (art. 101) en `valor-estimado-101.json`, umbrales de regulación armonizada y BDNS (art. 20) en `umbrales-sara-20.json` y contratos menores (art. 118) en `contratos-menores-118.json`, jurisdicción (art. 27) en `jurisdiccion-27.json`, obras y prohibiciones de beneficiarios (art. 13) en `obras-13.json`, perfección (art. 36) en `perfeccion-36.json`, plazos del abierto (art. 156) en `abierto-plazos-156.json`, competencia para conceder subvenciones (art. 10 LGS) en `competencia-subvenciones-10.json` y recepción (art. 210) en `recepcion-210.json`, ámbito de la LGS (art. 2) en `ambito-2.json`, pago del precio (art. 198) en `pago-198.json` y gasto, pactos e indemnización (art. 34) en `gasto-pactos-34.json`, `bases-servicios-17.json`, `objeto-lotes-99.json` y `urgencia-119.json`, `reintegro-nulidad-42.json`, `exclusiones-requisitos-9.json` y `nulidad-prescripcion-39.json` y los `contenido-N.json` (arts. 1, 4, 5, 6, 8, 11, 12, 14, 15, 18, 19, 21, 23, 24, 26, 28, 30, 31, 32, 35, 37, 38, 40, 41, 43, 45, 49, 50, 51, 53, 54, 56, 57, 58, 59, 61, 62, 63, 65, 66, 67, 68, 69, 70, 71, 72, 74, 75, 77, 78, 79, 80, 81, 82, 84, 85, 86, 87, 88, 89, 90, 91, 93, 96, 98, 100, 102, 103, 111, 113, 115, 116, 117, 120, 121, 122, 123, 124, 126, 127, 131, 134, 135, 136, 138, 139, 140, 141, 142, 143, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 157, 158, 160, 161, 162, 164, 165, 166, 167, 168, 169, 170, 172, 173, 174, 177, 178, 179, 181, 188, 190, 191, 192, 193, 194, 195, 196, 197, 202, 203, 204, 205, 206, 208, 209, 211, 212, 213, 214, 215, 218, 219, 221, 223, 225, 226, 227, 229, 230, 231, 232, 234, 235, 236, 237, 238, 239, 240, 242, 243, 244, 245, 246, 247, 263, 267, 279, 283, 284, 285, 289, 291, 294, 298, 299, 300, 301, 302, 304, 306, 307, 308, 309, 310, 313, 317, 321, 323, 324, 325, 326, 327, 328, 332, 334, 335, 337, 346 y 347, más el grupo de preguntas sin número de precepto, `contenido-0.json`).
4. `python3 tools/construir.py` valida y genera `data/contratos.js`, `data/subvenciones.js` y `data/mixtos.js`. Un supuesto que mezcla leyes se añade a `MIXTOS` en `construir.py`. Solo entran las preguntas con respuesta.

## Lo que más cae

El profesor marca en `LCSP_apuntes_fuente.html` lo que más se pregunta (recuadros «Pregunta de examen», «La pregunta estrella», frases como «muy preguntado») y lo que casi no cae. Esas marcas están en `tools/marcas.py`, cada una atada a sus artículos, y `construir.py` se las pone a las preguntas cuyo precepto los cite. Hay tres niveles: Estrella del profesor, Clave de examen y Poco preguntado.

No es una procedencia: la pregunta sigue siendo Oficial, de Votaciones o la que sea, y además lleva la marca. En Examen, la casilla «Solo estrella y clave de examen» deja solo esas preguntas; sin marcarla, salen mezcladas con el resto. La marca se ve en la cabecera de la pregunta y en Soluciones, donde la justificación dice además qué comentó el profesor. Para añadir o quitar una marca, se edita `MARCAS` en `tools/marcas.py` y se vuelve a ejecutar `construir.py`.

En Subvenciones no hay transcripción de clase, así que las marcas son una estimación por frecuencia (`MARCAS_SUBV` en `tools/marcas.py`): se cuentan las preguntas de origen oficiales y votaciones que citan cada artículo. Estrella: 7 o más. Clave: de 2 a 6. Poco preguntado: 0 o 1. Se ven como «Estrella estimada», «Clave estimada» y «Poco preguntado (estimado)», y la nota lo dice.

## Esquemas de subvenciones

Las 33 hojas de Subvenciones (7 bloques, arts. 1 a 69 de la Ley 38/2003) se convierten con `python3 -I tools/esquemas_subvenciones.py <carpeta Subvenciones_Esquemas>`. El script crea `img/esquemas/s*.webp` y `data/esquemas_subv.js`, que se carga después de `data/esquemas.js` y le añade los apuntes (pestaña Apuntes, bloques S1 a S7) y el enlace de cada pregunta con sus hojas. El enlace se hace por el artículo del precepto; las preguntas sin artículo se asignan por tema (`TEMAS` en el script). No hace falta volver a generar los esquemas de contratos.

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

Además de los esquemas de `ordenado`, la web lleva el volumen «Contratos por bloques» (127 hojas: entrada y bloques 1 a 10). Se importa con:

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

## Respuestas didácticas (tools/didactico)

Los lotes `tools/didactico/NN.txt` llevan para cada pregunta los pasos de «Cómo se razona» (`r:`) y el «Truco para el examen» (`t:`), con los trucos del profe sacados de `LCSP_apuntes_fuente.html` (M-V-M, PESAR, PANAP y el huevo, 30-15-15, 2-3-6, 600-450-150, hábiles y naturales). `python3 tools/didactico/lote_txt.py tools/didactico/NN.txt` los convierte en `tools/ajustes/zz-didactico-NN.json`, que sustituye al `razona` y al `truco` anteriores de ese id. Después `python3 tools/construir.py` y subir el `?v=` de los data en `index.html`.

## Esquemas por contenido (tools/vincular_contratos.py)

Además de los esquemas por artículo, cada pregunta recibe los del procedimiento o tipo de contrato que menciona. Para el abierto, el simplificado y el abreviado van siempre los cinco esquemas de «más ágil», «cuándo se puede usar», «plazos mínimos», «tres variantes» y «especialidades de tramitación». Se ejecuta con `python3 -I tools/vincular_contratos.py` (no necesita los PDF) y lo llama `esquemas.py` al final.
