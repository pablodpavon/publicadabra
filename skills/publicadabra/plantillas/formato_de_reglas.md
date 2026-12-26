# Rule format

A rule is something a selling platform requires, recommends, or prohibits: "the title accepts up to 70 characters". This file says how to write one so that a person, an AI, and the automatic check all understand it the same way.

- **Each rule lives in only one place:** the file of its platform (`paginas/`) or its topic (`temas/`). The other files refer to it by its `id`; it isn't copied.
- **The automatic check has no numbers of its own:** it reads these tables. Whatever isn't in a table isn't checked.
- **The keys are fixed.** Column names, field names, and closed-list values have no accents or spaces, and they aren't translated even if the file is in another language. What gets translated is the free text: the `regla` column, the phrase in an `a_mano` rule, the explanations, and the titles.
- **The sample rows in this file show the form.** The rule that counts is the one in its platform's file.

## 1. The 13 columns

A rule is a row. The table always has these columns, with these names and in this order. The check recognizes it by that header.

```
| id | campo | tipo | valor | exigencia | pais | alcance | regla | nivel | rotulo | fuente | leido | rige_desde |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
```

| Column | What goes in it | Required | Example |
|---|---|---|---|
| `id` | The file's prefix (section 2), a hyphen, and a number of two or more digits. It never repeats, and a deleted rule's number is never used again | yes | `TN-07` |
| `campo` | Which part of the listing it applies to. It comes from the list of fields in `publicacion.md`. A `freno` carries a fact from the sheet; an `a_mano` in `temas/` can carry either one | yes | `titulo_seo` |
| `tipo` | What's measured. It comes from the closed list in section 3 | yes | `max_caracteres` |
| `valor` | The exact number or list, written as its `tipo` requires (section 3) | yes | `70` |
| `exigencia` | `obligatoria` (the platform requires it), `recomendada` (the platform advises it), or `no_corresponde` (only if the level is `no_publicado`) | yes | `obligatoria` |
| `pais` | `todos`, or one or more separated by commas: `argentina`, `mexico`, `chile`, `colombia`, `peru`, `uruguay`. `todos` means the countries named in section 1 of the platform's file | yes | `argentina, uruguay` |
| `alcance` | Which products or situations it applies to (section 4) | yes | `todos` |
| `regla` | The rule in a short sentence in our own words, without copying paragraphs. If another official page gives another number, it's noted here | yes | The search engine title accepts up to 70 characters |
| `nivel` | Who says so (section 5) | yes | `oficial` |
| `rotulo` | Whether it could be verified (section 5) | yes | `confirmada_en_la_fuente` |
| `fuente` | A single link, placed on the name of the page that shows the fact. If there isn't one, `no_hay` | yes | `[SEO del producto](https://…)` |
| `leido` | Day the source was read. In `criterio_nuestro`, the day it was decided | yes | `24-dic-2026` |
| `rige_desde` | Only for an announced change that hasn't started yet. If the rule is already in force, it stays empty. It's the only column that can be empty | no | `31-ene-2027` |

**Dates:** always day-month-year, with the month in three letters: `ene`, `feb`, `mar`, `abr`, `may`, `jun`, `jul`, `ago`, `sep`, `oct`, `nov`, `dic` (January to December, in Spanish). They aren't translated either.

## 2. Prefixes

| File | Prefix | File | Prefix |
|---|---|---|---|
| `paginas/mercadolibre.md` | `ML` | `paginas/facebook_marketplace.md` | `FM` |
| `paginas/tiendanube.md` | `TN` | `paginas/amazon_mexico.md` | `AM` |
| `paginas/shopify.md` | `SH` | `temas/licencias_3d.md` | `LI` |
| `paginas/woocommerce.md` | `WC` | `temas/juguetes.md` | `JU` |
| `paginas/google.md` | `GG` | `temas/marcas_y_personajes.md` | `MP` |
| `paginas/meta_whatsapp.md` | `MW` | `temas/usos_con_riesgo.md` | `UR` |

## 3. Closed list of types and how the value is written

**Numbers:** digits only, without a thousands separator and with a point for decimals (`50000`, `0.5`). The type already says the unit. A maximum includes its number: `70` accepts 70. If the platform says "less than", put `<` in front: `<200` accepts 199.

