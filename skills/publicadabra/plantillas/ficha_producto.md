# Product sheet

It keeps everything known about a product, once, for use on every platform. If a fact isn't in the sheet, it isn't written in any listing.

The keys (fact names, column names, and list values) are fixed: they have no accents or spaces and are never translated. Facts that end up in the listing (what it is, what it's for, contents, material, colors, finish, care) are saved in the listing's language, Spanish, because the check compares them with the text. Pending questions and where each fact came from go in the person's language.

## 1. How it's saved

A single text file, which the person saves and hands over again next time:

1. `# datos_del_negocio`: once, at the very top.
2. `# ficha P01 · (name)`: one per product. The code is the letter P and a number of two or more digits; it's never repeated and never changes. Below it go its table of facts, `## variantes`, and `## fotos`.

Each table of facts has four columns:

| Column | What goes in it | Required | Example |
|---|---|---|---|
| `dato` | The key, exactly as it appears in sections 2 and 3 | yes | `material` |
| `valor` | The fact. If it's missing, the pending question. If there are two versions that contradict each other, both of them and where each one came from | yes | PLA |
| `de_donde_salio` | The exact place: which column, which photo, which answer and from what day. In the examples, `(today's date)` is replaced with the real date | yes | spreadsheet, Description column |
| `estado` | One of the five below | yes | `leido_en_tu_publicacion` |

| `estado` | When it's used |
|---|---|
| `lo_dijo_la_persona` | They answered it in the chat |
| `leido_en_tu_publicacion` | It was in their spreadsheet, their store, or the text they pasted |
| `visto_en_la_foto` | It can be seen in one of their photos. Material, measurements, and age never come from a photo: ask for them |
| `FALTA` | It isn't known, there are two versions that contradict each other, or it hasn't been asked yet because no chosen platform needs it (in that case, the value is `sin_preguntar`). Nothing in that row is used in a listing |
| `no_aplica` | The question doesn't apply to this product, on any platform: the age, if it isn't for play |

**If two facts contradict each other,** the row stays like this until the person answers:

| dato | valor | de_donde_salio | estado |
|---|---|---|---|
| medidas | 12 cm (short description) or 14 cm (description): which one is it? | spreadsheet, Short description and Description columns | FALTA |

- **No row is deleted or left empty.** A fact nobody knows is `FALTA`; one that doesn't apply is `no_aplica`. If the person adds a platform, go over the `sin_preguntar` rows.
- **The sheet never carries** passwords, customer data, orders, or addresses.
- **Measurements go in centimeters and weight in kilos or grams,** with the unit written out.

## 2. Business details

| Fact | What goes in it | Required | Example |
|---|---|---|---|
| `pais_de_venta` | Where they sell: `argentina`, `mexico`, `chile`, `colombia`, `peru`, or `uruguay` | yes | `argentina` |
| `pais_de_despacho` | Where they ship from. If it's the same, repeat it | yes | `argentina` |
| `paginas` | Chosen platforms, separated by commas, with the name of their file: `mercadolibre`, `tiendanube`, `shopify`, `woocommerce`, `google`, `meta_whatsapp`, `facebook_marketplace`, `amazon_mexico` | yes | `mercadolibre, woocommerce` |
| `tipo_de_vendedor` | `fabrica`, `revende`, or `las_dos` | yes | `fabrica` |
| `trato` | The form of address in the listing: `vos` in Argentina and Uruguay, `tu` in the others | yes | `vos` |
| `nombre_del_negocio` | The name they sell under | yes | Taller Ejemplo |
| `ubicacion` | City or neighborhood. Never the address | only if the platform asks for it | Rosario |

## 3. Product facts

"Only if the platform asks for it" means that some chosen platform has a `completar` rule for that fact. The Question column names the topic used to ask for it; the ones with an asterisk are asked at the end, and only if they're needed.

| Fact | What goes in it | Required | Example | Question |
|---|---|---|---|---|
| **What it is** | | | | |
| `nombre` | What it is, in a few words | yes | Maceta con plato | Use |
| `para_que_sirve` | What the buyer uses it for | yes | Plantas chicas de interior | Use |
| `para_quien` | Who uses it, if it matters: women, men, or anyone, and what age. If it isn't for play, the age goes here and not in `edad` | no | Adultos | Use. If a platform requires it, Who it's for * |
| `que_incluye` | Everything the buyer receives | yes | 1 maceta y 1 plato | Contents |
| `no_incluye` | What can be seen in the photo and isn't included, each thing by its name: "la planta" (the plant), "el cajón" (the drawer). Never "what appears in the picture": that photo may not be used. If there's nothing, `nada` | yes | La planta | Contents |
| `cantidad` | Units sold together | yes | 1 | Contents |
| `condicion` | `nuevo`, `usado`, or `reacondicionado` | only if the platform asks for it | `nuevo` | Condition * |
| `categoria` | The one they already use in their store. If they didn't say, `FALTA`: don't put the one you think fits | no | Hogar > Macetas | Category * |
| **What it's like** | | | | |
| `material` | What it's made of | yes | PLA | Material |
| `fabricacion` | How it's made | no | Impresa en 3D | Material |
| `forma` | Style or shape they want mentioned | no | Geométrica | Use |
| `colores` | The ones for sale | yes | Blanco, negro, terracota | Variants |
| `tiene_variantes` | `si` or `no`. With `si`, fill in the table in section 4 | yes | `si` | Variants |
| `medidas` | Height x width x depth, in cm | yes | 12 x 12 x 12 cm | Measurements |
| `medidas_detalle` | Whether it was measured or calculated, and which part | yes | Medido, sin el plato | Measurements |
| `peso` | Weight of the product alone, without the box | only if the platform asks for it | 180 g | Package |
| `terminacion` | What the surface is like | no | Mate, con líneas de capa a la vista | Finish * |
| `cuidados` | How it's cleaned or stored | no | Limpiar con un paño húmedo | Care * |
| `usos_con_riesgo` | What it will be in contact with: `comida`, `calor`, `agua`, `electricidad`, `peso`, separated by commas, or `ninguno` | yes | `agua` | Limits |
| `como_se_probo` | What test they did and what happened, or `no_se_probo` | if there's a risky use | `no_se_probo` | Limits |
| `para_que_no_sirve` | What shouldn't be done with the product | if there's a risky use | No dejar al sol fuerte | Limits |
| **Whose it is** | | | | |
| `fabricado_o_reventa` | `lo_fabrico` or `lo_revendo` | yes | `lo_fabrico` | Comes from `tipo_de_vendedor`; if it's `las_dos`, ask per product * |
| `marca` | The product's brand, or the business name if they make it. If there's none, `sin_marca` | yes | Taller Ejemplo | Own brand |
| `modelo` | Model name or number | no | Prisma | Own brand |
| `codigo_de_barras` | The digits, without spaces, or `no_tiene`. Never made up | yes | `no_tiene` | Barcode |
| `codigo_propio` | The code they identify it with (SKU) | only if the platform asks for it | MAC-PRISMA | Barcode |
| `codigo_fabricante` | The manufacturer's code (MPN), if there is one. If the person makes it, their `codigo_propio` works. If each variant has its own, it also goes in `cambia` | only if the platform asks for it | MAC-PRISMA | Barcode |
| `pais_de_origen` | Where it was made | only if the platform asks for it | Argentina | Country of origin * |
| **Permissions** | | | | |
| `quien_lo_diseno` | `la_persona`, or the name of whoever made the design | if they make it | `la_persona` | Design |
| `licencia` | `propia` if the design is theirs; if not, the exact name of the license | if they make it | `propia` | Design |
| `licencia_link` | Link to the model or the license | if the design is someone else's | `no_aplica` | Design |
| `permiso_del_autor` | `no`, or `si:` and what day and how. If it has an end date or a cap, that too. It only counts if it's in writing | if the design is someone else's | si: email of (date) | Design |
| `prueba_guardada` | `no`, or `si:` and what they saved: a screenshot of the license, a receipt, an email | if the design is someone else's | si: screenshot of the license | Design |
| `marcas_o_personajes` | Characters, crests, or logos that appear: `ninguno`; `propio:` and which one; or `ajeno:` and which one. In a resale, the factory brand goes in `marca` and doesn't count here | yes | `ninguno` | Brands |
| `permiso_de_la_marca` | Written authorization from the owner of the character or brand: `no`, or `si:` and from whom | if there's anything that isn't theirs | si: letter from the owner, (date) | Brands |
| `para_jugar` | `si` or `no`: whether it's for kids to play with | yes | `no` | Kids |
| `edad` | From what age, with the word "desde" and the number | if it's for play | Desde 4 años | Kids |
| `papel_ensayo` | Test report or certificate for the toy: `no`, or `si:` and the number | if it's for play | `no` | Kids |
| `papel_declaracion` | Sworn declaration for the toy: `no`, or `si:` and the date | if it's for play | `no` | Kids |
| `papel_qr` | Mark with a QR code on the toy or the packaging: `no`, or `si:` and where | if it's for play | `no` | Kids |
| `papel_otros` | Another test report or certificate, and what it backs up: `no`, or `si:` and which one | no | `no` | Limits |
| **Sale** | | | | |
| `precio` | Number and three-letter currency. The person decides it. If it changes with the variant, `segun_variante` | yes | 15000 ARS | Price |
| `precio_oferta` | Same as the price, if there's a sale | no | `no_aplica` | Price |
| `disponibilidad` | `en_stock` or `a_pedido` | yes | `a_pedido` | Delivery |
| `stock` | Units ready | if it's in stock | 8 | Delivery |
| `dias_de_despacho` | Days until they ship it | yes | 3 | Delivery |
| `paquete_peso` | Weight with the package closed. It isn't the same as `peso` | only if the platform asks for it | 0.35 kg | Package |
| `paquete_medidas` | Height, width, and depth of the closed package, in that order and with the name of each side | only if the platform asks for it | 16 cm de alto x 16 cm de ancho x 16 cm de profundidad | Package |
| `garantia` | The warranty they give. If it's less than their country's law, or they don't give one, the text in `temas/garantia.md` | only if the platform asks for it | 6 meses por fallas | Warranty * |
| `link_producto` | Address of the product in their own store | only if the platform asks for it | https://example.com/maceta | Link * |
| **Words** | | | | |
| `como_lo_llaman` | Words their customers use | no | Macetero, portamaceta | Words * |
| `no_decir` | What the person doesn't want it to say | no | Barato | Words * |

**Facts that aren't in the list** (capacity, voltage, compatibility): add them at the end with `otro_` in front. Example: `otro_capacidad`, 500 ml. Ask for them only if a chosen platform requires them.

- **Size:** if there's more than one, it goes in the variants table. If there's only one, it's `otro_talle`. Google requires it (`GG-87`) and so does the Meta catalog in Mexico (`MW-47`), for clothing and footwear.
- **Free shipping:** it's `otro_envio_sin_cargo`, with `si` or `no`. The person decides. It's needed only if the Tiendanube spreadsheet is imported (`TN-48`).
- **Availability in the store:** it's `otro_disponibilidad_en_la_tienda`, with what the product page shows: in stock, out of stock, preorder, or made to order. It's needed only if Google was chosen and the product is made or ordered once someone buys it (`GG-53`).
- **Age range:** if the platform gives a list and the age fits more than one value, the one the person chooses is `otro_rango_de_edad`. This happens on Tiendanube (`TN-28`).
- **Hecho a Mano (Handmade):** it's `otro_hecho_a_mano`, with `si` or `no`. It says whether Amazon has already accepted the person into that program, as `preguntas.md` explains. It's needed only if Amazon Mexico was chosen and the person makes the product. It never goes in `categoria`.
- **Patents and registered designs:** the sheet doesn't ask about them, because no rule uses that fact. Amazon prohibits copying them, and that's left to check by hand (`AM-102`).

## 4. Variants

Only if `tiene_variantes` is `si`. One row per combination that's sold. A cell with no information gets `FALTA`.

| Column | What goes in it | Required | Example |
|---|---|---|---|
| `variante` | `v1`, `v2`, in order | yes | `v1` |
| `opcion_1` | What changes (color, size, measurement) and its value, with a colon | yes | Color: Blanco |
| `opcion_2`, `opcion_3` | The same, if something else changes. If not, `no_aplica` | yes | `no_aplica` |
| `codigo_propio` | A different one for each variant | yes | MAC-PRISMA-BLA |
| `codigo_de_barras` | That variant's, or `no_tiene` | yes | `no_tiene` |
| `precio` | Number and currency | yes | 15000 ARS |
| `stock` | Units, or `a_pedido` | yes | `a_pedido` |
| `cambia` | Other facts that differ in this variant: fact, equals sign, and value, separated by semicolons. If there are none, `nada` | yes | peso = 210 g; codigo_fabricante = MAC-PRISMA-BLA |
| `de_donde_salio`, `estado` | As in section 1 | yes | `lo_dijo_la_persona` |

## 5. Photos

One row per photo or video the person already has. If they have none, a single `foto_1` row with status `FALTA`.

| Column | What goes in it | Required | Example |
|---|---|---|---|
| `foto` | `foto_1`, `foto_2`; videos, `video_1` | yes | `foto_1` |
| `archivo` | File name | yes | maceta_01.jpg |
| `que_muestra` | What can be seen, with the number of units | yes | 1 maceta blanca con su plato, de frente |
| `variante` | Which one it shows, or `todas` | yes | `v1` |
| `origen` | `real`, `retocada_con_ia`, or `hecha_con_ia`. A rendering from the design program is noted in `que_muestra` and doesn't count as `real` | yes | `real` |
| `persona_en_la_foto` | `no`, `real`, or `creada_con_ia` | yes | `no` |
| `de_quien_es` | `propia`, `con_permiso`, or `ajena` | yes | `propia` |
| `se_usa` | `si`, or `no:` and the reason. A rejected photo stays on the list so it isn't used again | yes | no: shows 6 and 4 are sold |
| `link` | Public address of the photo, if it has to be imported with a spreadsheet. If not, `no_aplica` | yes | `no_aplica` |
| `de_donde_salio`, `estado` | As in section 1 | yes | `lo_dijo_la_persona` |

## 6. Full example

> MADE-UP EXAMPLE: product, brand, and price invented to show the format. The values are in Spanish because they go into the listing.

```
# datos_del_negocio

| dato | valor | de_donde_salio | estado |
|---|---|---|---|
| pais_de_venta | argentina | answer from (today's date) | lo_dijo_la_persona |
| pais_de_despacho | argentina | answer from (today's date) | lo_dijo_la_persona |
| paginas | mercadolibre, woocommerce | answer from (today's date) | lo_dijo_la_persona |
| tipo_de_vendedor | fabrica | answer from (today's date) | lo_dijo_la_persona |
| trato | vos | from the country of sale | lo_dijo_la_persona |
| nombre_del_negocio | Taller Ejemplo | answer from (today's date) | lo_dijo_la_persona |
| ubicacion | sin_preguntar | no chosen platform asks for it | FALTA |

# ficha P01 · Maceta con plato

| dato | valor | de_donde_salio | estado |
|---|---|---|---|
| nombre | Maceta con plato | spreadsheet, Name column | leido_en_tu_publicacion |
| para_que_sirve | Plantas chicas de interior | spreadsheet, Description column | leido_en_tu_publicacion |
| para_quien | no_aplica | it works for anyone | no_aplica |
| que_incluye | 1 maceta y 1 plato | answer from (today's date) | lo_dijo_la_persona |
| no_incluye | La planta | answer from (today's date) | lo_dijo_la_persona |
| cantidad | 1 | answer from (today's date) | lo_dijo_la_persona |
| condicion | nuevo | answer from (today's date) | lo_dijo_la_persona |
| categoria | Hogar > Macetas | spreadsheet, Categories column | leido_en_tu_publicacion |
| material | PLA | spreadsheet, Description column | leido_en_tu_publicacion |
| fabricacion | Impresa en 3D | spreadsheet, Description column | leido_en_tu_publicacion |
| forma | Geométrica | spreadsheet, Description column | leido_en_tu_publicacion |
| colores | Blanco, negro, terracota | spreadsheet, Attribute 1 value(s) column | leido_en_tu_publicacion |
| tiene_variantes | si | spreadsheet, 3 rows | leido_en_tu_publicacion |
| medidas | 12 x 12 x 12 cm | answer from (today's date) | lo_dijo_la_persona |
| medidas_detalle | Do the 12 cm include the saucer? Did you measure it, or is it a calculation? | it isn't in the spreadsheet | FALTA |
| peso | sin_preguntar | no chosen platform asks for it | FALTA |
| terminacion | Mate | answer from (today's date) | lo_dijo_la_persona |
| cuidados | Limpiar con un paño húmedo | answer from (today's date) | lo_dijo_la_persona |
| usos_con_riesgo | agua | answer from (today's date) | lo_dijo_la_persona |
| como_se_probo | no_se_probo | answer from (today's date) | lo_dijo_la_persona |
| para_que_no_sirve | No dejar al sol fuerte | answer from (today's date) | lo_dijo_la_persona |
| fabricado_o_reventa | lo_fabrico | answer from (today's date) | lo_dijo_la_persona |
| marca | Taller Ejemplo | answer from (today's date) | lo_dijo_la_persona |
| modelo | Prisma | spreadsheet, Name column | leido_en_tu_publicacion |
| codigo_de_barras | no_tiene | answer from (today's date) | lo_dijo_la_persona |
| codigo_propio | MAC-PRISMA | spreadsheet, SKU column | leido_en_tu_publicacion |
| codigo_fabricante | sin_preguntar | no chosen platform asks for it | FALTA |
| pais_de_origen | sin_preguntar | no chosen platform asks for it | FALTA |
| quien_lo_diseno | la_persona | answer from (today's date) | lo_dijo_la_persona |
| licencia | propia | answer from (today's date) | lo_dijo_la_persona |
| licencia_link | no_aplica | the design is their own | no_aplica |
| permiso_del_autor | no_aplica | the design is their own | no_aplica |
| prueba_guardada | no_aplica | the design is their own | no_aplica |
| marcas_o_personajes | ninguno | answer from (today's date) | lo_dijo_la_persona |
| permiso_de_la_marca | no_aplica | nothing belongs to anyone else | no_aplica |
| para_jugar | no | answer from (today's date) | lo_dijo_la_persona |
| edad | no_aplica | it isn't for play | no_aplica |
| papel_ensayo | no_aplica | it isn't for play | no_aplica |
| papel_declaracion | no_aplica | it isn't for play | no_aplica |
| papel_qr | no_aplica | it isn't for play | no_aplica |
| papel_otros | no | answer from (today's date) | lo_dijo_la_persona |
| precio | 15000 ARS | spreadsheet, Regular price column | leido_en_tu_publicacion |
| precio_oferta | no_aplica | there's no sale | no_aplica |
| disponibilidad | a_pedido | answer from (today's date) | lo_dijo_la_persona |
| stock | no_aplica | it's made to order | no_aplica |
| dias_de_despacho | 3 | answer from (today's date) | lo_dijo_la_persona |
| paquete_peso | 0.35 kg | answer from (today's date) | lo_dijo_la_persona |
| paquete_medidas | 16 cm de alto x 16 cm de ancho x 16 cm de profundidad | answer from (today's date) | lo_dijo_la_persona |
| garantia | 6 meses por fallas | answer from (today's date) | lo_dijo_la_persona |
| link_producto | https://example.com/maceta | answer from (today's date) | lo_dijo_la_persona |
| como_lo_llaman | Macetero, portamaceta | answer from (today's date) | lo_dijo_la_persona |
| no_decir | Barato | answer from (today's date) | lo_dijo_la_persona |

## variantes

| variante | opcion_1 | opcion_2 | opcion_3 | codigo_propio | codigo_de_barras | precio | stock | cambia | de_donde_salio | estado |
|---|---|---|---|---|---|---|---|---|---|---|
| v1 | Color: Blanco | no_aplica | no_aplica | MAC-PRISMA-BLA | no_tiene | 15000 ARS | a_pedido | nada | planilla | leido_en_tu_publicacion |
| v2 | Color: Negro | no_aplica | no_aplica | MAC-PRISMA-NEG | no_tiene | 15000 ARS | a_pedido | nada | planilla | leido_en_tu_publicacion |
| v3 | Color: Terracota | no_aplica | no_aplica | MAC-PRISMA-TER | no_tiene | 15000 ARS | a_pedido | nada | planilla | leido_en_tu_publicacion |

## fotos

| foto | archivo | que_muestra | variante | origen | persona_en_la_foto | de_quien_es | se_usa | link | de_donde_salio | estado |
|---|---|---|---|---|---|---|---|---|---|---|
| foto_1 | maceta_01.jpg | 1 maceta blanca con su plato, de frente | v1 | real | no | propia | si | no_aplica | photo they sent on (today's date) | lo_dijo_la_persona |
| foto_2 | maceta_02.jpg | 3 macetas, una de cada color | todas | real | no | propia | si | no_aplica | photo they sent on (today's date) | lo_dijo_la_persona |
```
