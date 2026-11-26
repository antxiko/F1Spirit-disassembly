# Por dentro

## Empezar

### Lo que hace falta

`pasmo` y `z80dasm` para ensamblar y desensamblar, y Python 3 para las
herramientas. Nada más.

El cartucho no viaja con este repositorio: hay que poner el propio, con el
nombre `f1spirit.rom` en la raíz del proyecto. Son 131072 bytes exactos, con
este sha256:

    3b9afd12b29680abb655f05d24e0970954c38e48c5ccb24227d6c710474396a7

Con cualquier otro volcado el listado no vuelve a ensamblar. `make comprueba` lo
dice en una línea.

### Lo que cambia respecto a un cartucho de 16 KB

Esto es un MegaROM de 128 KB con mapper Konami SCC: dieciséis páginas de 8 KB,
cada una con su ventana fija en el mapa del Z80. El desensamblado trata cada
página como un módulo independiente —su propio `org`, su propio trazado, sus
propias notas y su propio listado— y `make verify` reensambla las dieciséis y
las **concatena**: tiene que salir la ROM entera, byte a byte.

### Los comandos

```sh
make          # traza, genera los dieciséis listados y lo comprueba todo
make verify   # ensambla las dieciséis páginas y compara la ROM entera
make sanity   # lo que el reensamblado no puede cazar
make test     # los 31 tests sobre los listados, que no necesitan el cartucho
make externos # las llamadas que cada página hace fuera de sí misma
make web      # estas páginas
```

`make` encadena los cuatro primeros. Si todo va bien, la línea que importa es
ésta:

```
  ensamblado : 131072 bytes  3b9afd12...74396a7
  original   : 131072 bytes  3b9afd12...74396a7
OK: la ROM entera reproducible byte a byte
```

### Qué comprueba `make sanity`

El reensamblado demuestra que los bytes son los mismos, pero no que se hayan
leído bien: unos datos leídos como código dan exactamente el mismo binario. Por
eso hay una segunda tanda de comprobaciones:

- que **la regla página → ventana** la cumplen todos los sitios donde el
  programa manda mapear una página;
- que ningún byte declarado como datos sale como código;
- que ningún despachador está trazado con su tabla sin proteger;
- que ningún punto de entrada declarado cae dentro de una zona de datos;
- y que **no queda ni un byte del cartucho sin asignar** en las dieciséis
  páginas.

### Qué hay en cada carpeta

| | |
|---|---|
| `src/f1spirit_pNN.asm` | los listados comentados, generados; nunca se editan a mano |
| `src/pNN.notes` | las anotaciones de cada página: etiquetas, comentarios, cabeceras y rangos de datos, ancladas a direcciones |
| `src/pNN.entries` | los puntos de entrada que el trazado no puede deducir, cada uno con su justificación |
| `src/pNN.nocode` | las zonas que el trazador no debe leer como código |
| `tools/` | el trazador, el generador de listados, las comprobaciones, el editor de circuitos y las herramientas de dibujo |
| `tests/` | 31 tests sobre los listados, las anotaciones y la web |
| `docs/` | esta web y el editor de circuitos |
| `work/` | lo que `make` va dejando por el camino |

### Cómo leer los listados

Cada línea lleva su dirección al final, en la ventana donde esa página se
ejecuta. Los comentarios no están en el `.asm` —que se regenera— sino en el
`.notes` correspondiente, anclados a dirección, de modo que sobreviven a un
retrazado.

Las llamadas entre páginas salen como direcciones sin nombre (`call 04b28h`)
porque el listado de una página no sabe qué hay en las otras. Para saber a dónde
va cada una, `make externos` las agrupa por destino.

## El cartucho

### Un MegaROM de 128 KB

F-1 Spirit no es un cartucho de 16 KB como los Konami de 1984. Son **131.072
bytes**, dieciséis páginas de 8 KB que el Z80 no puede ver a la vez: el
cartucho lleva su propio circuito, el **mapper Konami con SCC**, y el programa
va pidiéndole que ponga en cada ventana la página que necesita.