**Lists:** each item between backticks, separated by commas.

| Type | What it checks | How the value is written | Example |
|---|---|---|---|
| `completar` | The field can't be left empty | `si` | `si` |
| `max_caracteres`, `min_caracteres` | Length, with spaces. An accented letter counts as 1 | number | `70` |
| `max_palabras`, `min_palabras` | Number of words | number | `15` |
| `max_bytes`, `min_bytes` | Length in bytes (UTF-8): an accented letter or an ñ counts as 2 | number | `<200` |
| `max_caracteres_total` | Sum of all the parts of a field that repeats, like the bullets | number | `1000` |
| `max_cantidad`, `min_cantidad` | How many photos, bullets, variants, or tags. For photos, the main one counts too | number | `11` |
| `texto_prohibido` | Words or symbols that can't appear | list; accepts the groups below | `` `oferta`, `!`, `clase:link` `` |
| `palabra_con_prueba` | Words used only if the sheet has the backing | list, the word `pide` (asks for), and the sheet fact | `` `apto para alimentos` pide papel_otros `` |
| `lista_de_valores` | Only one from the list is accepted, exactly as written | list | `` `new`, `refurbished`, `used` `` |
| `formato_de_dato` | How a number or a code is written | one of these: `numero`, `entero`, `numero_kg`, `entero_g`, `numero_cm`, `entero_cm`, `numero_y_moneda`, `sin_tildes_ni_espacios`, or `digitos:` and the accepted lengths | `digitos:8,12,13,14` |
| `foto_min_px`, `foto_max_px` | Width and height of the photo | width, the letter x, and height, without spaces | `500x500` |
| `foto_min_lado_largo_px`, `foto_max_lado_largo_px`, `foto_min_lado_corto_px` | A single side of the photo | number | `1000` |
| `foto_max_megapixeles`, `foto_max_mb` | Total size and file size. 1 MB counts as 1000000 bytes | number | `<8` |
| `foto_formatos` | Accepted file types. `jpg` includes `jpeg` | list, in lowercase | `` `jpg`, `png` `` |
| `foto_proporcion` | Shape of the photo | width and height with a colon | `1:1` |
| `aviso_ia` | How to disclose that something was made with AI | where (`archivo:`, `campo:`, or `pantalla:`) and what | `archivo:DigitalSourceType=TrainedAlgorithmicMedia` |
| `freno` | Stops the entire listing. Here `campo` is a fact from `ficha_producto.md` | `falta`, or `contiene` and a list. It can end with `salvo` and the fact that clears it | `` contiene `NC` salvo permiso_del_autor `` |
| `a_mano` | What the program can't measure: background, framing, video, account caps | short phrase, with the exact number if there is one | The product fills 75% to 90% |

- **A range is two rows:** one with the minimum and another with the maximum. "Up to 70, ideally 60" too: `70` obligatoria and `60` recomendada.
- **Groups for `texto_prohibido`:** `clase:link`, `clase:telefono`, `clase:mail`, `clase:html`, `clase:emoji`, `clase:mayusculas` (the whole text in capitals), and `clase:repetida_3` (the same word 3 times or more).
- **In `completar`,** the value `no_tiene` counts as complete; `FALTA` and `no_aplica` don't.
- **Words are searched whole,** ignoring capitals and accents.
- **The vertical bar** is written `\|`, because on its own it breaks the table.
- **`freno` with `falta`** is met if the fact is `FALTA` or its value is `no`. With `salvo`, it clears if that other fact starts with `si:`.
- **`a_mano` with a sheet fact in `campo`,** like `licencia`, is accepted only in `temas/`. It's shown if that fact is complete and isn't `propia` or `ninguno`.
- **One photo per variant** is always written the same way, like `GG-38`: type `a_mano`, `foto_1` or `foto` in `campo`, `cuando:tiene_variantes` in `alcance`, and the words "per variant" in `valor`. That's how the program recognizes it and checks that each row of `variantes` names a photo that's already there. If one is missing, the result comes from section 6.
- **The link to each photo** is also always written the same way, like `GG-27`: type `a_mano`, `foto`, `foto_1`, or `foto_secundaria` in `campo`, `cuando:se_importa` in `alcance`, and the words "link to the photo" in `valor`. That's how the program checks that each photo used has its link in the sheet's `fotos` table and in the spreadsheet named in `para_importar`. Write it that way only if the platform doesn't allow uploading the photo any other way. If the text can be imported and the photos uploaded by hand, as on Shopify (`SH-55`), use other words.
- **The text and length rules for `titulo`, and the length rules for `codigo_fabricante`,** also apply to those columns of the `variantes` table.
- **If no type fits,** the rule goes in as `a_mano`. Types aren't made up.

