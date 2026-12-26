# Finished listing

This is what the person copies and pastes, or imports, on a platform. Put together one per product and platform (if the platform has channels and the person uses more than one, one per channel), using only facts from `ficha_producto.md` and the limits in `paginas/`.

The keys (field names, section names, and list values) are fixed: they have no accents or spaces and are never translated. The title after the middle dot (`·`) is the name on the person's screen. The texts for the buyer go in the language of the country where they sell, and the questions and warnings in the person's language.

## 1. Parts, always in this order

1. `# publicacion P01 · (nombre) · (página)`
2. Header table (section 2)
3. One block per field, in the order of that platform's screen (sections 3 and 4)
4. The closing sections (section 5)

If it's `FRENADA`, only the title, the header, and `## motivo_del_freno` go in.

If they're saved as files, they use these names. The listing, the sheet, the spreadsheet to import, and the tracking sheet go in the same folder:

| File | What it's called | Example |
|---|---|---|
| The listing | Code, platform, and country. If there's a channel, it's added at the end | `P01_mercadolibre_argentina.md`, `P01_meta_whatsapp_mexico_whatsapp_business.md` |
| The sheet | Always the same. There's only one, with the business details and all the products | `ficha.md` |
| The spreadsheet to import | Code, platform, and the word `importar`. If it has more than one product, `productos` instead of the code | `P01_shopify_importar.csv`, `P01_google_importar.tsv` |
| The copy of the spreadsheet the person brought | The name it came with, untouched | `productos_export.csv` |
| The tracking sheet | Always the same | `planilla_de_control.csv` |

**Only in this repository's examples** (`ejemplos/salidas/`), two comments read by `tools/probar.sh` go before the title. They don't go in a person's listing.

- `<!-- fotos: ../../productos/P01_maceta/fotos -->`: the folder where the photos are, counted from the listing. There's only one. If the photos are in two folders, name the product's folder, which contains both: `../../productos/P06_organizadores`. In `archivo` goes the path from there, `fotos_vuelta_2/organizadores_02.jpg`, written the same way in the listing and in the sheet.
- `<!-- ficha: ficha.md -->`: which sheet is its own. It's needed only if the folder has more than one sheet for that product.

## 2. Header

A two-column table, `dato` and `valor`.

| Fact | What goes in it | Required | Example |
|---|---|---|---|
| `producto` | The sheet's code | yes | `P01` |
| `pagina` | Name of the platform's file, without `.md` | yes | `mercadolibre` |
| `canal` | One of that platform's `canales`, the one the person uses. If there are none, `no_tiene` | yes | `no_tiene` |
| `pais` | The `pais_de_venta` from the business details | yes | `argentina` |
| `estado` | One of the three below | yes | `LISTA_PARA_PEGAR` |
| `forma_de_carga` | `pegar` or `importar` | yes | `pegar` |
| `textos_hechos_por` | `ia`, `persona`, or `ia_y_persona` | yes | `ia` |
| `largo_contado_por` | `programa` or `ia` | yes | `programa` |
| `fecha_de_armado` | Day it was put together, written like `5-ene-2027`. It's today's date, not the one in an example | yes | `(today's date)` |

| `estado` | How it's shown to them | When | What's delivered |
|---|---|---|---|
| `FRENADA` | STOPPED | A `freno` rule is met | No text to paste: only the header and `motivo_del_freno` |
| `FALTA_UN_DATO_TUYO` | NEEDS SOMETHING FROM YOU | Nothing stops it, but a sheet fact that's required for that platform is `FALTA`, a field the platform requires is empty, or the photo they have doesn't meet one of the platform's `obligatoria` rules | The fields that can already be written, and the questions in `falta`. If a photo is missing, all the texts go, along with its image prompt already written |
| `LISTA_PARA_PEGAR` | READY TO PASTE | Nothing stops it, nothing is missing, and no `ERROR` is left | Everything. Warnings go in `confirmar_antes_de_pegar` |

If two apply, the one higher up in the table wins.

## 3. A field's block

It starts with `### (key) · (name on the screen)`. Below it, these lines:

| Line | What goes in it | Required | Example |
|---|---|---|---|
| `accion` | `pegar`, `elegir`, or `subir` | yes | `pegar` |
| `largo` | How long it is and the limit, with the rule's `id` and its level if it isn't `oficial`. With no limit, only how long it is. The check reads this line: the unit stays as `caracteres`, `palabras`, or `bytes` | if a text is pasted | 54 de 60 caracteres (ML-01, sin_confirmar) |
| `sale_de` | Facts from the sheet that were used, separated by commas | yes | `nombre, material` |
| `aviso_ia` | What has to be marked, according to the `aviso_ia` rule | if there's a rule | use the structured_title column |
| `valor` | What to choose on the screen | if the action is `elegir` | La categoría más específica |