Las ventanas son cuatro y cada página tiene la suya fija, la que le corresponde
por su número:

| páginas | ventana del Z80 |
|---|---|
| 0 | 0x4000 (siempre puesta) |
| 1, 4, 7, 10, 13 | 0x6000 |
| 2, 5, 8, 11, 14 | 0x8000 |
| 3, 6, 9, 12, 15 | 0xA000 |

La **página 0 es la única fija**: ahí viven la cabecera, la interrupción, las
rutinas de cambio de banco, la lectura de mandos y todo lo que las demás
páginas necesitan tener siempre a mano. El resto se van turnando.

Que cada página tenga una sola ventana posible no es una convención del
desensamblado: es lo que hace el hardware, y el proyecto lo comprueba en cada
compilación. `make sanity` recorre todos los sitios donde el programa manda
mapear una página y verifica que el destino cuadra con la ventana que le toca.

### La cabecera

```
4000  41 42        "AB", la firma de un cartucho
4002  E4 40        INIT = 0x40E4
4004  00 00 00 00 00 00   STATEMENT, DEVICE y TEXT a cero
400A  00 x6        relleno
4010  43 44 07 52 FF      "CD" 07 "R" FF, la firma de Konami
4015  C3 2E BE     jp 0xBE2E
```

La BIOS ve el "AB" en 0x4000, mapea el cartucho y salta a INIT. De ahí el
programa no vuelve: **INIT instala un salto a 0x4018 en el gancho H.KEYI y se queda
en un bucle de dos bytes**. El juego entero corre dentro de la interrupción, igual que en
los Konami de 1984.

La RAM va de 0xE000 a 0xF0FF —INIT la borra entera— con la pila en 0xF0F0, y
en F0F1, F0F2 y F0F3 vive la **sombra del mapper**: qué página hay puesta en
cada ventana. Hace falta porque la interrupción entra en cualquier momento y
tiene que poder devolver el mapeo tal como se lo encontró.

### La interrupción, con dos candados y un freno

La interrupción hace el sonido y llama a la lógica del juego. El problema es
que **la lógica puede tardar más de un fotograma**, y las rutinas de cambio de
banco acaban en `ei`, así que la interrupción vuelve a entrar mientras la
lógica sigue corriendo. De ahí tres mecanismos:

- **bit 1 de E1C5**: ya hay una interrupción dentro de otra, la de fuera se va
  sin tocar nada.
- **bit 0 de E1C5**: la lógica está en curso; la interrupción hace su parte de
  sonido y se va, de modo que el sonido nunca se para aunque el juego se
  atragante.
- **F0FC**: cuenta interrupciones. En la demo y en la carrera la lógica no da
  un paso hasta que haya **tres**, y al darlo pone la cuenta a cero.

Eso último es un reloj fijo: la carrera avanza a un paso de cada tres
interrupciones pase lo que pase con lo que tarde el código.

### La pantalla

SCREEN 2, con los ocho registros que escribe 0x4317 desde la tabla de 0x4328:

| registro | valor | qué dice |
|---|---|---|
| R0 | 0x02 | modo gráfico 2 |
| R1 | 0xE2 | 16 K, pantalla e interrupción encendidas, sprites de 16 × 16 |
| R2 | 0x0E | tabla de nombres en 0x3800 |
| R3 | 0x7F | tabla de color en 0x0000 |
| R4 | 0x07 | tabla de patrones en 0x2000 |
| R5 | 0x76 | atributos de sprite en 0x3B00 |
| R6 | 0x03 | patrones de sprite en 0x1800 |
| R7 | 0xE4 | tinta 14 sobre fondo 4 |

En SCREEN 2 la pantalla está partida en tres tercios de ocho filas y cada
tercio tiene sus propios 256 patrones. El cargador de tiles del cartucho carga
en los tres a la vez: el registro de una lista trae tres bits —uno por tercio—
y el mismo dibujo se descomprime tantas veces como tercios pida.

