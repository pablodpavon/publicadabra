# WooCommerce

Everything that says `oficial` was read on the official page on 24-dic-2026, for WooCommerce version 11.4.1. No account was opened.

## 1. Countries and who it suits

- prefijo: WC
- paises: argentina, mexico, chile, colombia, peru, uruguay
- canales: no_tiene

**What it is.** A program that turns a site made with WordPress into a store. The store is yours and it's on your own site, not on a platform shared with other sellers.

**Where it works.** It's installed on your site, so it doesn't depend on the country (that's our reading). Each country's payment and shipping methods come as separate plugins, which we didn't review.

**It suits you if** you already have a WordPress site and someone to maintain it.

**Think twice if** you don't want to deal with the technical side. Backups, updates, and being found by search engines are up to you.

**Who is responsible for what you sell.** You are, as the owner of the site (our reading). Your country's law, the service that hosts your site, and the payment method count too. Having your own store doesn't entitle you to sell other people's characters, crests, or logos: see `temas/marcas_y_personajes.md`.

## 2. Rule table

WooCommerce publishes almost no maximum lengths. That's why there are many `no_publicado` rows: we looked for the number and it isn't there.

Rows with `cuando:va_a_google` apply only if you also chose Google. The ones with a source come mostly from the Google for WooCommerce extension. Google's own rules are in `paginas/google.md`. Rows with `cuando:se_importa` apply only if you upload with the spreadsheet.

| id | campo | tipo | valor | exigencia | pais | alcance | regla | nivel | rotulo | fuente | leido | rige_desde |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WC-01 | titulo | completar | si | obligatoria | todos | todos | The name is required in the spreadsheet | oficial | confirmada_en_la_fuente | [esquema de la planilla](https://github.com/woocommerce/woocommerce/wiki/Product-CSV-Import-Schema) | 24-dic-2026 | |
| WC-02 | titulo | max_caracteres | no_publicado | no_corresponde | todos | todos | We didn't find a maximum length for the name | no_publicado | confirmada_en_la_fuente | [esquema de la planilla](https://github.com/woocommerce/woocommerce/wiki/Product-CSV-Import-Schema) | 24-dic-2026 | |
| WC-03 | descripcion_corta | completar | si | recomendada | todos | todos | It's worth always filling it in: if it exists, it's the one WooCommerce passes to search engines, instead of the long one | criterio_nuestro | no_corresponde | [código de datos para buscadores](https://github.com/woocommerce/woocommerce/blob/11.4.1/plugins/woocommerce/includes/class-wc-structured-data.php) | 24-dic-2026 | |
| WC-04 | descripcion_corta | max_caracteres | no_publicado | no_corresponde | todos | todos | We didn't find a maximum length for the short description | no_publicado | confirmada_en_la_fuente | [esquema de la planilla](https://github.com/woocommerce/woocommerce/wiki/Product-CSV-Import-Schema) | 24-dic-2026 | |
| WC-05 | descripcion | completar | si | obligatoria | todos | todos | We always ask for the long one. To go to Google, at least one of the two is needed | criterio_nuestro | no_corresponde | [productos en Google](https://woocommerce.com/document/google-for-woocommerce/products-on-google/) | 24-dic-2026 | |
| WC-06 | descripcion | max_caracteres | no_publicado | no_corresponde | todos | todos | We didn't find a maximum length for the description inside the store | no_publicado | confirmada_en_la_fuente | [esquema de la planilla](https://github.com/woocommerce/woocommerce/wiki/Product-CSV-Import-Schema) | 24-dic-2026 | |
| WC-07 | descripcion | max_caracteres | 5000 | recomendada | todos | cuando:va_a_google | Up to 5000 characters reach Google: the rest is cut off. In your store it shows in full | oficial | confirmada_en_la_fuente | [productos en Google](https://woocommerce.com/document/google-for-woocommerce/products-on-google/) | 24-dic-2026 | |
| WC-08 | titulo_seo | max_caracteres | no_publicado | no_corresponde | todos | todos | WooCommerce alone doesn't have this field. An SEO plugin adds it, with its own limit | no_publicado | confirmada_en_la_fuente | [código del exportador](https://github.com/woocommerce/woocommerce/blob/11.4.1/plugins/woocommerce/includes/export/class-wc-product-csv-exporter.php) | 24-dic-2026 | |
| WC-09 | descripcion_seo | max_caracteres | no_publicado | no_corresponde | todos | todos | WooCommerce alone doesn't have this field. An SEO plugin adds it, with its own limit | no_publicado | confirmada_en_la_fuente | [código del exportador](https://github.com/woocommerce/woocommerce/blob/11.4.1/plugins/woocommerce/includes/export/class-wc-product-csv-exporter.php) | 24-dic-2026 | |
| WC-10 | etiquetas | max_caracteres | no_publicado | no_corresponde | todos | todos | We didn't find a maximum length for tags | no_publicado | confirmada_en_la_fuente | [esquema de la planilla](https://github.com/woocommerce/woocommerce/wiki/Product-CSV-Import-Schema) | 24-dic-2026 | |
| WC-11 | etiquetas | a_mano | Separated by commas | obligatoria | todos | cuando:se_importa | In the spreadsheet, tags are separated by commas | oficial | confirmada_en_la_fuente | [esquema de la planilla](https://github.com/woocommerce/woocommerce/wiki/Product-CSV-Import-Schema) | 24-dic-2026 | |
| WC-12 | todos_los_textos | a_mano | Meet the limits in `paginas/google.md` too | recomendada | todos | cuando:va_a_google | What you enter in your store is what goes to Google: it has to fit within both sets of limits | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| WC-13 | todos_los_textos | a_mano | Read each text in full before publishing | recomendada | todos | cuando:texto_hecho_con_ia | Google Search asks you to review by hand what an AI writes, alt texts included. We take it as advice for your store | criterio_nuestro | no_corresponde | [uso de contenido con IA, Google Search](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content) | 24-dic-2026 | |
| WC-14 | todos_los_textos | aviso_ia | no_publicado | no_corresponde | todos | todos | We didn't find a rule that limits texts made with AI in your own store, or one that requires you to disclose them | no_publicado | sin_confirmar | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-15 | tipo_de_producto | a_mano | `variable` in the product's row and `variation` in each variant's | obligatoria | todos | cuando:tiene_variantes + cuando:se_importa | In the spreadsheet, a product with variants has a row of its own and another for each combination | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-16 | codigo_propio | completar | si | recomendada | todos | todos | It's worth giving each product its own code: with it you can find the product to update it by spreadsheet | criterio_nuestro | no_corresponde | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-17 | codigo_propio | a_mano | A different one per product and per variant | obligatoria | todos | todos | Your own code isn't repeated | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-18 | codigo_propio | max_caracteres | no_publicado | no_corresponde | todos | todos | We didn't find a maximum length for your own code | no_publicado | confirmada_en_la_fuente | [esquema de la planilla](https://github.com/woocommerce/woocommerce/wiki/Product-CSV-Import-Schema) | 24-dic-2026 | |
| WC-19 | codigo_de_barras | formato_de_dato | digitos:8,12,13,14 | obligatoria | todos | cuando:con_codigo_de_barras + cuando:va_a_google | The barcode that goes to Google has 8, 12, 13, or 14 digits | oficial | confirmada_en_la_fuente | [productos en Google](https://woocommerce.com/document/google-for-woocommerce/products-on-google/) | 24-dic-2026 | |
| WC-20 | codigo_de_barras | a_mano | Leave the field empty | recomendada | todos | cuando:sin_codigo_de_barras | If the product has no barcode, the field goes empty. Don't write `no_tiene` or make one up | criterio_nuestro | no_corresponde | [identificadores, ayuda de Google](https://support.google.com/merchants/answer/160161?hl=en) | 24-dic-2026 | |
| WC-21 | codigo_fabricante | completar | si | recomendada | todos | cuando:sin_codigo_de_barras + cuando:va_a_google | Without a barcode, it's best to send the brand and the manufacturer's code. If you make it, your own code works, one for each variant. If you resell it, only the manufacturer's | criterio_nuestro | no_corresponde | [identificadores, ayuda de Google](https://support.google.com/merchants/answer/160161?hl=en) | 24-dic-2026 | |
| WC-22 | codigo_fabricante | max_caracteres | 70 | obligatoria | todos | cuando:va_a_google | The manufacturer's code that goes to Google accepts up to 70 characters | oficial | confirmada_en_la_fuente | [productos en Google](https://woocommerce.com/document/google-for-woocommerce/products-on-google/) | 24-dic-2026 | |
| WC-23 | codigo_fabricante | a_mano | Enter it in the Google for WooCommerce tab, or with one rule for all | recomendada | todos | cuando:va_a_google | The Google extension asks for it in its own tab. A rule can take it from each product's own code | oficial | confirmada_en_la_fuente | [productos en Google](https://woocommerce.com/document/google-for-woocommerce/products-on-google/) | 24-dic-2026 | |
| WC-24 | codigo_fabricante | a_mano | Check that the leading zeros aren't lost | recomendada | todos | cuando:se_importa | A spreadsheet program can delete the zeros at the start of the code | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-25 | codigo_fabricante | a_mano | WooCommerce 11.4 or newer | recomendada | todos | cuando:se_importa | The MPN column exists since version 11.4 | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-26 | marca | completar | si | recomendada | todos | todos | It's worth always filling it in. If you make it, it's your business name | criterio_nuestro | no_corresponde | [identificadores, ayuda de Google](https://support.google.com/merchants/answer/160161?hl=en) | 24-dic-2026 | |
| WC-27 | marca | max_caracteres | no_publicado | no_corresponde | todos | todos | We didn't find a maximum length for the brand | no_publicado | confirmada_en_la_fuente | [código de marcas](https://github.com/woocommerce/woocommerce/blob/11.4.1/plugins/woocommerce/includes/admin/class-wc-admin-brands.php) | 24-dic-2026 | |
| WC-28 | marca | a_mano | Enter it in the Google for WooCommerce tab, or with one rule for all | recomendada | todos | cuando:va_a_google | The brand doesn't go to Google on its own from the attributes | oficial | confirmada_en_la_fuente | [productos en Google](https://woocommerce.com/document/google-for-woocommerce/products-on-google/) | 24-dic-2026 | |
| WC-29 | color | a_mano | Enter it in the Google for WooCommerce tab, or with one rule for all | recomendada | todos | cuando:va_a_google | The color doesn't go to Google on its own from the attributes | oficial | confirmada_en_la_fuente | [productos en Google](https://woocommerce.com/document/google-for-woocommerce/products-on-google/) | 24-dic-2026 | |
| WC-30 | material | a_mano | Enter it in the Google for WooCommerce tab, or with one rule for all | recomendada | todos | cuando:va_a_google | The material doesn't go to Google on its own from the attributes | oficial | confirmada_en_la_fuente | [productos en Google](https://woocommerce.com/document/google-for-woocommerce/products-on-google/) | 24-dic-2026 | |
| WC-31 | caracteristicas | a_mano | If there's a size, enter it in the Google for WooCommerce tab, or with one rule for all | recomendada | todos | cuando:va_a_google | The size doesn't go to Google on its own from the attributes | oficial | confirmada_en_la_fuente | [productos en Google](https://woocommerce.com/document/google-for-woocommerce/products-on-google/) | 24-dic-2026 | |
| WC-32 | caracteristicas | max_caracteres | no_publicado | no_corresponde | todos | todos | We didn't find a maximum length for an attribute's name or value | no_publicado | confirmada_en_la_fuente | [esquema de la planilla](https://github.com/woocommerce/woocommerce/wiki/Product-CSV-Import-Schema) | 24-dic-2026 | |
| WC-33 | categoria | max_caracteres | no_publicado | no_corresponde | todos | todos | We didn't find a maximum length. You create the categories yourself | no_publicado | confirmada_en_la_fuente | [esquema de la planilla](https://github.com/woocommerce/woocommerce/wiki/Product-CSV-Import-Schema) | 24-dic-2026 | |
| WC-34 | categoria | a_mano | Levels with `>` and several categories with commas. A comma inside the name is written `\,` | obligatoria | todos | cuando:se_importa | That's how categories are written in the spreadsheet: Hogar > Cocina | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-35 | variantes | a_mano | In `Parent`, the product's own code | obligatoria | todos | cuando:tiene_variantes + cuando:se_importa | The Parent column joins each variant to its product | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-36 | descripcion_aduana | max_caracteres | 35 | obligatoria | todos | todos | Only if you sell to another country: a description for customs, in plain text, of up to 35 characters | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-37 | precio | completar | si | obligatoria | todos | todos | We always ask for the price: it's needed to sell. The person decides it | criterio_nuestro | no_corresponde | [productos en Google](https://woocommerce.com/document/google-for-woocommerce/products-on-google/) | 24-dic-2026 | |
| WC-38 | precio | a_mano | Above zero | obligatoria | todos | cuando:va_a_google | A product with a zero price doesn't go to Google | oficial | confirmada_en_la_fuente | [productos en Google](https://woocommerce.com/document/google-for-woocommerce/products-on-google/) | 24-dic-2026 | |
| WC-39 | precio | formato_de_dato | numero | obligatoria | todos | cuando:se_importa | In the spreadsheet the price is only a number, without a currency: 15000.00 | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-40 | precio_oferta | formato_de_dato | numero | obligatoria | todos | cuando:se_importa | In the spreadsheet the sale price is only a number, without a currency | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-41 | disponibilidad | lista_de_valores | `1`, `0` | obligatoria | todos | cuando:se_importa | Yes-or-no columns are filled in with 1 for yes and 0 for no | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-42 | paquete_peso | completar | si | recomendada | todos | todos | It's needed if your store calculates shipping by weight. Use the closed package's | criterio_nuestro | no_corresponde | [esquema de la planilla](https://github.com/woocommerce/woocommerce/wiki/Product-CSV-Import-Schema) | 24-dic-2026 | |
| WC-43 | paquete_peso | formato_de_dato | numero | obligatoria | todos | cuando:se_importa | Only the number, without letters. The unit is your store's and appears in the column's name | oficial | confirmada_en_la_fuente | [esquema de la planilla](https://github.com/woocommerce/woocommerce/wiki/Product-CSV-Import-Schema) | 24-dic-2026 | |
| WC-44 | paquete_medidas | completar | si | recomendada | todos | todos | They're needed if your store calculates shipping by measurements. Use the closed package's | criterio_nuestro | no_corresponde | [esquema de la planilla](https://github.com/woocommerce/woocommerce/wiki/Product-CSV-Import-Schema) | 24-dic-2026 | |
| WC-45 | paquete_medidas | a_mano | One number per column, without letters: length, width, and height | obligatoria | todos | cuando:se_importa | Each measurement goes in its column. The unit is your store's | oficial | confirmada_en_la_fuente | [esquema de la planilla](https://github.com/woocommerce/woocommerce/wiki/Product-CSV-Import-Schema) | 24-dic-2026 | |
| WC-46 | paquete_medidas | a_mano | Enter all three | recomendada | todos | cuando:va_a_google | They go to Google only if all three are there: length, width, and height | oficial | confirmada_en_la_fuente | [productos en Google](https://woocommerce.com/document/google-for-woocommerce/products-on-google/) | 24-dic-2026 | |
| WC-47 | visibilidad | lista_de_valores | `1`, `0`, `-1`, `2` | obligatoria | todos | cuando:se_importa | 1 is published, 0 is private, -1 is draft, and 2 is pending | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-48 | visibilidad | a_mano | New product: draft. Product that's already published: leave the value it has | recomendada | todos | todos | It's best to upload new products as drafts and publish them after reviewing them | criterio_nuestro | no_corresponde | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-49 | visibilidad | a_mano | Published and visible, after reviewing it | recomendada | todos | cuando:va_a_google | While it's a draft, private, or hidden, the product doesn't go to Google | oficial | confirmada_en_la_fuente | [productos en Google](https://woocommerce.com/document/google-for-woocommerce/products-on-google/) | 24-dic-2026 | |
| WC-50 | foto_1 | completar | si | obligatoria | todos | cuando:va_a_google | Without a photo, the product doesn't go to Google | oficial | confirmada_en_la_fuente | [productos en Google](https://woocommerce.com/document/google-for-woocommerce/products-on-google/) | 24-dic-2026 | |
| WC-51 | foto_1 | a_mano | The first link in the Images column | obligatoria | todos | cuando:se_importa | The first photo in the list becomes the main one | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-52 | foto | a_mano | Direct links to each photo, separated by commas | obligatoria | todos | cuando:se_importa | By spreadsheet, photos go in with their link. If the site where they are blocks the download, they don't go in | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-53 | foto | foto_min_px | 800x800 | recomendada | todos | todos | The page recommends at least 800 by 800, and more if there's fine detail | oficial | confirmada_en_la_fuente | [fotos y galerías](https://woocommerce.com/document/adding-product-images-and-galleries/) | 24-dic-2026 | |
| WC-54 | foto | foto_proporcion | no_publicado | no_corresponde | todos | todos | We didn't find a required shape | no_publicado | confirmada_en_la_fuente | [fotos y galerías](https://woocommerce.com/document/adding-product-images-and-galleries/) | 24-dic-2026 | |
| WC-55 | foto | foto_proporcion | 1:1 | recomendada | todos | todos | Square is best: the same photo works on other platforms | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| WC-56 | foto | foto_max_mb | no_publicado | no_corresponde | todos | todos | There's no fixed number: each store's server sets the cap | no_publicado | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-57 | foto | foto_formatos | no_publicado | no_corresponde | todos | todos | The photo guide doesn't name the formats | no_publicado | confirmada_en_la_fuente | [fotos y galerías](https://woocommerce.com/document/adding-product-images-and-galleries/) | 24-dic-2026 | |
| WC-58 | foto | foto_formatos | `jpg`, `png`, `webp` | recomendada | todos | todos | It's best to use one of these three, which Google accepts too | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| WC-59 | foto | max_cantidad | no_publicado | no_corresponde | todos | todos | We didn't find a cap on photos per product | no_publicado | confirmada_en_la_fuente | [fotos y galerías](https://woocommerce.com/document/adding-product-images-and-galleries/) | 24-dic-2026 | |
| WC-60 | foto | max_cantidad | 11 | recomendada | todos | cuando:va_a_google | The main one and up to 10 more go to Google. The others stay only in your store | oficial | confirmada_en_la_fuente | [productos en Google](https://woocommerce.com/document/google-for-woocommerce/products-on-google/) | 24-dic-2026 | |
| WC-61 | foto_1 | a_mano | no_publicado | no_corresponde | todos | todos | We didn't find a rule on the main photo's background | no_publicado | confirmada_en_la_fuente | [fotos y galerías](https://woocommerce.com/document/adding-product-images-and-galleries/) | 24-dic-2026 | |
| WC-62 | foto | a_mano | no_publicado | no_corresponde | todos | todos | We didn't find a rule on text, logos, or watermarks | no_publicado | confirmada_en_la_fuente | [fotos y galerías](https://woocommerce.com/document/adding-product-images-and-galleries/) | 24-dic-2026 | |
| WC-63 | foto | a_mano | Meet the photo rules in `paginas/google.md` too | recomendada | todos | cuando:va_a_google | The photo in your store is the one that goes to Google, which does set rules | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| WC-64 | foto | aviso_ia | no_publicado | no_corresponde | todos | todos | We didn't find a rule that prohibits photos made with AI in your own store, or one that requires you to disclose them | no_publicado | sin_confirmar | [fotos de producto](https://woocommerce.com/document/adding-product-images-and-galleries/) | 24-dic-2026 | |
| WC-65 | foto | a_mano | Check that the uploaded photo keeps its AI tag | recomendada | todos | cuando:foto_hecha_con_ia + cuando:va_a_google | Google asks for that tag to stay inside the file. WordPress, when it makes the smaller copies, erases it or keeps it depending on how the server is set up: it's in `fotos/pedidos_de_imagen.md`, section 8 | criterio_nuestro | no_corresponde | [contenido con IA, ayuda de Google](https://support.google.com/merchants/answer/14743464?hl=en) | 24-dic-2026 | |
| WC-66 | foto | a_mano | Check that the uploaded photo keeps its AI tag | recomendada | todos | cuando:foto_retocada_con_ia + cuando:va_a_google | Google asks for that tag to stay inside the file. WordPress, when it makes the smaller copies, erases it or keeps it depending on how the server is set up: it's in `fotos/pedidos_de_imagen.md`, section 8 | criterio_nuestro | no_corresponde | [contenido con IA, ayuda de Google](https://support.google.com/merchants/answer/14743464?hl=en) | 24-dic-2026 | |
| WC-67 | texto_alternativo | completar | si | recomendada | todos | todos | It's best to say what can be seen in each photo | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| WC-68 | texto_alternativo | max_caracteres | no_publicado | no_corresponde | todos | todos | We didn't find a maximum length for alt text | no_publicado | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-69 | texto_alternativo | a_mano | Enter it by hand, photo by photo, after importing | recomendada | todos | cuando:se_importa | The spreadsheet can't add or change the alt text | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-70 | video | a_mano | Your own file, preferably MP4. YouTube and Vimeo links don't work | obligatoria | todos | todos | Video in the gallery is an experimental feature and comes turned off | oficial | confirmada_en_la_fuente | [fotos y galerías](https://woocommerce.com/document/adding-product-images-and-galleries/) | 24-dic-2026 | |
| WC-71 | video | a_mano | Upload it by hand | recomendada | todos | cuando:se_importa | Video doesn't go in by spreadsheet | oficial | confirmada_en_la_fuente | [fotos y galerías](https://woocommerce.com/document/adding-product-images-and-galleries/) | 24-dic-2026 | |
| WC-72 | planilla | a_mano | CSV file in UTF-8, separated by commas | obligatoria | todos | cuando:se_importa | It's the format the importer reads | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-73 | planilla | a_mano | Start from the spreadsheet you exported from your store | recomendada | todos | cuando:se_importa | The guide recommends starting with that file | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-74 | planilla | a_mano | Make a backup and test with a small file first | recomendada | todos | cuando:se_importa | The guide recommends it before importing everything | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-75 | planilla | a_mano | The maximum size is the one your upload screen shows | recomendada | todos | cuando:se_importa | There's no fixed number: the server sets it. If it doesn't fit, split it into batches | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-76 | planilla | a_mano | To change products that already exist, mark Update existing products | recomendada | todos | cuando:se_importa | It looks them up by ID or by your own code. Since version 11.2, if both are missing, by barcode too | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-77 | planilla | a_mano | New products and updates, in two files | recomendada | todos | cuando:se_importa | When updating, rows that don't match a product are skipped: the new ones wouldn't go in | criterio_nuestro | no_corresponde | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-78 | planilla | a_mano | Don't add made-up columns | recomendada | todos | cuando:se_importa | The importer ignores columns it doesn't know, unless they're matched by hand | oficial | confirmada_en_la_fuente | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/) | 24-dic-2026 | |
| WC-79 | cuenta | a_mano | A site with https, a payment method, a return policy that's easy to find, and contact details | obligatoria | todos | cuando:va_a_google | The Google for WooCommerce extension asks for it | oficial | confirmada_en_la_fuente | [requisitos para Google](https://woocommerce.com/document/google-for-woocommerce/get-started/) | 24-dic-2026 | |
| WC-80 | cuenta | a_mano | Only one plugin that sends products to Google | obligatoria | todos | cuando:va_a_google | If there's already another one, turn it off: the products get duplicated | oficial | confirmada_en_la_fuente | [requisitos para Google](https://woocommerce.com/document/google-for-woocommerce/get-started/) | 24-dic-2026 | |
| WC-81 | cuenta | a_mano | no_publicado | no_corresponde | todos | todos | We didn't find a list of prohibited products for the program installed on your own site | no_publicado | sin_confirmar | no_hay | 24-dic-2026 | |

## 3. How it ranks results

**What the page says**

- **Inside your store, you set the order** with the `Position` column, or the buyer does when choosing how to sort ([spreadsheet schema](https://github.com/woocommerce/woocommerce/wiki/Product-CSV-Import-Schema)).
- **More detail helps.** WooCommerce says that entering more information about the product helps in search engines ([managing products](https://woocommerce.com/document/managing-products/)).
- **It builds a summary for search engines on its own.** It carries name, description, photo, your own code, barcode, manufacturer's code, brand, price, sale, and stock. If there's a short description, it uses that one and not the long one. If the barcode is malformed, it doesn't include it ([code for search engine data](https://github.com/woocommerce/woocommerce/blob/11.4.1/plugins/woocommerce/includes/class-wc-structured-data.php)).

**Outside your store**

- **Google:** how it ranks is in `paginas/google.md`. Brand, color, size, and material don't pass on their own from the attributes ([products on Google](https://woocommerce.com/document/google-for-woocommerce/products-on-google/)).
- **ChatGPT:** it reaches your store by crawling the web, if your site doesn't block its crawler, `OAI-SearchBot` ([OpenAI's crawlers](https://developers.openai.com/api/docs/bots)). Sending products directly to OpenAI is aimed at the United States today ([sending products](https://developers.openai.com/commerce/specs/file-upload/products)).

**What isn't known.** What place your product will have in a search engine or in an AI's answer. Nobody can promise you a position.

| Text and photos improve it | Text and photos don't improve it |
|---|---|
| Name, short description, and long description | Price and shipping |
| Brand and attributes | Reviews |
| Photos and alt texts | Speed and security of the site |

## 4. How to export and upload products

The menus are in English, as in the [import guide](https://woocommerce.com/document/product-csv-importer-exporter/). If your WordPress is in Spanish, they may have another name.

**Getting your products out**

1. Go into your WordPress.
2. Go to `Products > All Products`.
3. Tap `Export`. It downloads a CSV spreadsheet with your products and the links to your photos.
4. Save an untouched copy.
5. Give the other one to your AI. Don't give it spreadsheets of orders or customers, or passwords.

**Uploading one by one, pasting**

1. Go to `Products > All Products` and open the product. For a new one, use the add button on that screen (we couldn't see its exact name).
2. Paste each field in its place. Go by the name: the order on your screen may be different.
3. Upload the photos, with the main one first, and enter the alt text for each one.
4. If it's new, save it as a draft, review it, and only then publish it. If it was already published, save the changes without moving it to draft.

**Uploading many together, with the spreadsheet**

1. Make a backup of your store.
2. The AI fills in the spreadsheet you exported. It doesn't change the headers or add columns.
3. Split it into two files: one with the new products and another with the ones that already exist.
4. Go to `Products > All Products > Import` and choose a small file, with two or three products, to test.
5. If the file is for products that already exist, mark `Update existing products`.
6. On the screen that matches columns, check that each one goes with its field.
7. Check how those products turned out. If they're right, import the rest.
8. Enter the alt texts and the video by hand: they don't go in by spreadsheet.
9. Publish the ones you left as drafts.

**Watch out for this**

- **The headers.** A store in Spanish downloads the spreadsheet with translated headers ([exporter code](https://github.com/woocommerce/woocommerce/blob/11.4.1/plugins/woocommerce/includes/export/class-wc-product-csv-exporter.php)). They stay as they came. The importer also recognizes the names in English ([importer code](https://github.com/woocommerce/woocommerce/blob/11.4.1/plugins/woocommerce/includes/admin/importers/class-wc-product-csv-importer-controller.php)).
- **The weight and the measurements.** They're used to calculate shipping, so we ask for the closed package's. If your spreadsheet already has numbers there, the AI asks you whether they're the product's or the package's before changing them. The length (`Length`) carries the sheet's depth: that's our own advice.
- **An already published product.** The value it has in `Published` stays. If it's changed to draft, it stops being published.
- **A digital file,** like a model to print, has `virtual, downloadable` in the `Type` column ([spreadsheet schema](https://github.com/woocommerce/woocommerce/wiki/Product-CSV-Import-Schema)).

**Connecting an AI to the store.** WooCommerce allows it, but it's in testing and can change ([connection with AI](https://developer.woocommerce.com/docs/features/mcp/)). That connection can also delete permanently and refund money from orders ([list of actions](https://github.com/woocommerce/woocommerce/blob/trunk/docs/features/mcp/abilities.md)). We don't use it here: you do the uploading. Never paste a key into the chat.

**If you also sell on Google.** The Google for WooCommerce extension sends the products from your store. Each product has its own tab for it, where the brand, manufacturer's code, color, size, and material go. They can also be entered for all of them together, with a rule ([products on Google](https://woocommerce.com/document/google-for-woocommerce/products-on-google/)).

## 5. Order of the fields on the screen

We couldn't see the screen. The order is that of the spreadsheet columns ([exporter code](https://github.com/woocommerce/woocommerce/blob/11.4.1/plugins/woocommerce/includes/export/class-wc-product-csv-exporter.php)); the ones each store adds and whatever has no column go at the end. That's why `en_la_pantalla` says `sin_confirmar`. The headers are in English: if the ones in your spreadsheet are different, yours count.

| orden | campo | en_la_pantalla | en_la_planilla | accion | sale_de |
|---|---|---|---|---|---|
| 1 | tipo_de_producto | sin_confirmar | Type | elegir | `tiene_variantes` |
| 2 | codigo_propio | sin_confirmar | SKU | pegar | lista |
| 3 | codigo_de_barras | sin_confirmar | `GTIN, UPC, EAN, or ISBN` | pegar | lista |
| 4 | codigo_fabricante | sin_confirmar | MPN | pegar | lista |
| 5 | titulo | sin_confirmar | Name | pegar | lista |
| 6 | visibilidad | sin_confirmar | Published | elegir | lista |
| 7 | descripcion_corta | sin_confirmar | Short description | pegar | lista |
| 8 | descripcion | sin_confirmar | Description | pegar | lista |
| 9 | disponibilidad | sin_confirmar | In stock? | elegir | lista |
| 10 | stock | sin_confirmar | Stock | pegar | lista |
| 11 | paquete_peso | sin_confirmar | Weight (kg) | pegar | lista |
| 12 | paquete_medidas | sin_confirmar | `Length (cm)`, `Width (cm)`, `Height (cm)` | pegar | lista |
| 13 | precio_oferta | sin_confirmar | Sale price | pegar | lista |
| 14 | precio | sin_confirmar | Regular price | pegar | lista |
| 15 | categoria | sin_confirmar | Categories | elegir | lista |
| 16 | etiquetas | sin_confirmar | Tags | pegar | lista |
| 17 | foto_1 | sin_confirmar | Images | subir | lista |
| 18 | foto_2 | sin_confirmar | Images | subir | lista |
| 19 | pais_de_origen | sin_confirmar | Country of origin | elegir | lista |
| 20 | descripcion_aduana | sin_confirmar | Customs description | pegar | `nombre`, `material` |
| 21 | marca | sin_confirmar | Brands | pegar | lista |
| 22 | caracteristicas | sin_confirmar | `Attribute 1 name`, `Attribute 1 value(s)` | elegir | lista |
| 23 | variantes | sin_confirmar | `Parent`, `Attribute 1 name`, `Attribute 1 value(s)` | elegir | lista |
| 24 | texto_alternativo_1 | sin_confirmar | no_tiene | pegar | lista |
| 25 | video | sin_confirmar | no_tiene | subir | lista |
| 26 | color | sin_confirmar | no_tiene | pegar | lista |
| 27 | material | sin_confirmar | no_tiene | pegar | lista |

- **New keys on this platform:** `tipo_de_producto` says whether the product has variants. `descripcion_aduana` is a very short description for customs.
- **Row 18:** it also covers `foto_3` and the ones that follow. In the spreadsheet they all go in the same column, separated by commas.
- **Rows 19 and 20:** only if you sell to another country. The spreadsheet also has `Commodity code (HS code)`, the customs code: the AI doesn't make it up.
- **Row 22:** the second attribute uses `Attribute 2 name` and `Attribute 2 value(s)`, and so on with the rest. The values are separated by commas.
- **Rows 26 and 27:** only if you also sell on Google. They go in the Google for WooCommerce tab. In your store, color and material are entered as attributes.
- **Title and description for search engines:** they appear only if your store has an SEO plugin. If your screen shows them, ask your AI for them and tell it what limit you see.
- **Days to ship and warranty:** we didn't see a column for that. They go in the description.

## 6. What we couldn't verify

| What | What we do in the meantime |
|---|---|
| The maximum length of the name, the descriptions, your own code, the categories, the tags, the brand, the attributes, and the alt text | Short texts, and if your screen shows a limit, that one counts |
| What the fields are called on the screen and what order they're in | We follow the order of the spreadsheet |
| What the headers look like in Spanish. It takes a spreadsheet exported from a store in that language | Use the ones in your spreadsheet, just as they came |
| What value `Type` has for a product without variants | Copy the one from a similar product in your spreadsheet |
| How best to enter the stock of a product that's made to order | We ask you, and the days to ship go in the description |
| How the country is written in `Country of origin` | Copy the form your spreadsheet already uses |
| Whether the manufacturer's code that goes in by spreadsheet reaches Google on its own | Enter it in the Google for WooCommerce tab too |
| Whether the Google extension can report that a product has no barcode, or that an AI wrote a text. It isn't in its list of fields | Without a barcode, the brand and the manufacturer's code go in. For the text, follow `paginas/google.md` |
| Whether your server, or a plugin that shrinks photos, erases the AI tag | Test with one photo before uploading them all |
| What each SEO plugin's columns are called | Paste it by hand |
| Whether it has its own rules on prohibited products or on content made with AI | We didn't find any. Google's apply if you sell there, and your country's laws |
| Each country's payment and shipping plugins | We didn't review them |