- **If the action is `pegar`,** the text goes alone, in a block for copying, with nothing else inside.
- **A field that repeats** gets one block each, with a number: `vineta_1`, `vineta_2`, `foto_1`, `foto_2`.
- **If the fact is missing,** the block for copying says `FALTA` and the question goes in `falta`.
- **If an AI counted the length without a program,** it writes 10% below the limit and warns: "I counted the length myself; it's worth checking the number your screen shows."
- **If the person's screen shows another limit,** use that one: `54 de 80 caracteres (pantalla de la persona)`.
- **Every number, material, and measurement** in a text is in the sheet, in a row that isn't `FALTA`. Only exact unit conversions are accepted: 0.35 kg and 350 g, 12 cm and 120 mm.

**`caracteristicas` and `variantes` carry a table** instead of the block for copying or the `valor` line:

- `caracteristicas`: columns `caracteristica` (the name the screen shows), `valor`, and `sale_de`.
- `variantes`: columns `variante`, `opcion_1`, `opcion_2`, `opcion_3`, `codigo_propio`, `codigo_de_barras`, `precio`, `stock`, and `fotos`. At the end, two more: `titulo` and `codigo_fabricante`.

**The last two columns of `variantes`** are filled in if the platform loads each variant separately and asks for that fact in each one, like Google (`GG-08` and `GG-73`). On Amazon Mexico, `titulo`. If not, they get `no_aplica`. A table without those two columns is also valid.

- `titulo`: that variant's full title, with the fact that changes. It follows the same rules as the `titulo` field.
- `codigo_fabricante`: that variant's. It comes from the `cambia` column in the sheet.
- With those columns filled in, the `titulo`, `codigo_fabricante`, `color`, and `foto_1` blocks carry the first variant's. If the spreadsheet also has a row for the whole product, like WooCommerce's, `titulo` and `codigo_fabricante` carry that row's. There's only one `descripcion` and it works for all of them: it doesn't talk about a single color.

**In `fotos`** goes that variant's photo block: `foto_1`, or several separated by commas. If it isn't there yet, still name the block that asks for it. If the platform requires one photo per variant (`GG-38`), a variant without its own doesn't go in the spreadsheet: the check gives an `ERROR`.

**A photo block** replaces `largo` and `valor` with these lines:

| Line | What goes in it | Required | Example |
|---|---|---|---|
| `archivo` | File name, or `FALTA` if it still has to be taken | yes | maceta_01.jpg |
| `que_muestra` | What has to be visible, with the quantity | yes | 1 maceta blanca con su plato |
| `origen` | `real`, `retocada_con_ia`, or `hecha_con_ia`. `foto_1` is never `hecha_con_ia` | yes | `real` |
| `medida` | Width x height, format, and file size. Whatever isn't known, `sin_medir` | yes | 1500x1500, jpg, 0.4 MB |
| `pedido` | The text to improve or create it, in a block for copying, or `no_hace_falta` | yes | `no_hace_falta` |

- **If there's a `pedido`,** the line stays empty and the text goes below, in its block for copying.
- **If the photo still has to be taken,** `archivo` says `FALTA`, `que_muestra` says what has to be visible, `medida` is `sin_medir`, and the photo is requested in `falta`.
- **If the photo they have doesn't meet one of the platform's `obligatoria` rules,** like Amazon's pure white background (`AM-65`), a photo is missing:
  - `archivo` says `FALTA` and `medida`, `sin_medir`. The photo they have stays in the sheet: it may work on other platforms.
  - If a prompt from `fotos/pedidos_de_imagen.md` fixes it, `origen` says `retocada_con_ia` and the `pedido` goes below, already written. If not, ask for a new photo.
  - In `falta` goes the name of the block and which photo to attach: `foto_1`: Can you send me the photo with a pure white background? You make it with maceta_01.jpg and the prompt in `foto_1`.
  - If it's a secondary photo the platform doesn't require, take it out and nothing is missing.
  - If the rule is `recomendada`, is `sin_confirmar`, or isn't in force yet, the photo goes in anyway and it's a warning.

## 4. List of fields

This is the only list of `campo` keys: the rules, the platform files, and the listings all use it. "Depends on the platform" means that platform's `completar` rule decides.

