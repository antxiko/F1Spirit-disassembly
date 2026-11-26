# Lo que dibuja

Ninguna de estas imágenes es una captura: se dibujan desde la ROM con <code>tools/imagenes_web.py</code>.

![La pantalla del título, montada con los pasos de MONTA_PRESENTACION (0x5CB5): los tiles 16 a 58 desde p15 0xB777, la lista de tiles de 0x6D34 -que mezcla registros de seis bytes con ordenes 0x17 que tiran de la tabla de 85 recursos- y el dibujo de p08 0x8280, descomprimido con el RLE de buffer de p01 0x637A, que además de copiar y repetir sabe escribir series de tiles crecientes y decrecientes. Los colores son los que deja el desvanecido de 0x5E4A al acabar: en un MSX1 no hay paleta que tocar, así que el dibujo aparece pintando los colores tile a tile.](../imagenes/titulo.png)

*La pantalla del título, montada con los pasos de MONTA_PRESENTACION (0x5CB5): los tiles 16 a 58 desde p15 0xB777, la lista de tiles de 0x6D34 -que mezcla registros de seis bytes con ordenes 0x17 que tiran de la tabla de 85 recursos- y el dibujo de p08 0x8280, descomprimido con el RLE de buffer de p01 0x637A, que además de copiar y repetir sabe escribir series de tiles crecientes y decrecientes. Los colores son los que deja el desvanecido de 0x5E4A al acabar: en un MSX1 no hay paleta que tocar, así que el dibujo aparece pintando los colores tile a tile.*

![El principio del circuito de RALLY, pintado siguiendo la cadena del cartucho: la secuencia de piezas, sus metatiles y los tiles de los tres bancos.](../imagenes/circuito_rally.png)

*El principio del circuito de RALLY, pintado siguiendo la cadena del cartucho: la secuencia de piezas, sus metatiles y los tiles de los tres bancos.*

![Y el de la quinta carrera del mundial. Cada franja de 32 x 12 tiles es una pieza de la secuencia.](../imagenes/circuito_f1.png)

*Y el de la quinta carrera del mundial. Cada franja de 32 x 12 tiles es una pieza de la secuencia.*

![Los 21 trazados del minimapa, integrados desde sus caminos de nibbles con signo. Los 21 cierran: la suma de los desplazamientos es cero en los dos ejes.](../imagenes/minimapas.png)

*Los 21 trazados del minimapa, integrados desde sus caminos de nibbles con signo. Los 21 cierran: la suma de los desplazamientos es cero en los dos ejes.*
