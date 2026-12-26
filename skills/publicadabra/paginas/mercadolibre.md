# Mercado Libre

## 1. Countries and who it suits

- prefijo: ML
- paises: argentina, mexico, chile, colombia, peru, uruguay
- canales: no_tiene

**Who it suits (our recommendation).** Anyone selling something people already search for by name and who can ship fast. A 3D-printed product of your own fits too, almost always as a traditional listing and not inside a shared catalog page.

**What applies in your country.** The official pages that could be opened are Argentina's.

- **Argentina:** whatever says `oficial` was read on the official page on 24-dic-2026.
- **Mexico, Chile, Colombia, Peru, and Uruguay:** the photo and clip dimensions and the words that don't go in the title are repeated in separate rows, as `sin_confirmar`. If your screen shows something different, go by your screen.
- **A row that says only `argentina`** and has no counterpart for the other countries wasn't verified outside Argentina. The AI can suggest it as advice, and says so.

## 2. Rule table

They're grouped by field. The `id`s are fixed, so they don't always run in order.

| id | campo | tipo | valor | exigencia | pais | alcance | regla | nivel | rotulo | fuente | leido | rige_desde |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ML-01 | titulo | max_caracteres | 60 | obligatoria | todos | segun_la_categoria | Each category sets the length; in the examples we saw it's 60. The title guide doesn't give a number | sin_confirmar | la_abre_una_persona | [Publicar productos](https://developers.mercadolibre.com.ar/es_ar/sobre-nuestra-api/publica-productos) | 24-dic-2026 | |
| ML-03 | titulo | a_mano | Product, brand, model, and the details that identify it | recomendada | argentina | todos | The title is built from what it is, the brand, the model, and what sets it apart | oficial | confirmada_en_la_fuente | [Cómo hacer un buen título](https://vendedores.mercadolibre.com.ar/nota/como-hacer-un-buen-titulo-para-tu-publicacion) | 24-dic-2026 | |
| ML-04 | titulo | texto_prohibido | `usado`, `usada`, `reacondicionado`, `reacondicionada`, `envío gratis`, `cuotas`, `devolución`, `devoluciones`, `descuento`, `descuentos`, `oferta`, `ofertas`, `promo`, `promoción`, `promociones`, `llega hoy`, `llega mañana` | obligatoria | argentina | todos | The title doesn't include the condition, shipping, installments, returns, promotions, or delivery time | oficial | confirmada_en_la_fuente | [Cómo hacer un buen título](https://vendedores.mercadolibre.com.ar/nota/como-hacer-un-buen-titulo-para-tu-publicacion) | 24-dic-2026 | |
| ML-05 | titulo | a_mano | Without the word "nuevo" (new) to state the condition | obligatoria | argentina | todos | That the product is new doesn't go in the title. It's checked by eye because "Año Nuevo" (New Year) is something else (our reading) | oficial | confirmada_en_la_fuente | [Cómo hacer un buen título](https://vendedores.mercadolibre.com.ar/nota/como-hacer-un-buen-titulo-para-tu-publicacion) | 24-dic-2026 | |
| ML-06 | titulo | a_mano | Without the color | obligatoria | argentina | cuando:tiene_variantes | If the listing has variants, the color doesn't go in the title | oficial | confirmada_en_la_fuente | [Cómo hacer un buen título](https://vendedores.mercadolibre.com.ar/nota/como-hacer-un-buen-titulo-para-tu-publicacion) | 24-dic-2026 | |
| ML-07 | titulo | a_mano | If it works with another brand's product, say so with "para" (for) or "compatible con" (compatible with) | recomendada | argentina | todos | That makes it clear that the other brand isn't the product's. For auto parts, the vehicles go in their own section | oficial | confirmada_en_la_fuente | [Cómo hacer un buen título](https://vendedores.mercadolibre.com.ar/nota/como-hacer-un-buen-titulo-para-tu-publicacion) | 24-dic-2026 | |
| ML-08 | titulo | texto_prohibido | `tipo`, `símil` | obligatoria | todos | todos | They aren't used to compare with another brand. If "tipo" (type) names something else, like a connector, it stays | sin_confirmar | la_abre_una_persona | [Publicar sin infringir propiedad intelectual](https://vendedores.mercadolibre.com.ar/aprender/nota/como-publicar-sin-infringir-propiedad-intelectual?guideKeyId=GE31) | 24-dic-2026 | |
| ML-09 | titulo | a_mano | With your own brand, or a note that it's generic | recomendada | argentina | todos | The title gives the seller's brand, or says that the product is generic | oficial | confirmada_en_la_fuente | [Cómo hacer un buen título](https://vendedores.mercadolibre.com.ar/nota/como-hacer-un-buen-titulo-para-tu-publicacion) | 24-dic-2026 | |
| ML-10 | titulo | a_mano | It should match the characteristics and not repeat what's already filled in | recomendada | argentina | todos | Repeating in the title what's already filled in doesn't improve the position | oficial | confirmada_en_la_fuente | [Cómo hacer un buen título](https://vendedores.mercadolibre.com.ar/nota/como-hacer-un-buen-titulo-para-tu-publicacion) | 24-dic-2026 | |
| ML-11 | titulo | a_mano | Make it final before the first sale | recomendada | todos | todos | According to this page, which wasn't opened, the title can only be changed while there are no sales. The title guide says it can be changed at any time. It's unresolved | sin_confirmar | la_abre_una_persona | [Sincronizar y modificar publicaciones](https://developers.mercadolibre.com.ar/es_ar/producto-sincroniza-modifica-publicaciones) | 24-dic-2026 | |
| ML-12 | titulo | texto_prohibido | `usado`, `usada`, `reacondicionado`, `reacondicionada`, `envío gratis`, `cuotas`, `devolución`, `devoluciones`, `descuento`, `descuentos`, `oferta`, `ofertas`, `promo`, `promoción`, `promociones`, `llega hoy`, `llega mañana` | obligatoria | mexico, chile, colombia, peru, uruguay | todos | Same as ML-04. It was read only on Argentina's page | sin_confirmar | la_abre_una_persona | [Cómo hacer un buen título](https://vendedores.mercadolibre.com.ar/nota/como-hacer-un-buen-titulo-para-tu-publicacion) | 24-dic-2026 | |
| ML-105 | titulo | a_mano | Without punctuation marks or symbols | recomendada | todos | todos | A Mexico help page that we couldn't open, and that may be old, would ask for this. Argentina's title guide doesn't mention it | sin_confirmar | la_abre_una_persona | [Hacer un buen título](https://www.mercadolibre.com.mx/ayuda/hacer-un-buen-titulo_677) | 26-dic-2026 | |
| ML-13 | nombre_de_familia | max_caracteres | 60 | obligatoria | todos | segun_la_categoria | It uses the same maximum as the title. The 60 comes from the examples we saw | sin_confirmar | la_abre_una_persona | [Publicar productos](https://developers.mercadolibre.com.ar/es_ar/sobre-nuestra-api/publica-productos) | 24-dic-2026 | |
| ML-14 | nombre_de_familia | a_mano | The same length as that product type's title maximum, or shorter | obligatoria | argentina | segun_la_categoria | The maximum depends on the product type; the page doesn't give a number | oficial | confirmada_en_la_fuente | [User Products](https://developers.mercadolibre.com.ar/es_ar/user-products) | 24-dic-2026 | |
| ML-15 | nombre_de_familia | a_mano | Make it final before the first sale | obligatoria | argentina | todos | It can be changed only if that product had no sales under any of its sale conditions | oficial | confirmada_en_la_fuente | [User Products](https://developers.mercadolibre.com.ar/es_ar/user-products) | 24-dic-2026 | |
| ML-16 | nombre_de_familia | a_mano | Use it if the screen asks for it instead of the title | obligatoria | argentina | todos | Accounts that already moved to the new model publish with a family name. The change began in October 2024, little by little, with a plan to reach all of them in 2025. The page doesn't say whether that happened | oficial | confirmada_en_la_fuente | [User Products](https://developers.mercadolibre.com.ar/es_ar/user-products) | 24-dic-2026 | |
| ML-17 | nombre_de_familia | a_mano | Without the color, size, or any other detail that changes between variants | recomendada | todos | cuando:tiene_variantes | It's a general text that has to work for all the variants | sin_confirmar | la_abre_una_persona | [User Products](https://developers.mercadolibre.com.ar/es_ar/user-products) | 24-dic-2026 | |
| ML-18 | categoria | completar | si | obligatoria | todos | todos | Every listing goes in a category | sin_confirmar | la_abre_una_persona | [Categorizar bien](https://vendedores.mercadolibre.com.ar/nota/tips-para-categorizar-bien-tus-publicaciones-en-mercado-libre) | 24-dic-2026 | |
| ML-19 | categoria | a_mano | The most specific one the screen offers | recomendada | todos | todos | A wrong category makes it lose visibility | sin_confirmar | la_abre_una_persona | [Categorizar bien](https://vendedores.mercadolibre.com.ar/nota/tips-para-categorizar-bien-tus-publicaciones-en-mercado-libre) | 24-dic-2026 | |
| ML-20 | categoria | a_mano | Weapons can't be listed, not even collectible ones or ones that don't fire | obligatoria | todos | todos | Weapons are prohibited. We didn't find what it says about printed weapon parts: the AI doesn't help list them (our own advice) | sin_confirmar | la_abre_una_persona | [Productos prohibidos](https://www.mercadolibre.com.ar/seguro_prohibidos.html) | 24-dic-2026 | |
| ML-21 | categoria | a_mano | With the permits the authority requires for that product | obligatoria | todos | todos | A product that lacks an authorization can't be sold. For toys, see `temas/juguetes.md` | sin_confirmar | la_abre_una_persona | [Productos prohibidos](https://www.mercadolibre.com.ar/seguro_prohibidos.html) | 24-dic-2026 | |
| ML-22 | catalogo | a_mano | Use a catalog page only if it's exactly the same product | obligatoria | todos | todos | The catalog is a single product page shared by several sellers. If none matches, don't link to one | sin_confirmar | la_abre_una_persona | [Publicar en catálogo](https://developers.mercadolibre.com.ar/es_ar/publicacion-en-catalogo) | 24-dic-2026 | |
| ML-23 | catalogo | a_mano | If the product type requires it and the product isn't there, mark that it wasn't found | obligatoria | todos | segun_la_categoria | For some product types the catalog is mandatory and the traditional listing goes under review. We didn't find which ones | sin_confirmar | la_abre_una_persona | [Publicaciones requeridas en catálogo](https://developers.mercadolibre.com.ar/publicaciones-requeridas-en-catalogo) | 24-dic-2026 | |
| ML-24 | catalogo | a_mano | Never join a printed piece to the original product's page | recomendada | todos | cuando:lo_fabrico | It's a different product, and joining them can bring claims | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| ML-25 | caracteristicas | completar | si | obligatoria | todos | todos | Each category marks which ones are required; without those it won't let you publish | sin_confirmar | la_abre_una_persona | [Validaciones](https://developers.mercadolibre.com.ar/es_ar/validaciones) | 24-dic-2026 | |
| ML-26 | caracteristicas | a_mano | Fill in all the ones the screen shows that have a real fact in the sheet | recomendada | todos | todos | Required ones left empty affect the position. What's missing gets asked, not made up | sin_confirmar | la_abre_una_persona | [Atributos](https://developers.mercadolibre.com.ar/en_us/attributes) | 24-dic-2026 | |
| ML-27 | caracteristicas | a_mano | Don't mark "No aplica" (doesn't apply) if the fact exists | recomendada | todos | todos | Base recommends it on its blog. We didn't see it on a Mercado Libre page | de_terceros | sin_confirmar | [Atributos de publicación, Base](https://base.com/es-AR/blog/atributos-publicacion-mercado-libre/) | 24-dic-2026 | |
| ML-28 | caracteristicas | a_mano | Brand: your own, or "Genérica" (generic) if there isn't one | obligatoria | todos | todos | The brand is required. Handmade items without a brand go as generic. Someone else's brand never goes in | sin_confirmar | la_abre_una_persona | [Brand Central](https://developers.mercadolibre.com.ar/en_us/brand-central) | 24-dic-2026 | |
| ML-29 | codigo_de_barras | completar | si | obligatoria | argentina | cuando:sin_codigo_de_barras | If it's handcrafted or came without a factory code, state that the code doesn't apply. You don't need to buy one | oficial | confirmada_en_la_fuente | [Códigos universales](https://www.mercadolibre.com.ar/codigos-universales) | 24-dic-2026 | |
| ML-30 | codigo_de_barras | formato_de_dato | digitos:8,9,10,11,12,13,14 | obligatoria | argentina | cuando:con_codigo_de_barras | From 8 to 14 digits, registered with GS1. It isn't your own code (SKU). Only for auto parts can it have letters | oficial | confirmada_en_la_fuente | [Códigos universales](https://www.mercadolibre.com.ar/codigos-universales) | 24-dic-2026 | |
| ML-31 | codigo_de_barras | formato_de_dato | digitos:8,10,12,13,14 | obligatoria | todos | cuando:con_codigo_de_barras | Another page, which wasn't opened, doesn't mention 9-digit or 11-digit codes | sin_confirmar | la_abre_una_persona | [Validaciones, en inglés](https://developers.mercadolibre.com.ar/en_us/validations) | 24-dic-2026 | |
| ML-32 | codigo_de_barras | a_mano | Fill it in if the product already comes with one | recomendada | argentina | cuando:con_codigo_de_barras | Filling it in gives more exposure. Not having one doesn't hurt, unless someone else sells the exact same product with a code | oficial | confirmada_en_la_fuente | [Códigos universales](https://www.mercadolibre.com.ar/codigos-universales) | 24-dic-2026 | |
| ML-33 | codigo_de_barras | a_mano | One code per variant | obligatoria | argentina | cuando:tiene_variantes + cuando:con_codigo_de_barras | Each variant carries its own | oficial | confirmada_en_la_fuente | [Códigos universales](https://www.mercadolibre.com.ar/codigos-universales) | 24-dic-2026 | |
| ML-34 | codigo_de_barras | a_mano | Choose "No aplica" (doesn't apply) | obligatoria | mexico | cuando:sin_codigo_de_barras | That's how you enter a handcrafted product without a code. The page is about 6 years old | sin_confirmar | la_abre_una_persona | [Códigos universales, México](https://www.mercadolibre.com.mx/codigos-universales) | 24-dic-2026 | |
| ML-35 | codigo_de_barras | a_mano | Write "no aplica" (doesn't apply); never leave it empty | obligatoria | chile | cuando:sin_codigo_de_barras | That's how you enter a handcrafted product without a code | sin_confirmar | la_abre_una_persona | [Cargar tu catálogo, Chile](https://vendedores.mercadolibre.cl/aprender/nota/como-cargar-y-modificar-tu-catalogo-de-productos?guideKeyId=GE99) | 24-dic-2026 | |
| ML-36 | codigo_de_barras | a_mano | Choose "Mi producto no lo tiene" (my product doesn't have it) and the reason | obligatoria | colombia | cuando:sin_codigo_de_barras | The code is asked for in most categories. The page is about 6 years old | sin_confirmar | la_abre_una_persona | [Códigos universales, Colombia](https://vendedores.mercadolibre.com.co/nota/todo-lo-que-tienes-que-saber-sobre-los-codigos-universales-de-producto) | 24-dic-2026 | |
| ML-37 | motivo_sin_codigo | lista_de_valores | `Artesanal`, `Kit`, `No registrado`, `Otro` | obligatoria | todos | segun_la_categoria + cuando:sin_codigo_de_barras | Some categories ask you to say why there's no code. The list comes from an old example | sin_confirmar | la_abre_una_persona | [Identificadores de productos](https://developers.mercadolibre.com.ar/es_ar/identificadores-de-productos) | 24-dic-2026 | |
| ML-38 | motivo_sin_codigo | a_mano | Artesanal | recomendada | todos | cuando:sin_codigo_de_barras + cuando:lo_fabrico | It's the closest reason for something you made. No page we saw mentions 3D printing | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| ML-39 | variantes | a_mano | The other colors or models go as variants | obligatoria | argentina | cuando:tiene_variantes | They aren't shown all together in one photo: each one is a variant | oficial | confirmada_en_la_fuente | [Fotos de calidad](https://vendedores.mercadolibre.com.ar/aprender/nota/fotos-de-calidad-la-clave-para-destacar-y-vender-mas) | 24-dic-2026 | |
| ML-40 | variantes | a_mano | One listing per product, with its colors and sizes inside | obligatoria | todos | cuando:tiene_variantes | Repeated listings are hidden or canceled | sin_confirmar | la_abre_una_persona | [Publicaciones duplicadas](https://vendedores.mercadolibre.com.ar/nota/publicaciones-duplicadas-que-son-y-como-evitarlas) | 24-dic-2026 | |
| ML-41 | variantes | max_cantidad | 100 | obligatoria | todos | segun_la_categoria | In most cases there would be no limit; in fashion and sports it would be 250, and in other categories, 100 | sin_confirmar | la_abre_una_persona | [Cargar variantes](https://vendedores.mercadolibre.com.ar/aprender/nota/aprende-a-cargar-variantes) | 24-dic-2026 | |
| ML-42 | variantes | a_mano | A different price per variant, only if the screen offers it | recomendada | argentina | cuando:tiene_variantes | In accounts on the new model, each variant can have its own price, delivery, installments, and promotion | oficial | confirmada_en_la_fuente | [User Products](https://developers.mercadolibre.com.ar/es_ar/user-products) | 24-dic-2026 | |
| ML-43 | codigo_propio | completar | si | recomendada | todos | todos | It helps you recognize each product in the spreadsheet | criterio_nuestro | no_corresponde | [Modificar desde Excel](https://vendedores.mercadolibre.com.ar/nota/modifica-tus-publicaciones-desde-excel) | 24-dic-2026 | |
| ML-44 | precio | completar | si | obligatoria | todos | todos | The person decides it, never the AI | criterio_nuestro | no_corresponde | [Modificar desde Excel](https://vendedores.mercadolibre.com.ar/nota/modifica-tus-publicaciones-desde-excel) | 24-dic-2026 | |
| ML-45 | stock | completar | si | recomendada | todos | todos | The units that are ready. If it's made to order, we didn't read what to enter: go by what the screen shows | criterio_nuestro | no_corresponde | [Modificar desde Excel](https://vendedores.mercadolibre.com.ar/nota/modifica-tus-publicaciones-desde-excel) | 24-dic-2026 | |
| ML-46 | condicion | completar | si | recomendada | todos | todos | It goes in its own field, not in the title | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| ML-47 | garantia | completar | si | recomendada | todos | todos | The one the person gives. If it's less than the one set by their country's law, or they give none, use the text in `temas/garantia.md` | criterio_nuestro | no_corresponde | [Modificar desde Excel](https://vendedores.mercadolibre.com.ar/nota/modifica-tus-publicaciones-desde-excel) | 24-dic-2026 | |
| ML-48 | descripcion | max_caracteres | 50000 | obligatoria | todos | segun_la_categoria | It's the maximum shown in the category examples | sin_confirmar | la_abre_una_persona | [Categorías y atributos](https://developers.mercadolivre.com.br/en_us/categories-attributes) | 24-dic-2026 | |
| ML-49 | descripcion | texto_prohibido | `clase:html` | obligatoria | todos | todos | It goes in plain text, with line breaks. No bold or code | sin_confirmar | la_abre_una_persona | [Descripción de artículos](https://developers.mercadolibre.com.ar/es_ar/descripcion-de-articulos) | 24-dic-2026 | |
| ML-50 | descripcion | texto_prohibido | `clase:telefono`, `clase:mail`, `clase:link` | obligatoria | todos | todos | No contact details or links to other stores. No address, bank details, or words unrelated to the product either | sin_confirmar | la_abre_una_persona | [Políticas de publicación](https://www.mercadolibre.com.ar/seguro_publicacion.html) | 24-dic-2026 | |
| ML-51 | descripcion | a_mano | Measurements, material, what's included, what isn't included, and, if it's made to order, the lead time | recomendada | todos | todos | These are the facts that help most to avoid questions and claims | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| ML-52 | foto_1 | completar | si | obligatoria | todos | todos | At least one photo always goes in. The page says it can be required depending on the listing type | criterio_nuestro | no_corresponde | [Trabajar con imágenes](https://developers.mercadolibre.com.ar/es_ar/trabajar-con-imagenes) | 24-dic-2026 | |
| ML-53 | foto_1 | a_mano | A real photo of the finished piece, not a rendering or a screenshot of the model | recomendada | todos | todos | The buyer has to see what they're going to receive | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| ML-02 | foto_1 | a_mano | White background | obligatoria | argentina | categoria: Tecnología; Belleza; Salud; Supermercado | In these four categories the white background is required. In the others, it isn't | oficial | confirmada_en_la_fuente | [Fotos de calidad](https://vendedores.mercadolibre.com.ar/aprender/nota/fotos-de-calidad-la-clave-para-destacar-y-vender-mas) | 24-dic-2026 | |
| ML-54 | foto | foto_formatos | `jpg`, `png` | obligatoria | argentina | todos | JPG, JPEG, or PNG. It prefers RGB color over CMYK | oficial | confirmada_en_la_fuente | [Trabajar con imágenes](https://developers.mercadolibre.com.ar/es_ar/trabajar-con-imagenes) | 24-dic-2026 | |
| ML-55 | foto | foto_max_mb | 10 | obligatoria | argentina | todos | Each photo can be up to 10 MB | oficial | confirmada_en_la_fuente | [Trabajar con imágenes](https://developers.mercadolibre.com.ar/es_ar/trabajar-con-imagenes) | 24-dic-2026 | |
| ML-56 | foto | foto_min_px | 500x500 | obligatoria | argentina | todos | A smaller photo gives an error. The note for sellers asks for something else: long side of 500 or more and short side of 50 or more (250 if the product is very thin). The stricter one goes here | oficial | confirmada_en_la_fuente | [Trabajar con imágenes](https://developers.mercadolibre.com.ar/es_ar/trabajar-con-imagenes) | 24-dic-2026 | |
| ML-57 | foto | foto_min_px | 1200x1200 | recomendada | argentina | todos | It's the size it recommends. Zoom works with more than 800 px of width | oficial | confirmada_en_la_fuente | [Trabajar con imágenes](https://developers.mercadolibre.com.ar/es_ar/trabajar-con-imagenes) | 24-dic-2026 | |
| ML-58 | foto | foto_max_px | 1920x1920 | recomendada | argentina | todos | It's the maximum. If the photo is larger, Mercado Libre shrinks it, so it doesn't stop the upload | oficial | confirmada_en_la_fuente | [Trabajar con imágenes](https://developers.mercadolibre.com.ar/es_ar/trabajar-con-imagenes) | 24-dic-2026 | |
| ML-59 | foto | foto_proporcion | 1:1 | recomendada | argentina | todos | Square or almost square | oficial | confirmada_en_la_fuente | [Fotos de calidad](https://vendedores.mercadolibre.com.ar/aprender/nota/fotos-de-calidad-la-clave-para-destacar-y-vender-mas) | 24-dic-2026 | |
| ML-60 | foto | a_mano | The product centered, in 95% of the image and without margins | recomendada | argentina | todos | The product fills almost the entire photo | oficial | confirmada_en_la_fuente | [Fotos de calidad](https://vendedores.mercadolibre.com.ar/aprender/nota/fotos-de-calidad-la-clave-para-destacar-y-vender-mas) | 24-dic-2026 | |
| ML-61 | foto | max_cantidad | no_publicado | no_corresponde | argentina | segun_la_categoria | Each category sets the maximum per listing and per variant. The page doesn't give a number | no_publicado | confirmada_en_la_fuente | [Trabajar con imágenes](https://developers.mercadolibre.com.ar/es_ar/trabajar-con-imagenes) | 24-dic-2026 | |
| ML-62 | foto | max_cantidad | 10 | recomendada | todos | todos | Up to 10, to stay on the safe side. If the screen accepts fewer, go by the screen | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| ML-63 | foto | min_cantidad | 3 | recomendada | todos | todos | The quality score asks for at least 3, from different angles | sin_confirmar | la_abre_una_persona | [Calidad de publicaciones, en inglés](https://developers.mercadolibre.com.ar/en_us/listings-quality?nocache=true) | 24-dic-2026 | |
| ML-64 | foto | a_mano | No business logo, watermark, border, QR code, contact details, buying or delivery instructions, text unrelated to the product, or Mercado Libre badges | obligatoria | argentina | todos | The badges are the ones the platform itself adds: best seller, Full, MercadoLíder, flash deal | oficial | confirmada_en_la_fuente | [Fotos de calidad](https://vendedores.mercadolibre.com.ar/aprender/nota/fotos-de-calidad-la-clave-para-destacar-y-vender-mas) | 24-dic-2026 | |
| ML-65 | foto | a_mano | Without any text on it; the measurements go in the description | recomendada | todos | todos | This page, which wasn't opened, wouldn't accept text on the photo. For home and furniture in Argentina, ML-73 rules | sin_confirmar | la_abre_una_persona | [Diagnóstico de imágenes](https://developers.mercadolibre.com.ar/es_ar/diagnostico-imagenes) | 24-dic-2026 | |
| ML-66 | foto | a_mano | Your own or with authorization; from the internet, only if it's free to use | obligatoria | argentina | todos | Another seller's photo isn't used without their permission | oficial | confirmada_en_la_fuente | [Fotos de calidad](https://vendedores.mercadolibre.com.ar/aprender/nota/fotos-de-calidad-la-clave-para-destacar-y-vender-mas) | 24-dic-2026 | |
| ML-67 | foto | a_mano | Only the item for sale, not several together | obligatoria | argentina | todos | A photo with all the colors together doesn't go: each color is a variant | oficial | confirmada_en_la_fuente | [Fotos de calidad](https://vendedores.mercadolibre.com.ar/aprender/nota/fotos-de-calidad-la-clave-para-destacar-y-vender-mas) | 24-dic-2026 | |
| ML-68 | foto_secundaria | a_mano | The packaging and the other angles, from the second photo on | recomendada | argentina | todos | The first photo is for the product | oficial | confirmada_en_la_fuente | [Fotos de calidad](https://vendedores.mercadolibre.com.ar/aprender/nota/fotos-de-calidad-la-clave-para-destacar-y-vender-mas) | 24-dic-2026 | |
| ML-69 | foto | a_mano | Show the product in the setting where it's used | recomendada | argentina | categoria: Juguetes; Deportes; Accesorios para vehículos; Herramientas y construcción; Libros y entretenimiento; Moda; Hogar | The page recommends avoiding a white background for these product types, although it allows it. Elsewhere it leaves the photo in a setting for the second one on | oficial | confirmada_en_la_fuente | [Fotos de calidad](https://vendedores.mercadolibre.com.ar/aprender/nota/fotos-de-calidad-la-clave-para-destacar-y-vender-mas) | 24-dic-2026 | |
| ML-70 | foto_1 | a_mano | In the setting where it's used, with the product whole, from the front, and centered; square photo | obligatoria | argentina | categoria: Hogar y muebles | That's how the home and furniture note asks for the cover | oficial | confirmada_en_la_fuente | [Fotos de hogar y muebles](https://vendedores.mercadolibre.com.ar/nota/requisitos-de-fotos-para-sillones) | 24-dic-2026 | |
| ML-71 | foto_1 | foto_min_px | 1200x1200 | obligatoria | argentina | categoria: Hogar y muebles | For this product type, 1200 by 1200 is the cover's minimum, not a recommendation | oficial | confirmada_en_la_fuente | [Fotos de hogar y muebles](https://vendedores.mercadolibre.com.ar/nota/requisitos-de-fotos-para-sillones) | 24-dic-2026 | |
| ML-72 | foto_secundaria | a_mano | With a white background: front, back, sides, details, and texture | recomendada | argentina | categoria: Hogar y muebles | You can also add others in a setting | oficial | confirmada_en_la_fuente | [Fotos de hogar y muebles](https://vendedores.mercadolibre.com.ar/nota/requisitos-de-fotos-para-sillones) | 24-dic-2026 | |
| ML-73 | foto_secundaria | a_mano | A photo that shows the product's measurements | recomendada | argentina | categoria: Hogar y muebles | The page considers it key to getting fewer questions and claims. We didn't see its drawings: we don't know whether the measurements go written on the photo | oficial | confirmada_en_la_fuente | [Fotos de hogar y muebles](https://vendedores.mercadolibre.com.ar/nota/requisitos-de-fotos-para-sillones) | 24-dic-2026 | |
| ML-74 | foto | a_mano | No 3D renderings, collages, logos, watermarks, or dark or overexposed photos | recomendada | argentina | categoria: Hogar y muebles | The note advises against it. It matters for 3D printing: the image of the model doesn't replace the photo of the piece | oficial | confirmada_en_la_fuente | [Fotos de hogar y muebles](https://vendedores.mercadolibre.com.ar/nota/requisitos-de-fotos-para-sillones) | 24-dic-2026 | |
| ML-75 | foto | a_mano | Without other people's logos, characters, or brands | obligatoria | todos | todos | No official drawings or screenshots of series either. We don't know whether it covers the factory logo in a resale. See `temas/marcas_y_personajes.md` | sin_confirmar | la_abre_una_persona | [Publicar sin infringir propiedad intelectual](https://vendedores.mercadolibre.com.ar/aprender/nota/como-publicar-sin-infringir-propiedad-intelectual?guideKeyId=GE31) | 24-dic-2026 | |
| ML-76 | foto | a_mano | Check that the product hasn't changed | obligatoria | argentina | cuando:foto_hecha_con_ia | Mercado Libre offers its own generator, which starts from the cover. The seller decides and checks what gets published. Not using it carries no penalty | oficial | confirmada_en_la_fuente | [Fotos con IA](https://vendedores.mercadolibre.com.ar/nota/agrega-fotos-con-ia-mas-facil-y-rapido) | 24-dic-2026 | |
| ML-77 | foto | a_mano | Check that the product hasn't changed | obligatoria | argentina | cuando:foto_retocada_con_ia | Same as ML-76, for a real photo that was retouched | oficial | confirmada_en_la_fuente | [Fotos con IA](https://vendedores.mercadolibre.com.ar/nota/agrega-fotos-con-ia-mas-facil-y-rapido) | 24-dic-2026 | |
| ML-78 | foto | a_mano | With AI, change only the background or the setting: never the shape, color, texture, or quantity | recomendada | todos | todos | That way the photo still shows what arrives | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| ML-79 | foto | aviso_ia | no_publicado | no_corresponde | todos | todos | The page only talks about its own generator. It doesn't say whether you have to disclose that a photo is AI, or what happens with ones made in ChatGPT, Gemini, or another | no_publicado | confirmada_en_la_fuente | [Fotos con IA](https://vendedores.mercadolibre.com.ar/nota/agrega-fotos-con-ia-mas-facil-y-rapido) | 24-dic-2026 | |
| ML-80 | foto | foto_formatos | `jpg`, `png` | obligatoria | mexico, chile, colombia, peru, uruguay | todos | Same as ML-54. It was read only on Argentina's page | sin_confirmar | la_abre_una_persona | [Trabajar con imágenes](https://developers.mercadolibre.com.ar/es_ar/trabajar-con-imagenes) | 24-dic-2026 | |
| ML-81 | foto | foto_max_mb | 10 | obligatoria | mexico, chile, colombia, peru, uruguay | todos | Same as ML-55. It was read only on Argentina's page | sin_confirmar | la_abre_una_persona | [Trabajar con imágenes](https://developers.mercadolibre.com.ar/es_ar/trabajar-con-imagenes) | 24-dic-2026 | |
| ML-82 | foto | foto_min_px | 500x500 | obligatoria | mexico, chile, colombia, peru, uruguay | todos | Same as ML-56. It was read only on Argentina's page | sin_confirmar | la_abre_una_persona | [Trabajar con imágenes](https://developers.mercadolibre.com.ar/es_ar/trabajar-con-imagenes) | 24-dic-2026 | |
| ML-83 | foto | foto_min_px | 1200x1200 | recomendada | mexico, chile, colombia, peru, uruguay | todos | Same as ML-57. It was read only on Argentina's page | sin_confirmar | la_abre_una_persona | [Trabajar con imágenes](https://developers.mercadolibre.com.ar/es_ar/trabajar-con-imagenes) | 24-dic-2026 | |
| ML-84 | foto_1 | a_mano | White background | obligatoria | uruguay | categoria: Tecnología; Belleza; Salud; Supermercado | They would be the same four product types as in Argentina, with digital white and not a wall or a sheet | sin_confirmar | la_abre_una_persona | [Las fotos, Uruguay](https://vendedores.mercadolibre.com.uy/nota/las-fotos-son-la-cara-de-tu-negocio-lucite-en-ellas) | 24-dic-2026 | |
| ML-85 | foto | foto_min_px | 1200x1540 | recomendada | uruguay | categoria: Moda; Accesorios | In fashion and accessories the photo would be vertical | sin_confirmar | la_abre_una_persona | [Fotos de accesorios, Uruguay](https://vendedores.mercadolibre.com.uy/nota/requisitos-de-fotos-para-vender-accesorios) | 24-dic-2026 | |
| ML-86 | video | a_mano | Vertical 9:16, without black borders | obligatoria | argentina | todos | Mercado Libre calls them clips. It doesn't accept horizontal video | oficial | confirmada_en_la_fuente | [Requisitos de clips](https://vendedores.mercadolibre.com.ar/nota/conoce-los-requisitos-para-que-tus-clips-sean-aprobados) | 24-dic-2026 | |
| ML-87 | video | a_mano | From 10 to 60 seconds | obligatoria | argentina | todos | The clip lasts between 10 seconds and 1 minute | oficial | confirmada_en_la_fuente | [Requisitos de clips](https://vendedores.mercadolibre.com.ar/nota/conoce-los-requisitos-para-que-tus-clips-sean-aprobados) | 24-dic-2026 | |
| ML-88 | video | a_mano | 480 x 854 px at least and up to 280 MB | obligatoria | argentina | todos | It recommends the MP4 format | oficial | confirmada_en_la_fuente | [Requisitos de clips](https://vendedores.mercadolibre.com.ar/nota/conoce-los-requisitos-para-que-tus-clips-sean-aprobados) | 24-dic-2026 | |
| ML-89 | video | a_mano | Clear audio without noise | recomendada | argentina | todos | It isn't required: if the clip has no audio, Mercado Libre adds music | oficial | confirmada_en_la_fuente | [Requisitos de clips](https://vendedores.mercadolibre.com.ar/nota/conoce-los-requisitos-para-que-tus-clips-sean-aprobados) | 24-dic-2026 | |
| ML-90 | video | a_mano | No contact details, social media, prices, promotions, coupons, sale conditions, or giveaways | obligatoria | argentina | todos | It applies to what's seen, what's read, and what's said (our reading) | oficial | confirmada_en_la_fuente | [Requisitos de clips](https://vendedores.mercadolibre.com.ar/nota/conoce-los-requisitos-para-que-tus-clips-sean-aprobados) | 24-dic-2026 | |
| ML-91 | video | a_mano | Real video of the listed product: no animations, still images, or screenshots | obligatoria | argentina | todos | If it's a kit, it shows everything it comes with | oficial | confirmada_en_la_fuente | [Requisitos de clips](https://vendedores.mercadolibre.com.ar/nota/conoce-los-requisitos-para-que-tus-clips-sean-aprobados) | 24-dic-2026 | |
| ML-92 | video | a_mano | No music, images, or videos from others without permission | obligatoria | argentina | todos | Everything that appears is your own or authorized | oficial | confirmada_en_la_fuente | [Requisitos de clips](https://vendedores.mercadolibre.com.ar/nota/conoce-los-requisitos-para-que-tus-clips-sean-aprobados) | 24-dic-2026 | |
| ML-93 | video | a_mano | Not aimed at minors, except with authorization in the categories that allow it | obligatoria | argentina | todos | It matters if the product is a toy. What it limits is who the clip talks to | oficial | confirmada_en_la_fuente | [Requisitos de clips](https://vendedores.mercadolibre.com.ar/nota/conoce-los-requisitos-para-que-tus-clips-sean-aprobados) | 24-dic-2026 | |
| ML-94 | video | a_mano | Without a large or permanent watermark, and with the text away from the buttons | obligatoria | argentina | todos | It does accept a small logo in a corner | oficial | confirmada_en_la_fuente | [Requisitos de clips](https://vendedores.mercadolibre.com.ar/nota/conoce-los-requisitos-para-que-tus-clips-sean-aprobados) | 24-dic-2026 | |
| ML-95 | video | a_mano | Don't upload the same clip twice to one listing | obligatoria | argentina | todos | There can be several per listing. The same one works in other listings for the same product and in its color or size variants | oficial | confirmada_en_la_fuente | [Requisitos de clips](https://vendedores.mercadolibre.com.ar/nota/conoce-los-requisitos-para-que-tus-clips-sean-aprobados) | 24-dic-2026 | |
| ML-96 | video | a_mano | Allow up to 48 hours for review | recomendada | argentina | todos | Mercado Libre reviews each clip before showing it | oficial | confirmada_en_la_fuente | [Requisitos de clips](https://vendedores.mercadolibre.com.ar/nota/conoce-los-requisitos-para-que-tus-clips-sean-aprobados) | 24-dic-2026 | |
| ML-97 | video | a_mano | Vertical 9:16, from 10 to 60 seconds | obligatoria | mexico, chile, colombia, peru, uruguay | todos | Same as ML-86 and ML-87. It was read only on Argentina's page | sin_confirmar | la_abre_una_persona | [Requisitos de clips](https://vendedores.mercadolibre.com.ar/nota/conoce-los-requisitos-para-que-tus-clips-sean-aprobados) | 24-dic-2026 | |
| ML-98 | todos_los_textos | a_mano | No replicas and no names of brands that didn't make or authorize the product, except to state compatibility, as in ML-07 | obligatoria | todos | todos | Counterfeits and unauthorized replicas are prohibited. See `temas/marcas_y_personajes.md` | sin_confirmar | la_abre_una_persona | [Propiedad intelectual, México](https://www.mercadolibre.com.mx/seguro_violppi.html) | 24-dic-2026 | |
| ML-99 | cuenta | a_mano | If there's a brand complaint, respond within 4 calendar days | obligatoria | argentina | todos | The listing is paused and there's only one response. Repeating the violation can get the account suspended. In another country the deadline would be 3 days; we don't know which one | sin_confirmar | la_abre_una_persona | [Programa de protección de marcas](https://vendedores.mercadolibre.com.ar/nota/brand-protection-program-que-es-y-como-usarlo/) | 24-dic-2026 | |
| ML-100 | cuenta | a_mano | 5 listings with pending photos, one sale, and a green reputation | obligatoria | argentina | todos | That's what it asks for to use its AI photo generator on many listings at once | oficial | confirmada_en_la_fuente | [Fotos con IA](https://vendedores.mercadolibre.com.ar/nota/agrega-fotos-con-ia-mas-facil-y-rapido) | 24-dic-2026 | |
| ML-101 | planilla | a_mano | Don't change the names or the order of the columns | obligatoria | todos | cuando:se_importa | It applies to the spreadsheet for listings that already exist | sin_confirmar | la_abre_una_persona | [Modificar desde Excel](https://vendedores.mercadolibre.com.ar/nota/modifica-tus-publicaciones-desde-excel) | 24-dic-2026 | |
| ML-102 | planilla | a_mano | Don't touch the tabs or the colored rows | obligatoria | todos | cuando:se_importa | It applies to the spreadsheet for new products: one tab per category and one row per listing or variant | sin_confirmar | la_abre_una_persona | [Publicar muchos productos a la vez](https://vendedores.mercadolibre.com.ar/nota/publica-muchos-productos-a-la-vez) | 24-dic-2026 | |
| ML-103 | planilla | a_mano | Up to 10000 new listings per day | obligatoria | mexico, chile | cuando:se_importa | The cap appeared on Chile's and Mexico's pages. We didn't find it in the other countries | sin_confirmar | la_abre_una_persona | [Publicar muchos productos, Chile](https://vendedores.mercadolibre.cl/nota/publica-muchos-productos-a-la-vez/?suScope=prod) | 24-dic-2026 | |
| ML-104 | planilla | a_mano | Photo addresses separated by commas; they're uploaded first, in groups of up to 10, and expire after 2 days | obligatoria | todos | cuando:se_importa | Photos are uploaded first to Mercado Libre's photo manager, and the address is copied from there | sin_confirmar | la_abre_una_persona | [Imágenes en Excel](https://www.mercadolibre.com.ar/ayuda/imagenesexcel_5121) | 24-dic-2026 | |

- **ML-04 and ML-12:** we put the word list together ourselves from the topics the page names. If another way of saying the same thing appears, take it out too.
- **Requirement level:** it's `recomendada` when the page recommends, or when it wasn't clear whether it requires or recommends.
- **Design license and toys:** what stops a listing is in `temas/licencias_3d.md`, `temas/marcas_y_personajes.md`, and `temas/juguetes.md`.

## 3. How it ranks results

Mercado Libre doesn't publish the exact order or how much each thing weighs. Nobody can promise a position. Everything in this section was read on 24-dic-2026.

**What the page says**

| What it looks at | What it says | nivel | Can text and photos improve it? | fuente |
|---|---|---|---|---|
| Barcode | Filling it in gives more exposure | oficial | Only if the product already has one | [Universal codes](https://www.mercadolibre.com.ar/codigos-universales) |
| Title | Repeating what's already in the characteristics doesn't improve the position | oficial | Yes: use that space for another fact | [How to write a good title](https://vendedores.mercadolibre.com.ar/nota/como-hacer-un-buen-titulo-para-tu-publicacion) |
| Category | A search doesn't show listings from another category. Seen on Brazil's page | sin_confirmar | Yes | [Positioning products, Brazil](https://vendedores.mercadolivre.com.br/nota/como-posicionar-seus-produtos-nos-resultados-de-busca-nuevo) |
| Photos | If they don't meet the requirements, the listing isn't among the first results. Seen on Brazil's page | sin_confirmar | Yes | [Positioning products, Brazil](https://vendedores.mercadolivre.com.br/nota/como-posicionar-seus-produtos-nos-resultados-de-busca-nuevo) |
| Characteristics | Required ones left empty affect the position | sin_confirmar | Yes | [Attributes](https://developers.mercadolibre.com.ar/en_us/attributes) |
| Catalog | Catalog listings come first. The note is about 6 years old | sin_confirmar | No, unless the exact page for your product exists | [Positioning products](https://vendedores.mercadolibre.com.ar/nota/como-posicionar-tus-productos-en-los-listados) |
| Buying experience | With claims, delays, or cancellations you lose exposure, and the listing can be paused or canceled | sin_confirmar | Partly: clear measurements and faithful photos avoid claims | [Good buying experience](https://vendedores.mercadolibre.com.ar/aprender/nota/como-brindar-buena-experiencia-de-compra) |
| Reputation | In red, less exposure | sin_confirmar | No | [Positioning products](https://vendedores.mercadolibre.com.ar/nota/como-posicionar-tus-productos-en-los-listados) |
| Listing type | Clásica has high exposure; Premium, the highest | sin_confirmar | No: it's a cost | [Publishing for the first time](https://vendedores.mercadolibre.com.ar/nota/como-publicar-en-mercado-libre-por-primera-vez/?suScope=prod) |
| Price, sales, and shipping | Companies that advise sellers say so. We didn't find a Mercado Libre page that says it | de_terceros | No | [Positioning algorithm, Base](https://base.com/es-AR/blog/algoritmo-posicionamiento-mercado-libre-2026/) |

**The quality score.** Each listing would have a score from 0 to 100, with a level (Básica, Estándar, or Profesional in Argentina) and a list of pending goals. It's `sin_confirmar`: [Listing quality](https://developers.mercadolibre.com.ar/calidad-de-publicaciones). If the person sees that list in their account, it's a good idea to paste it into the chat: the AI works from that (our own advice).

**What isn't known**
- How much each thing weighs.
- Whether a clip changes the position.
- The full list of goals for the score, and whether clips, the description, or installments are part of it.

**What text and photos improve:** the category, the title, the characteristics, the photos, and clear measurements.

**What they don't:** the reputation, the price, the shipping, the listing type, and the sales you already have.

## 4. How to export and upload products

**The AI doesn't go into Mercado Libre.** On 24-dic-2026 the platform rejected the programs that tried to read it, so a link to your listing isn't enough. Also, its terms for developers would prohibit using robots to extract content (`sin_confirmar`: [Terms and conditions](https://developers.mercadolibre.com.ar/es-ar-terminos-y-condiciones)). The AI doesn't get around the block, doesn't go through other sellers' listings, and doesn't ask for your password. You download, paste, and upload.

What follows is `sin_confirmar`: it comes from summaries of the help pages, not from an open account. We couldn't see the menus click by click. If you can't find a step, send the AI a screenshot of your screen, without buyers' details.

**Getting out what you already have published**
1. Go into your account and open your listings.
2. Look for the option to edit them from Excel and download the spreadsheet ([Edit from Excel](https://vendedores.mercadolibre.com.ar/nota/modifica-tus-publicaciones-desde-excel)).
3. Save an untouched copy.
4. Give the file to the AI. It has price, delivery, stock, title, your own code, description, warranty, and characteristics.

If there are only a few products, it's enough to copy the title, the description, and the characteristics into the chat and attach the photos.

**Uploading one by one (the simplest way)**
1. In your account, start a new listing.
2. If it offers you a catalog page, use it only if it's exactly your product (ML-22 and ML-24). If not, go on with a traditional listing.
3. Choose the most specific category. Look at what it asks for: title or family name, and with what maximum. If the number is different, tell the AI before pasting.
4. Copy each block of the listing into its field.
5. Upload the photos in the order shown. The clip can be added later.
6. If the screen suggests a title, a description, or characteristics, compare them with your sheet before accepting. They can carry facts that aren't about your product.
7. Review everything and publish. Note the date in the tracking sheet.

**Uploading many together**
1. Look for the option to publish many products at once, choose the categories, and download the empty spreadsheet ([Publish many products at once](https://vendedores.mercadolibre.com.ar/nota/publica-muchos-productos-a-la-vez)).
2. First upload the photos to the photo manager and copy their addresses (ML-104).
3. Give the spreadsheet to the AI. It fills in the rows without touching headers, tabs, or colored rows (ML-102).
4. Test with a single row. If it works, upload the rest.
5. Mercado Libre returns a file with the errors: give it to the AI to correct them.

This spreadsheet only creates listings. To change the ones that already exist, use the other one.

**Bringing them from another platform.** Mexico's help mentions an import from another selling platform's Excel file or from links to your own products (`sin_confirmar`: [Publish many products, Mexico](https://vendedores.mercadolibre.com.mx/nota/publica-muchos-productos-a-la-vez?moduleKeyId=MO210&guideKeyId=GE29)). It changes by country. If you use it, compare what it fills in on its own with your sheet.

**The columns change with the category.** There's no fixed list: the AI reads the headers in your spreadsheet and never makes up a column.

## 5. Order of the fields on the screen

We couldn't see the upload screen. This is the order in which the AI delivers the fields (our own advice). If yours is different, follow the one on your screen.

| orden | campo | en_la_pantalla | en_la_planilla | accion | sale_de |
|---|---|---|---|---|---|
| 1 | `titulo` | sin_confirmar | sin_confirmar | pegar | lista |
| 2 | `nombre_de_familia` | sin_confirmar | sin_confirmar | pegar | lista |
| 3 | `categoria` | sin_confirmar | sin_confirmar | elegir | lista |
| 4 | `catalogo` | sin_confirmar | sin_confirmar | elegir | `nombre`, `marca`, `modelo`, `codigo_de_barras` |
| 5 | `foto_1` | Fotos | sin_confirmar | subir | lista |
| 6 | `foto_2` | Fotos | sin_confirmar | subir | lista |
| 7 | `video` | sin_confirmar | sin_confirmar | subir | lista |
| 8 | `caracteristicas` | sin_confirmar | sin_confirmar | elegir | lista |
| 9 | `codigo_de_barras` | sin_confirmar | sin_confirmar | pegar | lista |
| 10 | `motivo_sin_codigo` | sin_confirmar | sin_confirmar | elegir | lista |
| 11 | `variantes` | sin_confirmar | sin_confirmar | elegir | lista |
| 12 | `codigo_propio` | sin_confirmar | sin_confirmar | pegar | lista |
| 13 | `precio` | sin_confirmar | sin_confirmar | pegar | lista |
| 14 | `stock` | sin_confirmar | sin_confirmar | pegar | lista |
| 15 | `condicion` | sin_confirmar | sin_confirmar | elegir | lista |
| 16 | `garantia` | sin_confirmar | sin_confirmar | elegir | lista |
| 17 | `descripcion` | sin_confirmar | sin_confirmar | pegar | lista |

- **`titulo` or `nombre_de_familia`:** the AI delivers both. Only one goes in, whichever the screen asks for.
- **`catalogo`** is a key specific to this platform: what to do if the screen offers a shared page. You choose a page or "none matches".
- **`caracteristicas`** holds the brand, the model, the material, the measurements, and anything else the category asks for.
- **`codigo_de_barras`:** with a real code, the action is `pegar`. If the product doesn't have one, the action is `elegir` and the value is `no_tiene`.
- **From `foto_3` on,** same as `foto_2`. If there are variants, each one has its own photos.

## 6. What we couldn't verify

**Unconfirmed, and worth checking on your screen**
- **The 60 characters of the title (ML-01) and the family name (ML-13).** They come from examples. Neither the title guide nor the family name page gives a number.
- **Whether the title can have commas, periods, or other marks (ML-105).** To be safe, we don't put them in.
- **Whether the title can be changed after a sale (ML-11).** Two pages say different things. For the family name it is clear: only without sales (ML-15).
- **Which accounts already use the family name,** and since when in each country.
- **How many photos fit.** It depends on the category.
- **Whether something can be written on the photo,** like the measurements, outside home and furniture.
- **Whether ML-02's white background applies only to the first photo.** We noted it for the first one.
- **The length of the description and whether it's required.**

**We didn't find it**
- Rules for photos made with another AI, and whether you have to disclose it.
- Which product types require the catalog, and whether a handcrafted product can go in.
- How a made-to-order product is entered: what stock to put and where the lead time goes.
- Whether it lets you save a draft before publishing.
- The exact names of the fields and of the spreadsheet columns.
- A rule that mentions 3D printing. The general ones apply.
- What to state in Peru and Uruguay when there's no barcode.
- The costs of selling in 2026.

**About the pages that were read**
- They're Argentina's. The one on images shows the date 24-mar-2026 and the one on the family name, 18-jun-2026. The notes for sellers show no date.
- The one on universal codes looks old: the footer says 1999-2020.
- For the photo notes, the text was read, not the drawings.
- Everything that says `sin_confirmar` with the label `la_abre_una_persona` is waiting for someone to open that link in their browser.