La tabla de nombres no se escribe directa. El juego lleva **dos buffers de 1 KB
en RAM**, uno por jugador (0xE400 y 0xEC00), que son mapas circulares de 32 × 32
casillas: la pista se pinta ahí y se vuelca a la VRAM. Que sean circulares es lo
que permite que el scroll no tenga que mover nada: solo cambia por qué fila se
empieza a leer.

### El sonido

Dos aparatos a la vez: el **PSG** de la máquina y el **SCC** del propio
cartucho, que da cinco canales más con forma de onda programable. El
reproductor vive en la página 13 y corre una vez por interrupción.

Escribir en el SCC no es gratis: hay que mapear la página 0x3F en 0x8000,
escribir, y devolver la 2. Por eso el reproductor no escribe los quince valores
de los cinco canales en cada interrupción: los **compara con una copia** que
guarda en RAM y solo manda al chip los que han cambiado.

## El código

### Qué hay en cada página

De las dieciséis páginas, seis llevan código y diez son datos:

| página | qué es |
|---|---|
| 0 | fija en 0x4000: cabecera, interrupción, mapper, mandos, cargador de tiles, pista, boxes, presentación |
| 1 | menús, fichas de coche, ranking, HUD, salida, contraseña |
| 2 | física del coche, estados, sonido del motor, objetos, final |
| 3 | los rivales: parrilla, adelantamientos, choques, tipos |
| 4 | listas de tiles y de sprites |
| 5, 7, 10, 11, 14 | gráficos y metatiles |
| 6, 8, 9, 12 | dibujos, textos y tablas |
| 13 | el reproductor de sonido |
| 15 | flujos de la presentación y una partida grabada |

El desensamblado saca **un listado por página**, cada uno con su `org`, y
`make verify` reensambla las dieciséis y las concatena: tiene que salir la ROM
entera, byte a byte.

### La pista

La pista de cada circuito es una **secuencia de piezas**. Cada entrada de la
secuencia son dos bytes —el número de pieza y unos flags— y un 0xFF cierra la
vuelta.

Una pieza son **24 bytes**: tres filas de ocho metatiles. Cada metatile son 4 × 4
tiles, o sea 16 bytes, así que una pieza mide doce filas de tiles de alto y
ocupa el ancho entero de la pantalla.

La posición en la pista es un contador de **32 bits que baja** —la pista viene
hacia el jugador—, y cada 0x800 es una fila de ocho píxeles. A las doce filas se
agota la pieza y se pasa a la siguiente.

Dos detalles que se ven al leer el código:

- la fila del metatile se lee **al revés** (3 menos la fila), porque el dibujo
  avanza hacia abajo mientras la pista sube;
- la columna por la que se empieza a leer la fila de metatiles **gira módulo
  8**, y eso es lo que hace que la pista se desplace de lado: el bit 6 del
  segundo byte de la pieza dice que hay desplazamiento y los seis de abajo,
  cuánto.

Los carteles y adornos del borde no van en el dibujo de las piezas: van en una
lista aparte por circuito, ordenada por posición, con tres bytes por entrada
—la pieza en los doce bits altos, la fila en los cuatro bajos, y el dibujo—.
Como está ordenada, basta un índice que avanza y no vuelve.

### El cargador de tiles

Nada se copia a la VRAM tal cual. Todos los gráficos pasan por un cargador que
recorre listas de la página 4. Un registro de lista son **seis bytes**:

```
flags | tile | puntero a los patrones | puntero a los colores
```

y los flags dicen de dónde sale el dibujo y qué hacer con él:

| bits | qué dicen |
|---|---|
| 2-1 | grupo de páginas donde está el dibujo: 4, 7, 0x0A o 0x0D |
| 3 | voltear el tile de arriba abajo |
| 4 | espejarlo de izquierda a derecha |
| 5, 6, 7 | a qué tercios de pantalla va |

