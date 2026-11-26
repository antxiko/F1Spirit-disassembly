#!/usr/bin/env python3
"""EL CONTENIDO de la web de este juego: lo unico que es de este juego.

jekyll.py y make_web.py son la maquinaria y no llevan dentro el nombre de
ningun juego: lo leen de aqui.
"""

NOMBRE = 'F-1 Spirit'
EDITOR = ''
ANIO = 1987
REPOSITORIO = 'https://github.com/antxiko/F1Spirit-disassembly'

CIRCUITOS = 21
CODIGO = 31591
DATOS = 98977
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'
PENDIENTE = 504
RUTINAS = 977
TOTAL = 131072

PIE_LEGAL = {'es': '<em>F-1 Spirit</em> lo publico Konami en 1987 para MSX; es un MegaROM de 128 KB con mapper Konami SCC y su numero de catalogo es RC-752. El cartucho lleva sus creditos escritos en claro, en la pagina 2: <b>PROGRAM</b> T.ADACHI, M.OZAWA y R.SAGISAKA; <b>GRAPHIC</b> H.MAKITANI, T.SHIMIZU y B.KINOSHITA; <b>SOUND</b> K.UEHARA, M.SASAKI y M.FURUKAWA. Todos los derechos sobre el juego siguen siendo de sus titulares. Este trabajo es de preservacion, estudio y documentacion.', 'en': '<em>F-1 Spirit</em> was published by Konami in 1987 for the MSX; it is a 128 KB MegaROM with a Konami SCC mapper and its catalogue number is RC-752. The cartridge carries its credits in plain text, in page 2: <b>PROGRAM</b> T.ADACHI, M.OZAWA and R.SAGISAKA; <b>GRAPHIC</b> H.MAKITANI, T.SHIMIZU and B.KINOSHITA; <b>SOUND</b> K.UEHARA, M.SASAKI and M.FURUKAWA. All rights in the game remain with their holders. This is preservation, study and documentation work.'}

PORTADA = {
    'es': dict(
        titulo='F-1 Spirit (1987) — desensamblado comentado',
        claim='Un MegaROM de 128 KB de 1987, el primero de la serie con mapper y chip de sonido SCC. Sus 21 circuitos son listas de piezas que se pueden reescribir, y hay un editor para hacerlo.',
        ficha=['Konami · <b>1987</b>', 'Cartucho <b>RC-752</b>, 128 KB', 'MSX1 · <b>Konami SCC</b>', 'Volcado <b>3b9afd12…</b>'],
        h_num='El juego en cifras',
        cifras=[("99,6 %", "del binario explicado"),
                ("977", "rutinas identificadas"),
                ("21", "circuitos"),
                ("31.591", "bytes de código"),
                ("98.977", "bytes de datos"),
                ("504", "bytes sin identificar")],
        pie_leg='La imagen del cartucho no se distribuye: cada cual pone la suya. F-1 Spirit es de Konami; esto es un estudio del binario.',
        aviso='<b>Aquí no hay ni una captura de pantalla.</b> Los circuitos están dibujados repitiendo la cadena que sigue el cartucho para pintarlos, y los minimapas integrando sus caminos. Lo demás —el listado y las cifras— sale del binario y se reproduce con <code>make</code>.',
    ),
    'en': dict(
        titulo='F-1 Spirit (1987) — commented disassembly',
        claim='A 128 KB MegaROM from 1987, the first in this series with a mapper and an SCC sound chip. Its 21 tracks are lists of pieces that can be rewritten, and there is an editor to do it.',
        ficha=['Konami · <b>1987</b>', 'Cartridge <b>RC-752</b>, 128 KB', 'MSX1 · <b>Konami SCC</b>', 'Dump <b>3b9afd12…</b>'],
        h_num='The game in numbers',
        cifras=[("99.6 %", "of the binary explained"),
                ("977", "routines identified"),
                ("21", "tracks"),
                ("31,591", "bytes of code"),
                ("98,977", "bytes of data"),
                ("504", "bytes unidentified")],
        pie_leg='The cartridge image is not distributed: bring your own. F-1 Spirit belongs to Konami; this is a study of the binary.',
        aviso='<b>There is not a single screenshot here.</b> The tracks are drawn by repeating the chain the cartridge follows to paint them, and the minimaps by integrating their paths. The rest —the listing and the numbers— comes out of the binary and is reproduced with <code>make</code>.',
    ),
}

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What it draws', 'Lo que dibuja',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge and the code',
      'empezar, el cartucho y el c&oacute;digo'),
     ('THE-EDITOR.html', 'EL-EDITOR.html', 'The track editor', 'El editor de circuitos',
      'f-1 Spirit stores its 21 tracks as lists of pieces, and those lists can',
      'f-1 Spirit guarda sus 21 circuitos como listas de piezas, y esas listas')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'rotulo.png'

# Los pies de las imagenes de la galeria: (imagen, pie en castellano, pie en ingles)
GALERIA = [('titulo.png',
  'La pantalla del título, montada con los pasos de MONTA_PRESENTACION (0x5CB5): los tiles 16 a 58 '
  'desde p15 0xB777, la lista de tiles de 0x6D34 -que mezcla registros de seis bytes con ordenes '
  '0x17 que tiran de la tabla de 85 recursos- y el dibujo de p08 0x8280, descomprimido con el RLE '
  'de buffer de p01 0x637A, que además de copiar y repetir sabe escribir series de tiles '
  'crecientes y decrecientes. Los colores son los que deja el desvanecido de 0x5E4A al acabar: en '
  'un MSX1 no hay paleta que tocar, así que el dibujo aparece pintando los colores tile a tile.',
  'The title screen, built with the steps of MONTA_PRESENTACION (0x5CB5): tiles 16 to 58 from p15 '
  '0xB777, the tile list at 0x6D34 -which mixes six-byte records with 0x17 orders that pull from '
  'the table of 85 resources- and the picture at p08 0x8280, decompressed with the buffer RLE at '
  'p01 0x637A, which on top of copying and repeating can write runs of ascending and descending '
  'tile numbers. The colours are the ones the fade at 0x5E4A leaves behind: on an MSX1 there is no '
  'palette to touch, so the picture appears by painting the tile colours one at a time.'),
 ('circuito_rally.png',
  'El principio del circuito de RALLY, pintado siguiendo la cadena del cartucho: la secuencia de '
  'piezas, sus metatiles y los tiles de los tres bancos.',
  "The start of the RALLY track, drawn by following the cartridge's own chain: the sequence of "
  'pieces, their metatiles and the tiles from the three banks.'),
 ('circuito_f1.png',
  'Y el de la quinta carrera del mundial. Cada franja de 32 x 12 tiles es una pieza de la '
  'secuencia.',
  'And the fifth race of the championship. Each 32 x 12 tile band is one piece of the sequence.'),
 ('minimapas.png',
  'Los 21 trazados del minimapa, integrados desde sus caminos de nibbles con signo. Los 21 '
  'cierran: la suma de los desplazamientos es cero en los dos ejes.',
  'The 21 minimap outlines, integrated from their paths of signed nibbles. All 21 close: the '
  'deltas add up to zero on both axes.')]