## 4. Scope

| How it's written | Meaning | Who checks it |
|---|---|---|
| `todos` | Applies to any product | Program |
| `segun_la_categoria` | The number changes with the category; the value is the one seen in the source | The person, on their screen |
| `categoria:` and the names | Only those categories, separated by semicolons and written as on the platform: `categoria: Tecnología; Belleza` | Program, if the sheet or the listing writes the category the same way as the rule. If not, the person |
| `cuando:` and a condition | Only if a condition from the list below is met: `cuando:tiene_variantes` | Program |

**`categoria: Hecho a Mano` is the exception:** it names an Amazon Mexico program, not a category. Whether it counts depends on what `otro_hecho_a_mano` says in the sheet (section 6 of this file).

If two things have to be true at once, they're joined with ` + `: `cuando:tiene_variantes + cuando:va_a_google`. If either one is enough, they're two rows.

| Condition | It's met when |
|---|---|
| `tiene_variantes` | in the sheet, `tiene_variantes` is `si` |
| `con_codigo_de_barras`, `sin_codigo_de_barras` | `codigo_de_barras` has digits, or is `no_tiene` |
| `lo_fabrico`, `lo_revendo` | it's the value of `fabricado_o_reventa` |
| `para_jugar` | `para_jugar` is `si` |
| `para_jugar_menor_de_14` | in addition, the `edad` starts before 14 years old |
| `a_pedido` | `disponibilidad` is `a_pedido` |
| `va_a_google` | `paginas`, in the business details, includes `google` |
| `foto_hecha_con_ia`, `foto_retocada_con_ia` | it's the value of `origen` for that photo, without the word `foto_` |
| `persona_creada_con_ia` | `persona_en_la_foto` for that photo is `creada_con_ia` |
| `texto_hecho_con_ia` | in the listing, `textos_hechos_por` is `ia` or `ia_y_persona` |
| `se_pega`, `se_importa` | in the listing, `forma_de_carga` is `pegar` or `importar` |
| `canal_` and the name | it's the value of `canal` in the listing: `cuando:canal_whatsapp_business` |

**There's no condition for "the design is someone else's".** An `a_mano` rule that depends on that carries `licencia` in `campo`: if the design is the person's, `licencia` is `propia` and the rule isn't shown. If it has to go in another field, it's always shown, and that's why its `valor` starts by saying which license it's for: "With CC BY, credit the author".

## 5. Level and label

They're two different questions. The **level** says who states it; the **label**, whether it could be opened and verified.

| `nivel` | What it means | What the AI tells the person |
|---|---|---|
| `oficial` | The platform itself says so, and it was read there | Uses it, and gives the link if asked |
| `de_terceros` | Another site says so, not the platform | "This comes from (who), not from the platform." |
| `sin_confirmar` | It seems to be a platform rule, but it couldn't be read there or it wasn't clear what it says | "We couldn't confirm this on the official page. If your screen shows something different, go by your screen." |
| `criterio_nuestro` | It isn't a platform rule: it's advice from this repository | In `paginas/`: "The platform doesn't require it; it's our recommendation." In `temas/`: "This is our own advice for every platform; yours may require it too." |
| `no_publicado` | It was looked for, and the platform doesn't publish it. `valor` carries `no_publicado` | "The platform doesn't publish a maximum. I kept it short on purpose." |

| `rotulo` | When it's used |
|---|---|
| `confirmada_en_la_fuente` | The row's link was opened and it says that |
| `sin_confirmar` | It wasn't opened, or it came from a search engine's summary. An AI can try again |
| `la_abre_una_persona` | A person has to open it: the page doesn't let an AI read it, or its text can be understood two ways. The list of pages to open by hand comes from here |
| `no_corresponde` | Only for `criterio_nuestro`, which has no source to verify |

**Accepted combinations.** Any other one is a data entry error.