| Field | What goes in it | Required | Example | Comes from |
|---|---|---|---|---|
| **Texts** | | | | |
| `titulo` | What it is and what sets it apart | yes | Maceta con plato, PLA, 12 cm | `nombre`, `material`, `medidas`, `fabricacion`, `forma`, `marca`, `modelo`, `colores` |
| `nombre_de_familia` | The title without what changes between variants, if the screen asks for that instead | depends on the platform | Maceta con plato, PLA | the same ones, without `colores` |
| `titulo_seo` | Title for search engines | depends on the platform | Maceta con plato para interior | `nombre`, `para_que_sirve` |
| `descripcion_corta` | One- or two-sentence summary | depends on the platform | Maceta de PLA con plato incluido | `nombre`, `material`, `que_incluye` |
| `descripcion` | What it is, measurements, material, what's included, uses, care, and delivery | yes | See section 6 | the whole sheet |
| `descripcion_seo` | Summary for search engines | depends on the platform | Maceta de 12 cm con plato | `nombre`, `medidas` |
| `vineta_1`, `vineta_2`… | One fact per bullet | depends on the platform | Material: PLA | the whole sheet |
| `destacados` | What didn't fit in the title, in a single field | depends on the platform | Con plato, terminación mate | `que_incluye`, `terminacion` |
| `terminos_ocultos` | Search terms the buyer doesn't see | depends on the platform | macetero portamaceta | `como_lo_llaman` |
| `etiquetas` | Words separated by commas | depends on the platform | maceta, interior | `nombre`, `como_lo_llaman` |
| **Facts** | | | | |
| `categoria` | The most specific one the screen offers | depends on the platform | Hogar > Macetas | `nombre`, `categoria` |
| `condicion` | New, used, or refurbished | depends on the platform | Nuevo | `condicion` |
| `marca` | The brand, or whatever that platform asks for if there's none | depends on the platform | Taller Ejemplo | `marca` |
| `modelo` | The model | depends on the platform | Prisma | `modelo` |
| `codigo_de_barras` | The sheet's, with the action `pegar`. If there's none, `no_tiene`, with the action `elegir`. Never a made-up one | depends on the platform | `no_tiene` | `codigo_de_barras` |
| `motivo_sin_codigo` | What to mark if there's no code | depends on the platform | Artesanal | `codigo_de_barras`, `fabricado_o_reventa` |
| `codigo_fabricante` | MPN | depends on the platform | MAC-PRISMA | `codigo_fabricante` |
| `codigo_propio` | SKU | depends on the platform | MAC-PRISMA | `codigo_propio` |
| `caracteristicas` | Table with the attributes the person's screen shows. Attributes aren't made up | depends on the platform | Material: PLA | the whole sheet |
| `color`, `material`, `medidas`, `peso` | When the platform asks for them in their own field | depends on the platform | PLA | `colores`, `material`, `medidas`, `peso` |
| `genero`, `edad` | Who it's for, with that platform's values | depends on the platform | Unisex | `para_quien`, `edad` |
| `pais_de_origen` | Where it was made | depends on the platform | Argentina | `pais_de_origen` |
| `variantes` | Table with one row per variant | if there are variants | Color: Blanco | `variantes` table |
| **Sale** | | | | |
| `precio` | The one the person decided, written the way the platform asks | depends on the platform | 15000.00 ARS | `precio` |
| `precio_oferta` | The sale price | depends on the platform | 13500 ARS | `precio_oferta` |
| `stock` | Units | depends on the platform | 8 | `stock` |
| `disponibilidad` | In stock or made to order, with that platform's values | depends on the platform | in stock | `disponibilidad` |
| `dias_de_despacho` | Days until it ships | depends on the platform | 3 | `dias_de_despacho` |
| `garantia` | The one the person gives, never less than their country's law (`temas/garantia.md`) | depends on the platform | 6 meses por fallas | `garantia` |
| `paquete_peso`, `paquete_medidas` | Weight and measurements of the closed package, in the platform's unit | depends on the platform | 0.35 | `paquete_peso`, `paquete_medidas` |
| `ubicacion` | City or neighborhood | depends on the platform | Rosario | `ubicacion` |
| `link_producto` | Address of the product in their own store | depends on the platform | https://example.com/maceta | `link_producto` |
| `url_corta` | End of the address, without accents or spaces | depends on the platform | maceta-con-plato-pla | `nombre`, `material` |
| `visibilidad` | Draft or hidden when the platform allows it | depends on the platform | draft | doesn't come from the sheet |
| **Photos and video** | | | | |
| `foto_1`, `foto_2`… | `foto_1` is the main one, and it's a real photo of the product | yes, `foto_1` | maceta_01.jpg | `fotos` table |
| `texto_alternativo_1`… | What can be seen in the photo with that number | depends on the platform | Maceta blanca con su plato | `que_muestra` |
| `video` | A video of the product | depends on the platform | maceta.mp4 | `fotos` table |

