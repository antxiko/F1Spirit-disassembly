# What it draws

None of these images is a screenshot: they are drawn from the ROM by <code>tools/imagenes_web.py</code>.

![The title screen, built with the steps of MONTA_PRESENTACION (0x5CB5): tiles 16 to 58 from p15 0xB777, the tile list at 0x6D34 -which mixes six-byte records with 0x17 orders that pull from the table of 85 resources- and the picture at p08 0x8280, decompressed with the buffer RLE at p01 0x637A, which on top of copying and repeating can write runs of ascending and descending tile numbers. The colours are the ones the fade at 0x5E4A leaves behind: on an MSX1 there is no palette to touch, so the picture appears by painting the tile colours one at a time.](imagenes/titulo.png)

*The title screen, built with the steps of MONTA_PRESENTACION (0x5CB5): tiles 16 to 58 from p15 0xB777, the tile list at 0x6D34 -which mixes six-byte records with 0x17 orders that pull from the table of 85 resources- and the picture at p08 0x8280, decompressed with the buffer RLE at p01 0x637A, which on top of copying and repeating can write runs of ascending and descending tile numbers. The colours are the ones the fade at 0x5E4A leaves behind: on an MSX1 there is no palette to touch, so the picture appears by painting the tile colours one at a time.*

![The start of the RALLY track, drawn by following the cartridge's own chain: the sequence of pieces, their metatiles and the tiles from the three banks.](imagenes/circuito_rally.png)

*The start of the RALLY track, drawn by following the cartridge's own chain: the sequence of pieces, their metatiles and the tiles from the three banks.*

![And the fifth race of the championship. Each 32 x 12 tile band is one piece of the sequence.](imagenes/circuito_f1.png)

*And the fifth race of the championship. Each 32 x 12 tile band is one piece of the sequence.*

![The 21 minimap outlines, integrated from their paths of signed nibbles. All 21 close: the deltas add up to zero on both axes.](imagenes/minimapas.png)

*The 21 minimap outlines, integrated from their paths of signed nibbles. All 21 close: the deltas add up to zero on both axes.*