| `nivel` | `rotulo` | `exigencia` | `fuente` |
|---|---|---|---|
| `oficial` | `confirmada_en_la_fuente`. It becomes `la_abre_una_persona` when it's due for rereading and the AI can't do it; it keeps its old date | `obligatoria` or `recomendada` | link |
| `de_terceros` | `confirmada_en_la_fuente` (that other site was opened) or `sin_confirmar` | `obligatoria` or `recomendada` | link to the other site |
| `sin_confirmar` | `sin_confirmar` or `la_abre_una_persona` | `obligatoria` or `recomendada` | link |
| `criterio_nuestro` | `no_corresponde` | `recomendada`. Only with the type `completar` can it be `obligatoria` | `no_hay`, or the link where the idea came from |
| `no_publicado` | any of the first three | `no_corresponde` | link to the page where it was looked for, or `no_hay` |

- **If two official pages conflict,** there's a single row with the strictest value and its link; the other number is told in `regla`.
- **If the reading is more than 60 days old,** the AI says the date.
- **If a `criterio_nuestro` `freno` is in a topic with a table by platform,** like `marcas_y_personajes.md`, say what that table tells about the chosen platform instead of the fixed sentence.

## 6. What happens if a listing doesn't comply

The first line that fits applies.

| Case | Result |
|---|---|
| A `freno` is met, at any level | Status `FRENADA` |
| `completar` + `obligatoria`, at any level, and the field is empty. Also if a photo's link is missing and an `obligatoria` rule asks for it (section 3), or if the photo they have doesn't meet one of the platform's `obligatoria` rules, like the background: the AI looks at that, not the program | Status `FALTA_UN_DATO_TUYO` |
| `palabra_con_prueba` without the backing in the sheet | `ERROR`: the word is taken out |
| `no_publicado` | Nothing: there's no limit to break |
| `oficial` + `obligatoria`, with `rige_desde` in the future | `AVISO` until that day; `ERROR` from that day on |
| `oficial` + `obligatoria`, and the scope isn't `segun_la_categoria` | `ERROR`: it isn't delivered until it's corrected |
| Everything else | `AVISO`: it's corrected anyway, or shown under "Confirm before pasting" |

**With `categoria:`, first check whether the category is clear.** It is if `categoria`, in the sheet or in the listing, carries that same name, alone or as a segment: `Hogar > Macetas` is `Hogar`. Then the table applies. If it isn't known, it's an `AVISO`. `Ropa` (clothing) and `Calzado` (footwear) count only if the sheet says the product is one, in `categoria`, `nombre`, or `para_que_sirve`: "Remera lisa" (plain T-shirt) yes, "Organizador de zapatos" (shoe organizer) no. If it doesn't say so, the rule isn't shown. `Hecho a Mano` comes from `otro_hecho_a_mano`: with `si`, the table applies; with `no`, or in a resale, the rule doesn't count; with no answer, it's an `AVISO`.

**With `rige_desde` in the future, three types apply from today anyway:** a `freno` stops, a required `completar` asks for the fact, and a `palabra_con_prueba` is an `ERROR`. The message says that the rule isn't in force yet and what day it starts. The others are an `AVISO` until that day, except `a_mano`, which is shown as always.

If the person's screen shows another limit, their screen wins.

**Five checks always apply,** on every platform and without a row in any table. If they fail, they're an `ERROR`:

- Every number, material, and measurement in a text is in the sheet, in a row that isn't `FALTA`.
- The barcode is the sheet's and its last digit (the check digit) is correct.
- Each variant has its own `codigo_propio`, with no repeats.
- `foto_1` isn't `hecha_con_ia`.
- If the person makes the product, the license allows selling the piece or there's permission from the author.

## 7. Examples