**These keys are used only in the rules,** to talk about several fields at once:

| Key | Meaning |
|---|---|
| `todos_los_textos` | Every field in the Texts group |
| `vineta`, `texto_alternativo` | Each of the bullets, each of the alt texts |
| `foto` | All the photos, including the main one |
| `foto_secundaria` | All except `foto_1` |
| `planilla` | The file that gets imported: rows, format, columns |
| `cuenta` | Caps or requirements of the account, not of the product |

`freno` rules use a fact from the sheet in `campo`, not one from this list. The `a_mano` rules in `temas/` can use either one.

**If a platform asks for a field that isn't here,** its file gives it a new key: lowercase, without accents or ñ, with underscores. It's written down in its section 5, "Order of the fields on the screen", which also says which sheet fact it comes from. If another platform already has a key for the same thing, use that one.

## 5. Closing sections

| Section | What goes in it | Required | Example |
|---|---|---|---|
| `## falta` | One line per fact: the sheet key and the question. If the photo they have doesn't comply, the name of its block, like `foto_1`. If nothing is missing, `nada`. The `sin_preguntar` rows aren't listed | yes, except `FRENADA` | `medidas_detalle`: Do the 12 cm include the saucer? |
| `## confirmar_antes_de_pegar` | One line per warning: the rule's `id`, the field, and what to look at. If there are none, `nada` | yes, except `FRENADA` | `ML-01`, `titulo`: confirm whether the screen accepts 60 |
| `## motivo_del_freno` | The rule's `id`, the sheet fact, the reason, and what would clear it | only if it's `FRENADA` | `LI-01`, `licencia`: it's NC. The author's written permission would clear it |
| `## para_importar` | Name of the filled-in spreadsheet, name of the copy of the original, and how many rows were touched. The headers aren't changed. On Shopify, columns that aren't touched can be removed | only if `forma_de_carga` is `importar` | P01_woocommerce_importar.csv; productos_export.csv; 4 rows |

## 6. Full example

> MADE-UP EXAMPLE: it comes from sheet P01 in `ficha_producto.md`. The listing is in Spanish because it's for Argentina; the questions and warnings are in English because they're for the person.

````
# publicacion P01 · Maceta con plato · Mercado Libre Argentina