Al otro lado de los punteros no hay bytes sueltos: hay un **RLE que se
descomprime directamente a la VRAM**, de ocho en ocho bytes, con el tile de paso
en RAM. Los códigos son 00 acaba, 01-7F repite el byte siguiente n veces, 80 no
hace nada y 81-FF copia n bytes tal cual. El espejo y el volteo se hacen ahí,
con el tile ya montado y antes de soltarlo: salen gratis.

Además de registros, una lista puede traer **órdenes**:

| orden | qué hace |
|---|---|
| 0x10 | copia los 16 bytes que van detrás a una variable |
| 0x11, 0x15, 0x19, 0x1D | escriben una palabra en una de cuatro ranuras |
| 0x12 | nada (y sin avanzar el puntero: ninguna lista la usa) |
| 0x13 | mete una lista dentro de otra |
| 0x17 | carga un recurso de la tabla de 85 |

Y hay un modo por filas: cargando **una fila de píxeles de cada tile por vez**,
con una espera en medio, el dibujo aparece de arriba abajo en vez de salir de
golpe. Eso es el efecto de entrada del panel.

### Los sprites

Los atributos no se escriben directos: hay una copia en RAM de 32 sprites × 4
bytes que se vuelca al VDP en cada repintado. En los fotogramas impares se
vuelca **al revés**, del 29 al 0, con los dos últimos aparte: es la rotación de
prioridad que hace parpadear a los sprites que sobran de los cuatro por línea
en vez de borrarlos.

Cada coche son dos sprites en la misma posición: el patrón y el patrón más
cuatro, con colores distintos. En un TMS9918 esa es la manera de tener una
figura de dos tintas.

El fotograma del coche sale del ángulo, repartido en dieciséis sectores. De F3
para arriba los coches llevan cinco fotogramas más —las ruedas girando— y en las
categorías de abajo no: esos coches no las enseñan.

### Los rivales

Cada jugador lleva cinco rivales, fichas de 0x38 bytes, y **cada uno se atiende
un fotograma de cada ocho**: su turno está escrito en su propia ficha, así que
los cinco no caen nunca en el mismo fotograma.

Un rival mira la pista que tiene por delante —a 0xE8 y a 0x98 píxeles— leyendo
tres casillas de la fila, y de ahí saca dos cosas: si viene curva, y por dónde
hay hueco. Si viene curva, a su velocidad base se le resta lo que diga una de
tres listas, de la frenada más suave a la más dura.

Los choques entre coches se reparten como un choque elástico a medias: la
velocidad nueva de cada uno es la media de las dos, más o menos la cuarta parte
de la diferencia por el eje largo y la octava por el corto.

En la parrilla el jugador 1 sale **tercero** y el 2 **cuarto**, pero la
clasificación es más larga que los seis coches que se ven: a la plaza se le suma
el número de coches que en esa carrera van por delante sin verse, que en la
primera son 20. De ahí que se empiece el 23.

### El sonido

El reproductor de la página 13 corre una vez por interrupción y atiende dos
aparatos: el PSG de la máquina y el SCC del cartucho.

Del PSG escribe los tres canales con su periodo y su volumen, el periodo del
ruido, los tres registros de envolvente y el mezclador. Del SCC, los cinco
canales, sus formas de onda de 32 bytes y su propio mezclador.

Lo caro del SCC es llegar a él: hay que mapear la página 0x3F en 0x8000,
escribir y devolver la 2. Por eso el reproductor lleva una **copia en RAM de los
quince valores** y compara uno a uno; solo los que han cambiado se marcan y solo
esos se escriben. Son quince trozos calcados de siete instrucciones, escritos a
mano y sin bucle: más largos, pero sin cuentas de índices.

Los efectos de las partituras son envolventes por software: dos fases de
volumen, un vibrato de cuatro tramos y un deslizamiento de nota, todo escrito en
la propia partitura como órdenes.