| id | campo | tipo | valor | exigencia | pais | alcance | regla | nivel | rotulo | fuente | leido | rige_desde |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TN-07 | titulo_seo | max_caracteres | 70 | obligatoria | todos | todos | The search engine title accepts up to 70 characters | oficial | confirmada_en_la_fuente | [SEO del producto](https://ayuda.tiendanube.com/es_AR/160435-seo-del-producto/que-son-las-opciones-avanzadas-de-seo-de-mis-productos) | 24-dic-2026 | |
| ML-01 | titulo | max_caracteres | 60 | obligatoria | todos | segun_la_categoria | Each category sets the length; in the examples seen it's 60 | sin_confirmar | la_abre_una_persona | [publicar productos](https://developers.mercadolibre.com.ar/es_ar/sobre-nuestra-api/publica-productos) | 24-dic-2026 | |
| ML-02 | foto_1 | a_mano | White background | obligatoria | argentina | categoria: Tecnología; Belleza; Salud; Supermercado | In these four categories the white background is required. In the others, it isn't | oficial | confirmada_en_la_fuente | [Fotos de calidad](https://vendedores.mercadolibre.com.ar/aprender/nota/fotos-de-calidad-la-clave-para-destacar-y-vender-mas) | 24-dic-2026 | |
| FM-02 | titulo | max_caracteres | 65 | recomendada | todos | todos | A title of up to 65 characters is advisable | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| SH-01 | titulo | max_caracteres | no_publicado | no_corresponde | todos | todos | The help pages don't publish a maximum title length | no_publicado | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| GG-01 | foto | foto_min_px | 500x500 | obligatoria | todos | todos | Every photo measures at least 500 by 500 | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | 31-ene-2027 |
| GG-02 | titulo | aviso_ia | campo:structured_title=trained_algorithmic_media | obligatoria | todos | cuando:texto_hecho_con_ia | A title made with AI is sent in another field, which says so | oficial | confirmada_en_la_fuente | [contenido con IA](https://support.google.com/merchants/answer/14743464?hl=en) | 24-dic-2026 | |
| AM-01 | terminos_ocultos | max_bytes | <200 | obligatoria | todos | todos | From 200 bytes on it gives an error. Another Amazon page says less than 250: the stricter one is used | oficial | confirmada_en_la_fuente | [atributos](https://sellercentral.amazon.com.mx/help/hub/reference/external/GBWHYLJ7NNQMXBAQ?locale=es-MX) | 24-dic-2026 | |
| AM-02 | titulo | texto_prohibido | `!`, `$`, `?`, `_`, `{`, `}`, `^`, `¬`, `¦` | obligatoria | todos | todos | The title can't have these symbols | oficial | confirmada_en_la_fuente | [títulos](https://sellercentral.amazon.com.mx/help/hub/reference/external/GYTR6SYGFA5E3EQC?locale=es-MX) | 24-dic-2026 | |
| LI-01 | licencia | freno | contiene `NC` salvo permiso_del_autor | obligatoria | todos | cuando:lo_fabrico | A Creative Commons license with NC doesn't allow commercial use | oficial | confirmada_en_la_fuente | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/legalcode.en) | 24-dic-2026 | |

## 8. How a platform's file is put together

Always with these six sections, numbered and in this order:

```
# (platform name)

## 1. Countries and who it suits
- prefijo: TN
- paises: argentina, mexico, chile, colombia
- canales: no_tiene

## 2. Rule table
## 3. How it ranks results
## 4. How to export and upload products
## 5. Order of the fields on the screen
## 6. What we couldn't verify
```

- **Section 1.** `canales` is for a platform with different places to upload to, like the Meta catalog and the WhatsApp Business app. They're keys without accents or spaces, separated by commas: `whatsapp_business, catalogo_de_meta`.
- **Section 2.** A single table, with the 13 columns. That platform's photo rules and AI disclosure rules go there too.
- **Section 3.** What the platform says, what isn't known, and what text and photos can and can't improve.
- **Section 5.** A table with these columns:

| Column | What goes in it | Required | Example |
|---|---|---|---|
| `orden` | Position on the screen, starting at 1 | yes | `1` |
| `campo` | Key from the list in `publicacion.md` | yes | `titulo` |
| `en_la_pantalla` | What it's called there, exactly as shown. If it couldn't be seen, `sin_confirmar` | yes | `Nombre` |
| `en_la_planilla` | Column header, exactly as shown. If there's no column, `no_tiene`; if it isn't known, `sin_confirmar` | yes | `Title` |
| `accion` | `pegar`, `elegir`, or `subir` | yes | `pegar` |
| `sale_de` | Which sheet fact it comes from, if the key isn't in the list in `publicacion.md`. If it is, `lista` | yes | `lista` |

A `temas/` file has the same 13-column table; the rest is free. There, `todos` in `pais` means the six countries, and the country that counts is the one where they sell.
