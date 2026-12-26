# Shopify

Shopify is a service for building your own online store without programming. Everything in this file was read on 24-dic-2026. Shopify's help is in English, so the names of buttons and columns are in English.

## 1. Countries and who it suits

- prefijo: SH
- paises: argentina, mexico, chile, colombia, peru, uruguay
- canales: no_tiene

**It suits** (our recommendation) anyone who sells to other countries or wants an AI to manage their store with an official connector.

**Before choosing it,** look at two things we didn't review: how much the plan costs and which payment methods you can use to get paid in your country.

**The store can be in any country.** If you sell only in your own, you're left out of some AI assistants that require selling to other countries, like the United States ([selling in ChatGPT](https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts/chatgpt)). The details are in section 3.

## 2. Rule table

| id | campo | tipo | valor | exigencia | pais | alcance | regla | nivel | rotulo | fuente | leido | rige_desde |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SH-01 | titulo | max_caracteres | no_publicado | no_corresponde | todos | todos | The help pages don't publish a maximum title length | no_publicado | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-02 | titulo | completar | si | obligatoria | todos | todos | It's the only piece of data the spreadsheet requires to create a product | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-03 | descripcion | max_caracteres | no_publicado | no_corresponde | todos | todos | The help doesn't publish a maximum length for the description | no_publicado | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-04 | descripcion | completar | si | obligatoria | todos | cuando:va_a_google | Google doesn't accept a product with an empty description | oficial | confirmada_en_la_fuente | [sincronizar con Google](https://help.shopify.com/en/manual/online-sales-channels/marketplaces/google/getting-setup/syncing-products) | 24-dic-2026 | |
| SH-05 | descripcion | a_mano | Specifications, materials, measurements, care, and how it differs from similar products | recomendada | todos | todos | That's what Shopify recommends telling so that people and AI assistants understand it. Only with facts from the sheet | oficial | confirmada_en_la_fuente | [optimizar para IA](https://help.shopify.com/en/manual/promoting-marketing/seo/optimizing-store-for-ai) | 24-dic-2026 | |
| SH-06 | descripcion | a_mano | What the product isn't suitable for | recomendada | todos | todos | It's best to say so if the sheet has it: it can avoid a claim | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| SH-07 | titulo_seo | max_caracteres | 70 | obligatoria | todos | todos | The search engine title accepts up to 70 characters | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-08 | titulo_seo | max_caracteres | 60 | recomendada | todos | todos | Ideally that title doesn't go over 60 | oficial | confirmada_en_la_fuente | [título y meta](https://help.shopify.com/en/manual/promoting-marketing/seo/adding-keywords) | 24-dic-2026 | |
| SH-09 | titulo_seo | a_mano | The most searched word goes at the beginning | recomendada | todos | todos | Shopify recommends starting with what people search for | oficial | confirmada_en_la_fuente | [título y meta](https://help.shopify.com/en/manual/promoting-marketing/seo/adding-keywords) | 24-dic-2026 | |
| SH-10 | titulo_seo | completar | si | recomendada | todos | todos | It isn't required. It's worth writing: Shopify counts it among the most valuable fields for search engines | criterio_nuestro | no_corresponde | [título y meta](https://help.shopify.com/en/manual/promoting-marketing/seo/adding-keywords) | 24-dic-2026 | |
| SH-11 | descripcion_seo | max_caracteres | 320 | obligatoria | todos | todos | The summary for search engines accepts up to 320 characters | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-12 | descripcion_seo | max_caracteres | 160 | recomendada | todos | todos | Ideally that summary doesn't go over 160 | oficial | confirmada_en_la_fuente | [título y meta](https://help.shopify.com/en/manual/promoting-marketing/seo/adding-keywords) | 24-dic-2026 | |
| SH-13 | descripcion_seo | completar | si | recomendada | todos | todos | It isn't required. It's worth writing, with the fact that helps someone decide | criterio_nuestro | no_corresponde | [título y meta](https://help.shopify.com/en/manual/promoting-marketing/seo/adding-keywords) | 24-dic-2026 | |
| SH-14 | url_corta | formato_de_dato | sin_tildes_ni_espacios | obligatoria | todos | cuando:se_importa | It takes letters, numbers, and hyphens, without spaces. It's what identifies the product in the spreadsheet: for one that already exists, it isn't changed | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-15 | url_corta | completar | si | obligatoria | todos | cuando:se_importa + cuando:tiene_variantes | With variants, the spreadsheet requires it | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-16 | etiquetas | max_cantidad | 250 | obligatoria | todos | todos | A product can have up to 250 tags | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-17 | etiquetas | a_mano | Only letters, numbers, and hyphens, separated by commas, without accents or symbols | recomendada | todos | todos | That's how the help says to write them | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-18 | marca | max_caracteres | no_publicado | no_corresponde | todos | todos | The help doesn't publish a maximum length for the brand | no_publicado | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-19 | marca | a_mano | The store's name | recomendada | todos | cuando:lo_fabrico | If the seller makes the product, the brand is the name of their store | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-20 | marca | completar | si | recomendada | todos | todos | It isn't required. It's worth filling in: it's one of the facts Shopify passes to AI assistants | criterio_nuestro | no_corresponde | [optimizar productos para IA](https://help.shopify.com/en/manual/shopify-catalog/optimizing-products) | 24-dic-2026 | |
| SH-21 | categoria | a_mano | One from Shopify's list, with the full path or with its code | obligatoria | todos | todos | The category isn't made up. The list is in English | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-22 | categoria | completar | si | recomendada | todos | todos | It isn't required. It's worth choosing: a product without a recognizable category is left out of Shopify Catalog | criterio_nuestro | no_corresponde | [requisitos de Shopify Catalog](https://help.shopify.com/en/manual/shopify-catalog/requirements) | 24-dic-2026 | |
| SH-23 | categoria | a_mano | Left out of Shopify Catalog: weapons, replicas, toy weapons, swords and collectible weapons, smoking accessories, adult content, and prop money | recomendada | todos | todos | It's the catalog AI assistants read. It covers 3D-printed props and cosplay. The row is about that catalog, not about your own store | oficial | confirmada_en_la_fuente | [requisitos de Shopify Catalog](https://help.shopify.com/en/manual/shopify-catalog/requirements) | 24-dic-2026 | |
| SH-24 | tipo_de_producto | max_caracteres | no_publicado | no_corresponde | todos | todos | The help doesn't publish a maximum length. It's the store's own name, it doesn't come from a list | no_publicado | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-25 | codigo_propio | max_caracteres | no_publicado | no_corresponde | todos | todos | The help doesn't publish a maximum length for your own code (SKU) | no_publicado | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-26 | codigo_de_barras | max_cantidad | 20 | obligatoria | todos | todos | Up to 20 codes can be entered | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-27 | codigo_de_barras | max_caracteres | 255 | obligatoria | todos | todos | It applies to Custom and NS-PID codes. A factory code has its own number of digits | oficial | confirmada_en_la_fuente | [códigos de barras](https://help.shopify.com/en/manual/products/details/barcodes) | 24-dic-2026 | |
| SH-28 | codigo_de_barras | formato_de_dato | digitos:8,12,13,14 | obligatoria | todos | cuando:con_codigo_de_barras | An international barcode (GTIN) has 8, 12, 13, or 14 digits | oficial | confirmada_en_la_fuente | [códigos de barras](https://help.shopify.com/en/manual/products/details/barcodes) | 24-dic-2026 | |
| SH-29 | codigo_de_barras | a_mano | A code that isn't from GS1 isn't entered as gtin: | obligatoria | todos | todos | GS1 is the organization that issues official barcodes. Shopify saves one of your own as type Custom | oficial | confirmada_en_la_fuente | [códigos de barras](https://help.shopify.com/en/manual/products/details/barcodes) | 24-dic-2026 | |
| SH-30 | motivo_sin_codigo | a_mano | If there's no manufacturer's code either: mark This is a custom product in the Google & YouTube app | obligatoria | todos | cuando:sin_codigo_de_barras + cuando:va_a_google | It's for a product that has neither a barcode nor a manufacturer's code | oficial | confirmada_en_la_fuente | [app Google & YouTube](https://support.google.com/merchants/answer/13693394?hl=en) | 24-dic-2026 | |
| SH-31 | codigo_fabricante | a_mano | It's entered together with the brand in the Google & YouTube app | obligatoria | todos | cuando:sin_codigo_de_barras + cuando:va_a_google | It's the other route for a product without a barcode. The spreadsheet has no column for this | oficial | confirmada_en_la_fuente | [app Google & YouTube](https://support.google.com/merchants/answer/13693394?hl=en) | 24-dic-2026 | |
| SH-32 | codigo_fabricante | a_mano | One route only: if there's a brand and a code, even your own code, both go in. Custom product, only if there's no code at all | recomendada | todos | cuando:sin_codigo_de_barras + cuando:va_a_google | It applies to made-to-order products too. They're two different routes and aren't combined | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| SH-33 | variantes | a_mano | Up to 3 options per product | obligatoria | todos | todos | An option is what changes: color, size, material. It isn't the maximum number of variants, which we didn't find | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-34 | variantes | a_mano | Don't use the spreadsheet to change the value of an option that's already entered | obligatoria | todos | cuando:se_importa + cuando:tiene_variantes | If you change, for example, Blanco to Blanco mate, Shopify creates a new variant and deletes the old one | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-35 | precio | formato_de_dato | numero | obligatoria | todos | cuando:se_importa | It goes without a currency symbol, with a point for decimals: 15000.00 | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-36 | precio | completar | si | obligatoria | todos | todos | If it's missing, the spreadsheet leaves it at 0.00 | criterio_nuestro | no_corresponde | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-37 | precio_anterior | formato_de_dato | numero | obligatoria | todos | cuando:se_importa | It's written the same way as the price | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-38 | precio_anterior | a_mano | It's the price from before, not the sale price | obligatoria | todos | todos | It's for showing a discount. The price that's charged goes in precio | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-39 | peso | formato_de_dato | entero_g | obligatoria | todos | cuando:se_importa | The weight goes in grams, without decimals and without writing the unit | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-40 | paquete_medidas | a_mano | All four columns filled in, or none | obligatoria | todos | cuando:se_importa | They're the package's length, width, height, and unit | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-41 | visibilidad | completar | si | obligatoria | todos | cuando:se_importa | If the spreadsheet doesn't have the Status column, the product goes in active and on sale | criterio_nuestro | no_corresponde | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-42 | visibilidad | lista_de_valores | `active`, `draft`, `archived` | obligatoria | todos | cuando:se_importa | Active, draft, or archived, written in English | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-43 | visibilidad | a_mano | draft for a new product; for one that already exists, the value in the exported spreadsheet | recomendada | todos | todos | New products are reviewed as drafts before publishing. Moving something published to draft takes it off sale | criterio_nuestro | no_corresponde | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-44 | foto | max_cantidad | 250 | obligatoria | todos | todos | Up to 250 files per product, counting photos, videos, and 3D models together | oficial | confirmada_en_la_fuente | [agregar fotos](https://help.shopify.com/en/manual/products/product-media/add-media) | 24-dic-2026 | |
| SH-45 | foto | foto_max_px | 5000x5000 | obligatoria | todos | todos | No photo goes over 5000 by 5000 | oficial | confirmada_en_la_fuente | [fotos y videos](https://help.shopify.com/en/manual/products/product-media/product-media-types) | 24-dic-2026 | |
| SH-46 | foto | foto_max_megapixeles | 25 | obligatoria | todos | todos | No photo goes over 25 megapixels | oficial | confirmada_en_la_fuente | [fotos y videos](https://help.shopify.com/en/manual/products/product-media/product-media-types) | 24-dic-2026 | |
| SH-47 | foto | foto_max_mb | <20 | obligatoria | todos | todos | Each photo is under 20 MB | oficial | confirmada_en_la_fuente | [fotos y videos](https://help.shopify.com/en/manual/products/product-media/product-media-types) | 24-dic-2026 | |
| SH-48 | foto | foto_max_mb | 0.2 | recomendada | todos | todos | Ideally it's 200 KB or less | oficial | confirmada_en_la_fuente | [blog de Shopify](https://www.shopify.com/uk/blog/image-sizes) | 24-dic-2026 | |
| SH-49 | foto | a_mano | 2048 x 2048 px, square | recomendada | todos | todos | It's the size it recommends. It's a recommendation, not a minimum | oficial | confirmada_en_la_fuente | [fotos y videos](https://help.shopify.com/en/manual/products/product-media/product-media-types) | 24-dic-2026 | |
| SH-50 | foto | a_mano | More than 800 x 800 px | recomendada | todos | todos | Below that, the photo's zoom doesn't work | oficial | confirmada_en_la_fuente | [blog de Shopify](https://www.shopify.com/uk/blog/image-sizes) | 24-dic-2026 | |
| SH-51 | foto | foto_proporcion | 1:1 | recomendada | todos | todos | The guide gives the square photo as an example | oficial | confirmada_en_la_fuente | [blog de Shopify](https://www.shopify.com/uk/blog/image-sizes) | 24-dic-2026 | |
| SH-52 | foto | a_mano | Aspect ratio between 100:1 and 1:100 | obligatoria | todos | todos | It's the widest and the tallest it accepts | oficial | confirmada_en_la_fuente | [agregar fotos](https://help.shopify.com/en/manual/products/product-media/add-media) | 24-dic-2026 | |
| SH-53 | foto | foto_formatos | `jpg`, `png`, `webp`, `heic`, `gif`, `tiff`, `bmp`, `svg` | obligatoria | todos | todos | They're the file types it accepts | oficial | confirmada_en_la_fuente | [fotos y videos](https://help.shopify.com/en/manual/products/product-media/product-media-types) | 24-dic-2026 | |
| SH-54 | foto | foto_formatos | `jpg`, `png` | recomendada | todos | todos | They're the two it lists first | oficial | confirmada_en_la_fuente | [fotos y videos](https://help.shopify.com/en/manual/products/product-media/product-media-types) | 24-dic-2026 | |
| SH-55 | foto | a_mano | One public link for each photo, with a file name that doesn't end in _thumb, _small, or _medium | obligatoria | todos | cuando:se_importa | Shopify downloads the photo from that link and keeps its own copy | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-56 | foto | a_mano | no_publicado | no_corresponde | todos | todos | In the pages we read there's no rule on the background, text, or logo in the photo. If the product goes to Google, the ones in paginas/google.md apply | no_publicado | confirmada_en_la_fuente | [fotos y videos](https://help.shopify.com/en/manual/products/product-media/product-media-types) | 24-dic-2026 | |
| SH-57 | foto | aviso_ia | no_publicado | no_corresponde | todos | todos | We didn't find that it asks you to tell the buyer that a photo was made or retouched with AI. If it goes to Google, the disclosure in paginas/google.md applies | no_publicado | confirmada_en_la_fuente | [imágenes con IA](https://help.shopify.com/en/manual/ai-powered-tools/media-generation) | 24-dic-2026 | |
| SH-58 | texto_alternativo | max_caracteres | 512 | obligatoria | todos | todos | The text that describes the photo accepts up to 512 characters | oficial | confirmada_en_la_fuente | [texto alternativo](https://help.shopify.com/en/manual/products/product-media/add-alt-text) | 24-dic-2026 | |
| SH-59 | texto_alternativo | max_caracteres | 125 | recomendada | todos | todos | Ideally it doesn't go over 125 | oficial | confirmada_en_la_fuente | [texto alternativo](https://help.shopify.com/en/manual/products/product-media/add-alt-text) | 24-dic-2026 | |
| SH-60 | texto_alternativo | completar | si | recomendada | todos | todos | It isn't required. One for each photo is a good idea: it describes the image to someone who can't see it | criterio_nuestro | no_corresponde | [texto alternativo](https://help.shopify.com/en/manual/products/product-media/add-alt-text) | 24-dic-2026 | |
| SH-61 | video | a_mano | Up to 10 minutes, 1 GB, and 4K, in mp4, mov, or webm; or a YouTube or Vimeo link | obligatoria | todos | todos | They're the limits for a product video | oficial | confirmada_en_la_fuente | [fotos y videos](https://help.shopify.com/en/manual/products/product-media/product-media-types) | 24-dic-2026 | |
| SH-62 | modelo_3d | a_mano | A glb or usdz file of up to 500 MB | obligatoria | todos | todos | It's a model the buyer can turn on the screen. It isn't required | oficial | confirmada_en_la_fuente | [fotos y videos](https://help.shopify.com/en/manual/products/product-media/product-media-types) | 24-dic-2026 | |
| SH-63 | modelo_3d | a_mano | Think it over before uploading the model of a piece that's sold printed | recomendada | todos | cuando:lo_fabrico | Showing the model can make it easier for someone to copy it | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| SH-64 | planilla | a_mano | Up to 15 MB | obligatoria | todos | cuando:se_importa | It's the maximum size of the file that's imported | oficial | confirmada_en_la_fuente | [importar productos](https://help.shopify.com/en/manual/products/import-export/import-products) | 24-dic-2026 | |
| SH-65 | planilla | a_mano | CSV saved in UTF-8 | obligatoria | todos | cuando:se_importa | It's the text format that keeps accents and ñ | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-66 | planilla | a_mano | No empty cell in a column you don't want to touch | obligatoria | todos | cuando:se_importa | When updating, an empty cell deletes the data that was there. To leave something untouched, take out the entire column | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-67 | planilla | a_mano | To update: URL handle, Title, and the Overwrite products with matching handles checkbox | obligatoria | todos | cuando:se_importa | Without the two columns and the marked checkbox, what's already there isn't updated | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-68 | planilla | a_mano | Option1 name and Option1 value always go in | obligatoria | todos | cuando:se_importa + cuando:tiene_variantes | If those columns are missing, the variants are deleted | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-69 | planilla | a_mano | Barcode or Barcodes, never both columns at once | obligatoria | todos | cuando:se_importa | In Barcodes, each code has its type in front, like gtin: and the digits, and they're separated with semicolons | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-70 | planilla | a_mano | Don't sort the rows in Excel | obligatoria | todos | cuando:se_importa | Photos and variants can be lost | oficial | confirmada_en_la_fuente | [exportar productos](https://help.shopify.com/en/manual/products/import-export/export-products) | 24-dic-2026 | |
| SH-71 | planilla | a_mano | Don't fill in the Google Shopping / columns to send data to Google | recomendada | todos | cuando:se_importa + cuando:va_a_google | The Google & YouTube app doesn't use them | oficial | confirmada_en_la_fuente | [columnas del CSV](https://help.shopify.com/en/manual/products/import-export/using-csv) | 24-dic-2026 | |
| SH-72 | cuenta | a_mano | Starter plan or higher, and each product published, with a title, a photo, a price above zero, and no sensitive content | recomendada | todos | todos | That's what Shopify Catalog asks for. The account's history and age count too | oficial | confirmada_en_la_fuente | [requisitos de Shopify Catalog](https://help.shopify.com/en/manual/shopify-catalog/requirements) | 24-dic-2026 | |
| SH-73 | cuenta | a_mano | The store's policies complete and up to date | recomendada | todos | todos | AI assistants check them to answer the buyer | oficial | confirmada_en_la_fuente | [optimizar productos para IA](https://help.shopify.com/en/manual/shopify-catalog/optimizing-products) | 24-dic-2026 | |
| SH-74 | cuenta | a_mano | A return policy, terms, contact details in plain sight, and a payment method | obligatoria | todos | cuando:va_a_google | That's what the Google channel asks for to send the products | oficial | confirmada_en_la_fuente | [requisitos del canal Google](https://help.shopify.com/en/manual/online-sales-channels/marketplaces/google/requirements) | 24-dic-2026 | |
| SH-75 | cuenta | a_mano | Nothing that's illegal where it's sold | obligatoria | todos | todos | The seller is responsible, not Shopify | oficial | confirmada_en_la_fuente | [política de uso](https://www.shopify.com/legal/aup) | 24-dic-2026 | |
| SH-76 | cuenta | a_mano | Nothing that infringes trademarks or copyright | obligatoria | todos | todos | It goes against the terms. What stops a listing is in temas/marcas_y_personajes.md and temas/licencias_3d.md | oficial | confirmada_en_la_fuente | [términos de servicio](https://www.shopify.com/legal/terms) | 24-dic-2026 | |
| SH-77 | cuenta | a_mano | No robot that goes into Shopify or copies information | obligatoria | todos | todos | The terms prohibit it. To upload products, use the spreadsheet or the official connector | oficial | confirmada_en_la_fuente | [términos de servicio](https://www.shopify.com/legal/terms) | 24-dic-2026 | |

**Three clarifications**

- **`tipo_de_producto`, `precio_anterior`, and `modelo_3d`** are keys specific to this file. Section 5 says where each one comes from.
- **Title without a published maximum.** If the product also goes to Google, the title meets the limit in `paginas/google.md`.
- **Photos with AI.** Shopify has its own AI editor and lets you use the result to sell. It puts an invisible mark on those images that can't be removed ([images with AI](https://help.shopify.com/en/manual/ai-powered-tools/media-generation)). It says nothing about ones made with another AI.

## 3. How it ranks results

**What Shopify says**

- **AI assistants.** Shopify Catalog is the catalog that passes them the products. It uses title, description, images, type, brand, collections, tags, barcode, and variants ([optimize products for AI](https://help.shopify.com/en/manual/shopify-catalog/optimizing-products)).
- **Search engines.** The title for search engines is one of the most valuable fields, with the important word at the beginning ([title and meta](https://help.shopify.com/en/manual/promoting-marketing/seo/adding-keywords)).
- **Data machines read.** The store's design (the "theme") can publish the product's data in a format for search engines. The Horizon theme already does ([structured data filter](https://shopify.dev/docs/api/liquid/filters/structured_data)).
- **`agents.md` and `llms.txt`.** They're files for AIs. The store publishes them on its own: there's nothing to do ([catalog and AI channels](https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts/products)). Google says it doesn't use them ([Google Search's AI guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)).

**Which assistants it can appear in**

| Where | What it requires | Source |
|---|---|---|
| ChatGPT | Selling to customers in the United States. The store can be in another country. Products go in on their own through Shopify Catalog, with no extra commission | [selling in ChatGPT](https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts/chatgpt) |
| Google's AI Mode and Gemini, with buying inside | Selling to customers in the United States, Canada, or Australia | [selling in AI Mode and Gemini](https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts/google) |

Anyone who sells only in their own country doesn't get into those two. They can still be found because search engines and AIs crawl the web ([catalog and AI channels](https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts/products)), and through Google's free listings (`paginas/google.md`).

**What isn't known:** how much each fact weighs. Shopify doesn't publish it and makes clear that each assistant adds its own factors ([optimize products for AI](https://help.shopify.com/en/manual/shopify-catalog/optimizing-products)).

**Text and photos improve:** title, description, type, brand, tags, correctly entered variants, photos, alt text, and the two fields for search engines.

**Text and photos don't improve:** price, shipping, reviews, and the account's history and age.

Filling everything in helps them understand the product. It doesn't guarantee a place or a sale.

## 4. How to export and upload products

We didn't go into any account: the names of buttons and columns come from the help, and the advice on not losing data is ours. If your screen is in Spanish, the buttons have different names.

### Getting out what you already have

1. Go into your store's admin and open `Products`.
2. Tap `Export` and choose to get all the products in a CSV file (a text spreadsheet).
3. Download the file. If you have products with more than 100 variants, it comes by email ([export products](https://help.shopify.com/en/manual/products/import-export/export-products)).
4. Save an untouched copy, with the name it comes with. You'll need it if something goes wrong.
5. Give the file to your AI. Don't give it customers or orders: they aren't needed.

The spreadsheet has the catalog with the links to the photos, the alt text, and the fields for search engines.

### Uploading with the spreadsheet

1. The AI fills in a copy of your spreadsheet and doesn't change the headers. If your store hasn't exported anything yet, it builds one as the next part says. If your spreadsheet has columns with other names, yours count: Shopify still accepts the old ones ([CSV columns](https://help.shopify.com/en/manual/products/import-export/using-csv)).
2. **New product:** `Status` is `draft` (`SH-43`).
3. **Product that already exists:** `URL handle` and `Status` stay as they came. The spreadsheet carries only the columns being changed, plus `URL handle`, `Title`, `Status`, and the option ones if there are variants. If your spreadsheet has a weight, it stays as it is.
4. Check that there are no empty cells in anything you don't want to touch: they delete the data (`SH-66`).
5. In `Products`, tap `Import` and upload the file ([import products](https://help.shopify.com/en/manual/products/import-export/import-products)).
6. If you're updating, mark `Overwrite products with matching handles`. If it's all new, don't mark it (our own advice).
7. Test with a single product first (our own advice). Open it, compare it with the listing, and only then upload the rest.
8. When the new products are right, change them from draft to active.

**Building the spreadsheet from scratch.** Only for a store that hasn't exported anything yet. If you already have a product uploaded, export it and use your spreadsheet.

The headers are these 42, in this order ([CSV columns](https://help.shopify.com/en/manual/products/import-export/using-csv)). `Collection` and the ones that change with each store were left out: prices by market, `Included /`, and `Google Shopping /`.

```
Title,URL handle,Description,Vendor,Product category,Type,Tags,Published on online store,Status,SKU,Barcodes,Option1 name,Option1 value,Option1 LinkedTo,Option2 name,Option2 value,Option2 LinkedTo,Option3 name,Option3 value,Option3 LinkedTo,Price,Compare-at price,Cost per item,Charge tax,Inventory tracker,Inventory quantity,Continue selling when out of stock,Weight value (grams),Weight unit for display,Packed product length,Packed product width,Packed product height,Packed product dimension unit,Requires shipping,Fulfillment service,Product image URL,Image position,Image alt text,Variant image URL,Gift card,SEO title,SEO description
```

What we read explains the columns, not how the rows are laid out. **This layout is our own advice and we didn't test it in a store:**

| Row | What it carries |
|---|---|
| The product's first | All the product's data, the first variant, and `foto_1`. `Status` is `draft` |
| One more for each variant that follows | The same `URL handle`, and that variant's data: `Option1 name` and `Option1 value`, `SKU`, `Barcodes`, `Price`, weight, and the package's four columns |
| One more for each photo that didn't fit | Only `URL handle`, `Product image URL`, `Image position`, and `Image alt text` |

- **Each variant's photo** goes in its row twice: in `Product image URL`, with its `Image position` and its `Image alt text`, and in `Variant image URL`.
- **Without variants,** the `Option` columns stay empty.
- **What the sheet doesn't say stays empty,** in `Inventory tracker` and `Continue selling when out of stock` too. Look at it on the screen before activating the product.
- **Import a single product first,** as a draft, and check that all the variants are there, each one with its photo.

**Photos by spreadsheet.** Each photo needs a public link (`SH-55`). If you only have them on your phone or computer, import the texts and upload the photos by hand.

**What isn't written in the spreadsheet.** `no_tiene`, `no_aplica`, and `FALTA` are sheet words. If the product has no barcode, for a new product that cell stays empty.

### Uploading by hand

This works for a few products. We didn't see that screen: go by the names in section 5 and by what yours shows. Create the product in `Products` and paste each block of the listing into its field. If it lets you choose the status, leave it as a draft, review it, and then activate it.

### Uploading with the AI connector

It's a permission for your AI to work inside your store. It's optional.

- **Where it is.** In Claude it's installed from its list of connectors, on a computer. It isn't in Shopify's app store, and Shopify doesn't charge extra. There are similar ones for ChatGPT and Gemini ([connector for Claude](https://help.shopify.com/en/manual/ai-powered-tools/connecting-ai-tools/shopify-connector-for-claude)).
- **What permission you give.** You go into your account and choose read only, or changes too. To lower the permission you have to uninstall it and install it again ([authorize access](https://help.shopify.com/en/manual/ai-powered-tools/connecting-ai-tools/authorizing-access)).
- **What it does.** It creates and edits products, prices, descriptions, collections, stock, discounts, and design. It takes photos of up to 20 MB each in the chat, or by public link. It doesn't take video or 3D models ([connector for Claude](https://help.shopify.com/en/manual/ai-powered-tools/connecting-ai-tools/shopify-connector-for-claude)).
- **What it doesn't do.** It doesn't move or refund money, and it doesn't change the plan, payments, taxes, or domain ([considerations about AI](https://help.shopify.com/en/manual/ai-powered-tools/connecting-ai-tools/considerations)).
- **Who is responsible.** You are: Shopify doesn't review what the AI changes. What you share falls under the rules of that AI's company ([considerations about AI](https://help.shopify.com/en/manual/ai-powered-tools/connecting-ai-tools/considerations)).
- **With many products.** It changes them one by one, and a large batch can stop halfway ([considerations about AI](https://help.shopify.com/en/manual/ai-powered-tools/connecting-ai-tools/considerations)). With more than 20 or 30, the spreadsheet is better (our own advice).

Before the AI changes anything, ask it to show you what it's going to touch, and save the exported spreadsheet.

### Sending the products to Google

It's done with the Google & YouTube app, which passes them to Merchant Center, Google's account for products. What Google requires is in `paginas/google.md`. To choose what data goes to each channel without changing the store, there's [channel mapping](https://help.shopify.com/en/manual/shopify-catalog/mapping).

## 5. Order of the fields on the screen

We didn't see the upload screen. **This is the order of the spreadsheet columns.** If your screen shows them in another order, follow the one on your screen.

| orden | campo | en_la_pantalla | en_la_planilla | accion | sale_de |
|---|---|---|---|---|---|
| 1 | titulo | sin_confirmar | Title | pegar | lista |
| 2 | url_corta | sin_confirmar | URL handle | pegar | lista |
| 3 | descripcion | sin_confirmar | Description | pegar | lista |
| 4 | marca | sin_confirmar | Vendor | pegar | lista |
| 5 | categoria | sin_confirmar | Product category | elegir | lista |
| 6 | tipo_de_producto | sin_confirmar | Type | pegar | nombre, categoria |
| 7 | etiquetas | sin_confirmar | Tags | pegar | lista |
| 8 | visibilidad | sin_confirmar | Status | elegir | lista |
| 9 | codigo_propio | sin_confirmar | SKU | pegar | lista |
| 10 | codigo_de_barras | sin_confirmar | Barcodes | pegar | lista |
| 11 | variantes | sin_confirmar | Option1 name, Option1 value, Option2 name, Option2 value, Option3 name, Option3 value | elegir | lista |
| 12 | precio | sin_confirmar | Price | pegar | lista |
| 13 | precio_anterior | sin_confirmar | Compare-at price | pegar | precio |
| 14 | stock | sin_confirmar | Inventory quantity | pegar | lista |
| 15 | peso | sin_confirmar | Weight value (grams) | pegar | lista |
| 16 | paquete_medidas | sin_confirmar | Packed product length, Packed product width, Packed product height, Packed product dimension unit | pegar | lista |
| 17 | foto_1 | sin_confirmar | Product image URL | subir | lista |
| 18 | texto_alternativo_1 | sin_confirmar | Image alt text | pegar | lista |
| 19 | video | sin_confirmar | no_tiene | subir | lista |
| 20 | modelo_3d | sin_confirmar | no_tiene | subir | otro_modelo_3d |
| 21 | titulo_seo | sin_confirmar | SEO title | pegar | lista |
| 22 | descripcion_seo | sin_confirmar | SEO description | pegar | lista |
| 23 | codigo_fabricante | sin_confirmar | no_tiene | pegar | lista |
| 24 | motivo_sin_codigo | This is a custom product | no_tiene | elegir | lista |

- **The photos that follow.** `foto_2` and the rest use the same column, and `Image position` gives each one's place. A variant's photo goes in `Variant image URL`. Each photo has its alt text.
- **If there's a sale.** `precio` carries the sheet's `precio_oferta`, which is what's charged. `precio_anterior` carries the sheet's `precio`. If there's no sale, `precio_anterior` isn't filled in.
- **The last two fields** are entered in the Google & YouTube app and only if the product goes to Google. One of the two is used: with a brand and a code, even your own, `codigo_fabricante` goes in; `This is a custom product` is marked only if there's no code at all (`SH-32`). It's the same way as in `google.md`.
- **What has no column of its own** in the list we read (material, product measurements, what's included, care, days to ship, warranty) goes in the description.
- **Fields added by your store.** If your exported spreadsheet has columns with `product.metafields` in the name, the AI fills them in with facts from the sheet. If it doesn't have them, it doesn't make them up.

**Other columns you'll see:** `Collection` (only when importing), `Published on online store`, `Option1 LinkedTo` (and the same with 2 and 3), `Price / International`, `Compare-at price / International`, `Cost per item`, `Charge tax`, `Inventory tracker`, `Continue selling when out of stock`, `Weight unit for display`, `Requires shipping`, `Fulfillment service`, `Included / [Primary]`, `Included / International`, `Gift card`, and the ones that start with `Google Shopping /` ([CSV columns](https://help.shopify.com/en/manual/products/import-export/using-csv)). The AI doesn't fill them in or change them on its own.

## 6. What we couldn't verify

**About the account and the screen**

- The names and order of the fields on the upload screen, the options that appear when you tap `Export`, and what the buttons are called in Spanish.
- The steps for uploading a product by hand.
- The real headers of a store: they can change a little. That's why you start from an exported spreadsheet, if there is one.
- How variants and photos are laid out in rows, and how the description's line breaks are written. Copy the layout of the exported spreadsheet. If there isn't one, the layout in section 4 is ours and is untested.
- What goes in `Inventory tracker` and `Continue selling when out of stock` for a product that's made to order.
- The price of the plans and the payment methods in each country.

**About the limits**

- The maximum length of the title, description, brand, product type, SKU, and `URL handle`: the spreadsheet page doesn't say.
- The maximum number of variants per product: we didn't find it in the pages we read. It may be in another one.
- Whether the weight in the spreadsheet is with the package or without it. For a new product we use the weight of the product alone. If it's already uploaded and your spreadsheet has a weight, that one stays as it is.
- Which side of the package is the length. We put the depth in `Packed product length`, the width in `width`, and the height in `height`. That's our own advice. If the product is already uploaded, its three measurements stay as they are.
- Whether a tag with an accent gives an error or just works less well.
- The numbers for the title and the summary for search engines, and the ones for the barcode, come from two help pages. Each row carries a single link; it still has to be checked which of the two has each number.

**About Google and AI**

- **Two pages that don't say the same thing.** One Shopify page mentions free listings only for sellers in the United States ([sync with Google](https://help.shopify.com/en/manual/online-sales-channels/marketplaces/google/getting-setup/syncing-products)). Google's table includes the six countries in this file ([countries and currencies](https://support.google.com/merchants/answer/160637?hl=en)), and another Shopify page points to that table ([Google channel requirements](https://help.shopify.com/en/manual/online-sales-channels/marketplaces/google/requirements)). We went with Google's.
- Whether the Google & YouTube app tells Google that a title or a description was made with AI.
- Whether the invisible mark Shopify puts on its AI images is the one Google requires.
- Whether the manufacturer's code can go in through the spreadsheet. `Barcodes` accepts an `NS-PID` type for the manufacturer's code, meant for European Union customs ([barcodes](https://help.shopify.com/en/manual/products/details/barcodes)). It doesn't say that Google picks it up.
- Whether the option names have to be in English for Google. The app's help says so when talking about books and doesn't make clear whether it applies to everything ([Google & YouTube app](https://support.google.com/merchants/answer/13693394?hl=en)). It's best to test with one product.
- Which themes, besides Horizon, publish the complete data for search engines.

**How it was read:** Shopify's help, in the text version the company itself publishes for programs. Those pages don't show the date of their last change.