| dato | valor |
|---|---|
| producto | P01 |
| pagina | mercadolibre |
| canal | no_tiene |
| pais | argentina |
| estado | FALTA_UN_DATO_TUYO |
| forma_de_carga | pegar |
| textos_hechos_por | ia |
| largo_contado_por | programa |
| fecha_de_armado | (today's date) |

### titulo · Título
- accion: pegar
- largo: 51 de 60 caracteres (ML-01, sin_confirmar)
- sale_de: nombre, fabricacion, material, medidas, forma

```
Maceta con plato geométrica impresa en 3D PLA 12 cm
```

### nombre_de_familia · Nombre de familia (si la pantalla lo pide en lugar del título)
- accion: pegar
- largo: 45 de 60 caracteres (ML-13, sin_confirmar)
- sale_de: nombre, fabricacion, material, forma

```
Maceta con plato geométrica impresa en 3D PLA
```

### categoria · Categoría
- accion: elegir
- sale_de: nombre
- valor: La más específica que ofrezca la pantalla para una maceta

### foto_1 · Foto principal
- accion: subir
- sale_de: foto_1
- archivo: maceta_01.jpg
- que_muestra: 1 maceta blanca con su plato, de frente
- origen: real
- medida: 1500x1500, jpg, 0.4 MB
- pedido: no_hace_falta

### foto_2 · Foto 2
- accion: subir
- sale_de: variantes
- archivo: FALTA
- que_muestra: 1 maceta negra con su plato, de frente
- origen: real
- medida: sin_medir
- pedido: no_hace_falta

### foto_3 · Foto 3
- accion: subir
- sale_de: variantes
- archivo: FALTA
- que_muestra: 1 maceta terracota con su plato, de frente
- origen: real
- medida: sin_medir
- pedido: no_hace_falta

### caracteristicas · Características
- accion: elegir
- sale_de: marca, modelo, material

| caracteristica | valor | sale_de |
|---|---|---|
| Marca | Taller Ejemplo | marca |
| Modelo | Prisma | modelo |
| Material | PLA | material |

### codigo_de_barras · Código universal
- accion: elegir
- sale_de: codigo_de_barras
- valor: no_tiene

### variantes · Variantes
- accion: elegir
- sale_de: variantes

| variante | opcion_1 | opcion_2 | opcion_3 | codigo_propio | codigo_de_barras | precio | stock | fotos | titulo | codigo_fabricante |
|---|---|---|---|---|---|---|---|---|---|---|
| v1 | Color: Blanco | no_aplica | no_aplica | MAC-PRISMA-BLA | no_tiene | 15000 ARS | a_pedido | foto_1 | no_aplica | no_aplica |
| v2 | Color: Negro | no_aplica | no_aplica | MAC-PRISMA-NEG | no_tiene | 15000 ARS | a_pedido | foto_2 | no_aplica | no_aplica |
| v3 | Color: Terracota | no_aplica | no_aplica | MAC-PRISMA-TER | no_tiene | 15000 ARS | a_pedido | foto_3 | no_aplica | no_aplica |

### precio · Precio
- accion: pegar
- largo: 5 caracteres
- sale_de: precio

```
15000
```

### descripcion · Descripción
- accion: pegar
- largo: 397 caracteres
- sale_de: nombre, fabricacion, material, forma, para_que_sirve, medidas, que_incluye, no_incluye, terminacion, colores, cuidados, para_que_no_sirve, dias_de_despacho, garantia

```
Maceta geométrica con plato, impresa en 3D en PLA, para plantas chicas de interior.

Medidas: 12 cm de alto, 12 cm de ancho y 12 cm de profundidad.
Incluye: 1 maceta y 1 plato. La planta no viene.
Terminación: mate.
Colores: blanco, negro y terracota.
Cuidados: limpiar con un paño húmedo. No dejar al sol fuerte.
Entrega: se fabrica a pedido y se despacha en 3 días.
Garantía: 6 meses por fallas.
```

## falta
- medidas_detalle: Do the 12 cm include the saucer? Did you measure it, or is it an estimate?
- fotos: Can you send me one photo of the black pot and another of the terracotta one, each on its own and with its saucer?

## confirmar_antes_de_pegar
- ML-01, titulo: confirm whether the screen accepts 60 characters. If it shows another number, that one wins.
- ML-13, nombre_de_familia: same as the title.
- ML-09, titulo: the platform recommends including the brand. With the brand it reads like this, in 52 characters: Maceta con plato geométrica Taller Ejemplo PLA 12 cm
- ML-67, foto: the photo of the three colors together (foto_2 in the sheet) doesn't go on this platform. Each color gets its own.
````

With the answer, the `medidas_detalle` row stops being `FALTA`. With that and the two photos, the listing becomes `LISTA_PARA_PEGAR`.

## 7. How it's shown to the person

This format's keys are for the check and for saving. The seller doesn't need them. In the chat, each listing is shown like this:

1. **At the top:** product, platform, and status, written as section 2 says ("READY TO PASTE").
2. **One field at a time,** in the order of their screen: the name it has there, the length with its limit, and the text alone, in a block for copying. If something has to be chosen from a list, what to choose. If the limit isn't at the `oficial` level, the sentence for its level goes next to it (section 5 of `formato_de_reglas.md`), as in the example below.
3. **The photos:** which file goes in each place. If one is missing, what has to be visible and its image prompt.
4. **At the end:** "Missing", with the questions, and "Confirm before pasting", with the warnings and their links. All in everyday words.

Don't show `accion`, `sale_de`, `largo_contado_por`, `no_aplica`, or the rules' `id`. If they ask where a limit comes from, give them the link. If an AI counted the length, the key isn't shown, but the warning always goes: "I counted the length myself; it's worth checking the number your screen shows."

> MADE-UP EXAMPLE, with the beginning of the listing in section 6. Your sentences go in English and the text to paste goes in Spanish. This listing is for Argentina, so it uses "vos". For Mexico it would use "tú".

````
**Maceta con plato · Mercado Libre Argentina · NEEDS SOMETHING FROM YOU**

**Título (title)** (51 of 60 characters; we couldn't confirm the 60)
```
Maceta con plato geométrica impresa en 3D PLA 12 cm
```

**Categoría (category):** choose the most specific one it offers you for a flowerpot.

**Foto principal (main photo):** upload maceta_01.jpg.
````

**The full version,** with all the keys, is put together for the `controlar.py` program, if you can run it, and for the text in `control_chat_nuevo.md`. Also if the person asks for it or if you save it as a file.
