# Google (free listings)

These are the product listings Google shows at no charge. They're managed from a Google Merchant Center account, and each one takes the buyer to the product's page in your store.

## 1. Countries and who it suits
- prefijo: GG
- paises: argentina, mexico, chile, colombia, peru, uruguay
- canales: no_tiene

| Country | Currency | Shopping tab |
|---|---|---|
| `argentina` | ARS | yes |
| `mexico` | MXN | yes |
| `chile` | CLP | yes |
| `colombia` | COP | yes |
| `peru` | PEN | not shown |
| `uruguay` | UYU | not shown |

- In Peru and Uruguay there are free listings, but Google's list doesn't mark the Shopping tab ([countries and currencies](https://support.google.com/merchants/answer/160637?hl=en), read on 24-dic-2026).
- In Argentina, Mexico, Chile, and Colombia they can also appear in the product panel ([free listings](https://support.google.com/merchants/answer/13889434?hl=en)).
- **It suits you** if you already have your own store (Tiendanube, Shopify, WooCommerce, or another): the listing costs nothing and uses what you already entered there.
- **If you don't have a page of your own for each product, skip it.** Google asks for that link (`GG-22`).
- You can show a product in another country on the list if you set up shipping there. The texts can be in Spanish ([countries and currencies](https://support.google.com/merchants/answer/160637?hl=en)).

## 2. Rule table

| id | campo | tipo | valor | exigencia | pais | alcance | regla | nivel | rotulo | fuente | leido | rige_desde |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GG-01 | foto | foto_min_px | 500x500 | obligatoria | todos | todos | Every photo is at least 500 by 500. The guide for local products still says 100, and 250 for clothing: the stricter one goes here | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | 31-ene-2027 |
| GG-02 | titulo | aviso_ia | campo:structured_title=trained_algorithmic_media | obligatoria | todos | cuando:texto_hecho_con_ia | A title made with AI is sent in another field, which says so | oficial | confirmada_en_la_fuente | [contenido con IA](https://support.google.com/merchants/answer/14743464?hl=en) | 24-dic-2026 | |
| GG-03 | titulo | completar | si | obligatoria | todos | todos | Every product has a title: in `title` or, if an AI wrote it, in `structured_title` | oficial | confirmada_en_la_fuente | [título](https://support.google.com/merchants/answer/6324415?hl=en) | 24-dic-2026 | |
| GG-04 | titulo | max_caracteres | 150 | obligatoria | todos | todos | The title accepts up to 150 characters. If it goes over, Google cuts it and says so | oficial | confirmada_en_la_fuente | [título](https://support.google.com/merchants/answer/6324415?hl=en) | 24-dic-2026 | |
| GG-05 | titulo | a_mano | What sets the product apart goes at the beginning | recomendada | todos | todos | It's best to say what it is, the material, the size, and the color, with the important part first | oficial | confirmada_en_la_fuente | [título](https://support.google.com/merchants/answer/6324415?hl=en) | 24-dic-2026 | |
| GG-06 | titulo | texto_prohibido | `clase:mayusculas` | obligatoria | todos | todos | The title isn't all in capital letters | oficial | confirmada_en_la_fuente | [título](https://support.google.com/merchants/answer/6324415?hl=en) | 24-dic-2026 | |
| GG-07 | titulo | a_mano | No promotion, price, shipping, business name, or odd symbols | obligatoria | todos | todos | None of that goes in the title. The sale has its own field, `precio_oferta` | oficial | confirmada_en_la_fuente | [título](https://support.google.com/merchants/answer/6324415?hl=en) | 24-dic-2026 | |
| GG-08 | titulo | a_mano | The detail that changes, in the title too | obligatoria | todos | cuando:tiene_variantes | Each variant names in its title the color or size that sets it apart | oficial | confirmada_en_la_fuente | [título](https://support.google.com/merchants/answer/6324415?hl=en) | 24-dic-2026 | |
| GG-09 | titulo | a_mano | With `structured_title`, the `title` column doesn't go in | obligatoria | todos | cuando:texto_hecho_con_ia + cuando:se_importa | If both titles arrive, Google uses `title`, which doesn't say that an AI wrote it | oficial | confirmada_en_la_fuente | [título](https://support.google.com/merchants/answer/6324415?hl=en) | 24-dic-2026 | |
| GG-10 | descripcion | completar | si | obligatoria | todos | todos | Every product has a description: in `description` or, if an AI wrote it, in `structured_description` | oficial | confirmada_en_la_fuente | [descripción](https://support.google.com/merchants/answer/6324468?hl=en) | 24-dic-2026 | |
| GG-11 | descripcion | max_caracteres | 5000 | obligatoria | todos | todos | The description accepts up to 5000 characters | oficial | confirmada_en_la_fuente | [descripción](https://support.google.com/merchants/answer/6324468?hl=en) | 24-dic-2026 | |
| GG-12 | descripcion | a_mano | The key part in the first 160 to 500 characters | recomendada | todos | todos | The most important part goes at the start | oficial | confirmada_en_la_fuente | [descripción](https://support.google.com/merchants/answer/6324468?hl=en) | 24-dic-2026 | |
| GG-13 | descripcion | a_mano | Size, material, age, and shape | recomendada | todos | todos | These are the facts worth telling, as long as they're in the sheet. Adding the use and the finish is our own advice | oficial | confirmada_en_la_fuente | [descripción](https://support.google.com/merchants/answer/6324468?hl=en) | 24-dic-2026 | |
| GG-14 | descripcion | texto_prohibido | `clase:link`, `clase:mayusculas` | obligatoria | todos | todos | The description has no links and isn't in capital letters | oficial | confirmada_en_la_fuente | [descripción](https://support.google.com/merchants/answer/6324468?hl=en) | 24-dic-2026 | |
| GG-15 | descripcion | a_mano | No promotions or comparisons with other products | obligatoria | todos | todos | The description talks only about this product | oficial | confirmada_en_la_fuente | [descripción](https://support.google.com/merchants/answer/6324468?hl=en) | 24-dic-2026 | |
| GG-16 | descripcion | aviso_ia | campo:structured_description=trained_algorithmic_media | obligatoria | todos | cuando:texto_hecho_con_ia | A description made with AI is sent in another field, which says so | oficial | confirmada_en_la_fuente | [contenido con IA](https://support.google.com/merchants/answer/14743464?hl=en) | 24-dic-2026 | |
| GG-17 | descripcion | a_mano | With `structured_description`, the `description` column doesn't go in | recomendada | todos | cuando:texto_hecho_con_ia + cuando:se_importa | We do the same as with the title, so the AI tag isn't lost | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| GG-18 | todos_los_textos | a_mano | The person reads and corrects each text before publishing it | recomendada | todos | cuando:texto_hecho_con_ia | Google Search asks you to review by hand what an AI writes. Many pages without value of their own can count as spam | oficial | confirmada_en_la_fuente | [uso de contenido con IA](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content) | 24-dic-2026 | |
| GG-19 | codigo_propio | completar | si | obligatoria | todos | todos | Each product has a code of yours, in the `id` column | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-20 | codigo_propio | max_caracteres | 50 | obligatoria | todos | todos | The code accepts up to 50 characters | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-21 | codigo_propio | a_mano | One per variant, and always the same one | obligatoria | todos | todos | The code isn't changed when the listing is corrected | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-22 | link_producto | completar | si | obligatoria | todos | todos | The listing leads to the product's page in your store | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-23 | link_producto | max_caracteres | 2000 | obligatoria | todos | todos | The link accepts up to 2000 characters | oficial | confirmada_en_la_fuente | [link](https://support.google.com/merchants/answer/6324416?hl=en) | 24-dic-2026 | |
| GG-24 | link_producto | a_mano | The page shows the same as the listing | obligatoria | todos | todos | Product, price, and availability match on both sides | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-25 | link_producto | a_mano | One page per product, not one for each way of searching for it | recomendada | todos | todos | Google recommends writing for people and not repeating pages for each search | oficial | confirmada_en_la_fuente | [guía de IA de Google Search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) | 24-dic-2026 | |
| GG-26 | foto_1 | completar | si | obligatoria | todos | todos | Every product has a main photo | oficial | confirmada_en_la_fuente | [imagen](https://support.google.com/merchants/answer/6324350?hl=en) | 24-dic-2026 | |
| GG-27 | foto | a_mano | The link to the photo, up to 2000 characters | obligatoria | todos | cuando:se_importa | The spreadsheet takes each photo's address, not the file | oficial | confirmada_en_la_fuente | [imagen](https://support.google.com/merchants/answer/6324350?hl=en) | 24-dic-2026 | |
| GG-28 | foto | foto_min_px | 1500x1500 | recomendada | todos | todos | Google recommends 1500 by 1500 or more | oficial | confirmada_en_la_fuente | [imagen](https://support.google.com/merchants/answer/6324350?hl=en) | 24-dic-2026 | |
| GG-29 | foto | foto_max_megapixeles | 64 | obligatoria | todos | todos | No photo goes over 64 megapixels | oficial | confirmada_en_la_fuente | [imagen](https://support.google.com/merchants/answer/6324350?hl=en) | 24-dic-2026 | |
| GG-30 | foto | foto_max_mb | 16 | obligatoria | todos | todos | Each photo can be up to 16 MB | oficial | confirmada_en_la_fuente | [imagen](https://support.google.com/merchants/answer/6324350?hl=en) | 24-dic-2026 | |
| GG-31 | foto | foto_formatos | `jpg`, `png`, `webp`, `gif`, `bmp`, `tiff` | obligatoria | todos | todos | The GIF isn't animated, and the file's extension is the real one | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-32 | foto | max_cantidad | 11 | obligatoria | todos | todos | One main one and up to 10 more. The ones in a setting are counted separately | oficial | confirmada_en_la_fuente | [fotos adicionales](https://support.google.com/merchants/answer/6324370?hl=en) | 24-dic-2026 | |
| GG-33 | foto | a_mano | The product fills 75% to 90% of the photo | recomendada | todos | todos | It should look large, without filling the whole photo | oficial | confirmada_en_la_fuente | [imagen](https://support.google.com/merchants/answer/6324350?hl=en) | 24-dic-2026 | |
| GG-34 | foto | a_mano | No promotional text, price, QR code, borders, watermarks, or added logos | obligatoria | todos | todos | The photo is clean: nothing written or stuck on top | oficial | confirmada_en_la_fuente | [imagen](https://support.google.com/merchants/answer/6324350?hl=en) | 24-dic-2026 | |
| GG-35 | foto | a_mano | No logo in place of the photo, no coming-soon sign, and no drawing or mockup that doesn't show the real object | obligatoria | todos | todos | The actual product has to be visible | oficial | confirmada_en_la_fuente | [imagen](https://support.google.com/merchants/answer/6324350?hl=en) | 24-dic-2026 | |
| GG-36 | foto | a_mano | Only products that are sold together | obligatoria | todos | todos | Products that don't come in the same purchase aren't mixed in the photo | oficial | confirmada_en_la_fuente | [imagen](https://support.google.com/merchants/answer/6324350?hl=en) | 24-dic-2026 | |
| GG-37 | foto_1 | a_mano | The personalization is visible | obligatoria | todos | todos | It applies only to personalized products: the photo shows how it turns out | oficial | confirmada_en_la_fuente | [imagen](https://support.google.com/merchants/answer/6324350?hl=en) | 24-dic-2026 | |
| GG-38 | foto_1 | a_mano | A photo of its own per variant | obligatoria | todos | cuando:tiene_variantes | Each color or size has its photo | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-39 | foto_1 | a_mano | A photo of the printed piece, not the rendering | recomendada | todos | cuando:lo_fabrico | In 3D printing, we treat the design program's rendering as a drawing: it doesn't replace the photo | criterio_nuestro | no_corresponde | [imagen](https://support.google.com/merchants/answer/6324350?hl=en) | 24-dic-2026 | |
| GG-40 | foto | foto_proporcion | no_publicado | no_corresponde | todos | todos | The page doesn't set a shape for the regular photo | no_publicado | confirmada_en_la_fuente | [imagen](https://support.google.com/merchants/answer/6324350?hl=en) | 24-dic-2026 | |
| GG-41 | foto | a_mano | no_publicado | no_corresponde | todos | todos | The page doesn't mention the background color | no_publicado | confirmada_en_la_fuente | [imagen](https://support.google.com/merchants/answer/6324350?hl=en) | 24-dic-2026 | |
| GG-42 | foto_de_ambiente | max_cantidad | 5 | obligatoria | todos | todos | Up to 5 photos of the product in use or in a setting, separate from the regular ones | oficial | confirmada_en_la_fuente | [foto de ambiente](https://support.google.com/merchants/answer/9103186?hl=en) | 24-dic-2026 | |
| GG-43 | foto_de_ambiente | a_mano | Shape between 2:1 and 2:3 | obligatoria | todos | todos | The photo in a setting can be horizontal or vertical, within that range | oficial | confirmada_en_la_fuente | [foto de ambiente](https://support.google.com/merchants/answer/9103186?hl=en) | 24-dic-2026 | |
| GG-44 | foto | aviso_ia | archivo:DigitalSourceType=TrainedAlgorithmicMedia | obligatoria | todos | cuando:foto_hecha_con_ia | An image made with AI has that tag inside the file. If it came from a formula, without a trained AI, the value is `AlgorithmicMedia` | oficial | confirmada_en_la_fuente | [contenido con IA](https://support.google.com/merchants/answer/14743464?hl=en) | 24-dic-2026 | |
| GG-45 | foto | aviso_ia | archivo:DigitalSourceType=CompositeSynthetic | recomendada | todos | cuando:foto_retocada_con_ia | If the retouched photo already has this tag, it isn't deleted. Google doesn't ask you to add it | oficial | confirmada_en_la_fuente | [contenido con IA](https://support.google.com/merchants/answer/14743464?hl=en) | 24-dic-2026 | |
| GG-46 | foto | a_mano | Don't delete the AI tag or the origin data (C2PA) | obligatoria | todos | todos | If the file has them, they stay | oficial | confirmada_en_la_fuente | [imagen](https://support.google.com/merchants/answer/6324350?hl=en) | 24-dic-2026 | |
| GG-47 | foto | a_mano | Check that the tag is still there after resizing or exporting | recomendada | todos | todos | It applies to images made with AI. Many programs erase it when saving (we didn't measure it). If it can't be verified, use a real photo | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| GG-48 | foto | a_mano | Without location or camera data | recomendada | todos | todos | The buyer may be able to download the photo with its hidden data. Take those out and leave the AI tag | oficial | confirmada_en_la_fuente | [imagen](https://support.google.com/merchants/answer/6324350?hl=en) | 24-dic-2026 | |
| GG-49 | foto | aviso_ia | no_publicado | no_corresponde | todos | todos | We didn't find that free listings ask for a disclosure the buyer can see. Its list of laws that require disclosure in ads doesn't name any Latin American countries | no_publicado | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-50 | texto_alternativo | a_mano | Say what can be seen in the photo, on the store's page | recomendada | todos | todos | For Google Search it's the most important thing you can tell it about an image. The file name helps little. It's entered in the store, not on this platform | oficial | confirmada_en_la_fuente | [imágenes en Google Search](https://developers.google.com/search/docs/appearance/google-images) | 24-dic-2026 | |
| GG-51 | video | a_mano | From 6 to 240 seconds, up to 500 MB, 720p or more, shape 9:16, 16:9, or 1:1 | obligatoria | todos | todos | The video is optional; if there is one, it meets those limits | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-52 | video | a_mano | A YouTube link or a direct one to the file, up to 2000 characters | obligatoria | todos | todos | A page with another player doesn't work. It accepts MP4, MOV, AVI, and others | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-53 | disponibilidad | completar | si | obligatoria | todos | todos | Every product says whether it's available, the same as in the store | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-54 | disponibilidad | lista_de_valores | `in_stock`, `out_of_stock`, `preorder`, `backorder` | obligatoria | todos | todos | One of these values goes in, in English | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-55 | precio | completar | si | obligatoria | todos | todos | Every product has a price | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-56 | precio | formato_de_dato | numero_y_moneda | obligatoria | todos | todos | A number with a point for the cents and the currency in three letters: 15000.00 ARS | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-57 | precio | a_mano | The same as on the page and in the cart | obligatoria | todos | todos | The price can't be different in the store | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-58 | precio_oferta | formato_de_dato | numero_y_moneda | obligatoria | todos | todos | The discounted price goes in its column, written the same way as the price | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-59 | cuotas | a_mano | Months, colon, and amount, without a down payment | obligatoria | todos | todos | Installments are optional. In Latin America they apply to all categories, but a down payment can't be entered | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-60 | condicion | a_mano | It always goes in if it's used or refurbished | obligatoria | todos | todos | Google requires you to say so in those two cases | oficial | confirmada_en_la_fuente | [fichas gratis](https://support.google.com/merchants/answer/13889434?hl=en) | 24-dic-2026 | |
| GG-61 | condicion | completar | si | obligatoria | todos | todos | We always ask for it: without asking, you can't know whether the product falls under the case above | criterio_nuestro | no_corresponde | [fichas gratis](https://support.google.com/merchants/answer/13889434?hl=en) | 24-dic-2026 | |
| GG-62 | condicion | lista_de_valores | `new`, `refurbished`, `used` | obligatoria | todos | todos | New, refurbished, or used, in English | oficial | confirmada_en_la_fuente | [fichas gratis](https://support.google.com/merchants/answer/13889434?hl=en) | 24-dic-2026 | |
| GG-63 | marca | a_mano | It always goes in if the product is new and has a brand | obligatoria | todos | todos | If there's no brand, the field stays empty and isn't filled with anything. Google makes an exception for books, movies, and music | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-64 | marca | max_caracteres | 70 | obligatoria | todos | todos | The brand accepts up to 70 characters | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-65 | marca | texto_prohibido | `genérico`, `sin marca`, `N/A`, `Generic`, `No brand`, `Does not exist` | obligatoria | todos | todos | None of those words counts as a brand | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-66 | marca | a_mano | Your business name | recomendada | todos | cuando:lo_fabrico | It's the route Google prefers if you make it and only you sell it | oficial | confirmada_en_la_fuente | [marca](https://support.google.com/merchants/answer/6324351?hl=en) | 24-dic-2026 | |
| GG-67 | codigo_de_barras | completar | si | obligatoria | todos | cuando:con_codigo_de_barras | If the product has a barcode, it's entered. The specification only recommends it; this page counts, being the stricter one | oficial | confirmada_en_la_fuente | [datos obligatorios](https://support.google.com/merchants/answer/13889434?hl=en) | 24-dic-2026 | |
| GG-68 | codigo_de_barras | max_caracteres | 14 | obligatoria | todos | todos | The code has up to 14 digits | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-69 | codigo_de_barras | a_mano | It doesn't start with 2, 02, or 04 | obligatoria | todos | todos | Google doesn't accept those beginnings | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-70 | codigo_de_barras | a_mano | Never made up: if it doesn't exist, empty | obligatoria | todos | todos | If you resell, the product's real code and brand go in | oficial | confirmada_en_la_fuente | [identificadores](https://support.google.com/merchants/answer/160161?hl=en) | 24-dic-2026 | |
| GG-71 | codigo_fabricante | completar | si | obligatoria | todos | cuando:sin_codigo_de_barras | Without a barcode, Google asks for the manufacturer's. Custom-made items are the exception: there the sheet says `no_tiene` | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-72 | codigo_fabricante | max_caracteres | 70 | obligatoria | todos | todos | The manufacturer's code accepts up to 70 characters | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-73 | codigo_fabricante | a_mano | A code of yours, different for each variant | recomendada | todos | cuando:lo_fabrico + cuando:sin_codigo_de_barras | If you make it, you're the manufacturer: your own code works | oficial | confirmada_en_la_fuente | [identificadores](https://support.google.com/merchants/answer/160161?hl=en) | 24-dic-2026 | |
| GG-74 | codigo_fabricante | a_mano | It isn't guessed | obligatoria | todos | todos | With a guessed code, Google rejects the product | oficial | confirmada_en_la_fuente | [MPN](https://support.google.com/merchants/answer/6324482?hl=en) | 24-dic-2026 | |
| GG-75 | codigo_fabricante | a_mano | For a compatible replacement part or accessory, the brand and code of whoever made it | obligatoria | todos | todos | The original product's brand and code don't go in | oficial | confirmada_en_la_fuente | [MPN](https://support.google.com/merchants/answer/6324482?hl=en) | 24-dic-2026 | |
| GG-76 | motivo_sin_codigo | lista_de_valores | `yes`, `no`, `true`, `false` | obligatoria | todos | todos | It's the `identifier_exists` column. One of these values goes in, in English | oficial | confirmada_en_la_fuente | [identifier_exists](https://support.google.com/merchants/answer/6324478?hl=en) | 24-dic-2026 | |
| GG-77 | motivo_sin_codigo | a_mano | `no` only if all three are missing: brand, barcode, and manufacturer's code | obligatoria | todos | cuando:sin_codigo_de_barras | Google gives handmade or custom-made items as an example. If any of them exists, don't put `no` | oficial | confirmada_en_la_fuente | [identifier_exists](https://support.google.com/merchants/answer/6324478?hl=en) | 24-dic-2026 | |
| GG-78 | categoria | a_mano | Only one: the number or the path from Google's list, not both | obligatoria | todos | todos | The category is optional; if there is one, the number is best | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-79 | categoria_propia | max_caracteres | 750 | obligatoria | todos | todos | It's optional: your store's category, in full, like Hogar > Cocina > Organizadores | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-80 | grupo_de_variantes | completar | si | obligatoria | todos | cuando:tiene_variantes | One same code joins all of a product's variants | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-81 | grupo_de_variantes | max_caracteres | 50 | obligatoria | todos | cuando:tiene_variantes | That code accepts up to 50 characters | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-82 | planilla | a_mano | One row per variant | obligatoria | todos | cuando:tiene_variantes | Each color or size goes in its row, with its code and its photo | oficial | confirmada_en_la_fuente | [grupo de variantes](https://support.google.com/merchants/answer/6324507?hl=en) | 24-dic-2026 | |
| GG-83 | color | completar | si | obligatoria | todos | categoria: Apparel & Accessories | Clothing and accessories have a color. Google includes jewelry there: printed earrings and necklaces too | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-84 | color | a_mano | Each variant carries its own | obligatoria | todos | cuando:tiene_variantes | It applies to any product sold in several colors | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-85 | color | max_caracteres | 100 | obligatoria | todos | todos | The field accepts up to 100 characters, and up to 40 per color | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-86 | color | texto_prohibido | `#` | obligatoria | todos | todos | The name of the color goes in, not a code like `#fff000` | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-87 | talle | completar | si | obligatoria | todos | categoria: Ropa; Calzado | Clothing and footwear have a size | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-88 | talle | a_mano | Each variant carries its own | obligatoria | todos | cuando:tiene_variantes | It applies to any product sold in several sizes | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-89 | talle | max_caracteres | 100 | obligatoria | todos | todos | The size accepts up to 100 characters | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-90 | material | a_mano | Each variant has its own, if it changes | obligatoria | todos | cuando:tiene_variantes | It's needed when the material sets one variant apart from another | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-91 | material | max_caracteres | 200 | obligatoria | todos | todos | The material accepts up to 200 characters. If there are two, they go with a slash: PETG/madera | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-92 | estampado | a_mano | Each variant has its own, if it changes | obligatoria | todos | cuando:tiene_variantes | It's needed when the pattern sets one variant apart from another | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-93 | estampado | max_caracteres | 100 | obligatoria | todos | todos | The pattern accepts up to 100 characters | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-94 | genero | completar | si | obligatoria | todos | categoria: Apparel & Accessories | Clothing and accessories say who they're for, printed jewelry too | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-95 | genero | lista_de_valores | `female`, `male`, `unisex` | obligatoria | todos | todos | One of these values goes in, in English | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-96 | edad | completar | si | obligatoria | todos | categoria: Apparel & Accessories | Clothing and accessories say what age they're for, printed jewelry too | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-97 | edad | a_mano | A value from Google's list, like `adult` or `kids` | obligatoria | todos | todos | We didn't note the full list: it's chosen on the screen or on the source page | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-98 | es_conjunto | lista_de_valores | `yes`, `no` | obligatoria | todos | todos | It's `yes` if you put together a set with one main product | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-99 | peso | a_mano | From 0 to 2000, with the unit written: g or kg | obligatoria | todos | todos | The product's weight is optional | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-100 | medidas | a_mano | Number and unit: cm | obligatoria | todos | todos | The product's measurements are optional | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-101 | vineta | max_caracteres | 150 | obligatoria | todos | todos | Each highlight accepts up to 150 characters | oficial | confirmada_en_la_fuente | [puntos destacados](https://support.google.com/merchants/answer/9216100?hl=en) | 24-dic-2026 | |
| GG-102 | vineta | min_cantidad | 2 | obligatoria | todos | todos | Highlights are optional; if there are any, there are at least 2 | oficial | confirmada_en_la_fuente | [puntos destacados](https://support.google.com/merchants/answer/9216100?hl=en) | 24-dic-2026 | |
| GG-103 | vineta | max_cantidad | 100 | obligatoria | todos | todos | Up to 100 highlights are accepted | oficial | confirmada_en_la_fuente | [puntos destacados](https://support.google.com/merchants/answer/9216100?hl=en) | 24-dic-2026 | |
| GG-104 | vineta | min_cantidad | 4 | recomendada | todos | todos | Google recommends 4 to 6: this is the minimum | oficial | confirmada_en_la_fuente | [puntos destacados](https://support.google.com/merchants/answer/9216100?hl=en) | 24-dic-2026 | |
| GG-105 | vineta | max_cantidad | 6 | recomendada | todos | todos | Google recommends 4 to 6: this is the maximum | oficial | confirmada_en_la_fuente | [puntos destacados](https://support.google.com/merchants/answer/9216100?hl=en) | 24-dic-2026 | |
| GG-106 | vineta | a_mano | No keyword lists, promotions, or sentences repeated from the description | obligatoria | todos | todos | Each highlight tells a new fact about the product | oficial | confirmada_en_la_fuente | [puntos destacados](https://support.google.com/merchants/answer/9216100?hl=en) | 24-dic-2026 | |
| GG-107 | caracteristicas | a_mano | Section up to 140 characters, name up to 140, and value up to 1000 | obligatoria | todos | todos | The technical details are optional and each fact has those three parts | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-108 | caracteristicas | a_mano | Without repeating what already goes in another field | obligatoria | todos | todos | This is for what has no field of its own | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-109 | preguntas_y_respuestas | max_cantidad | 30 | obligatoria | todos | todos | Up to 30 question-and-answer pairs are accepted | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-110 | preguntas_y_respuestas | a_mano | Up to 1000 characters for the question and up to 1000 for the answer | obligatoria | todos | todos | The limit is for each one | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-111 | preguntas_y_respuestas | max_caracteres_total | 10000 | obligatoria | todos | todos | All the pairs together don't go over 10000 characters | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-112 | preguntas_y_respuestas | a_mano | Real doubts with their answers, not loose keywords | recomendada | todos | todos | The answer comes from the sheet, like everything else | oficial | confirmada_en_la_fuente | [especificación](https://support.google.com/merchants/answer/7052112?hl=en) | 24-dic-2026 | |
| GG-113 | preguntas_y_respuestas | a_mano | Add the ones your customers ask | recomendada | todos | todos | They help you get found in Google's AI searches. They're optional and don't change the approval | oficial | confirmada_en_la_fuente | [atributos conversacionales](https://support.google.com/merchants/answer/17085370?hl=en) | 24-dic-2026 | |
| GG-114 | cuenta | a_mano | Return policy published in the store and entered in the account | recomendada | todos | todos | Google recommends both | oficial | confirmada_en_la_fuente | [fichas gratis](https://support.google.com/merchants/answer/13889434?hl=en) | 24-dic-2026 | |
| GG-115 | cuenta | a_mano | Shipping cost set up in the account | recomendada | todos | todos | It's worth entering it even if your country doesn't require it | oficial | confirmada_en_la_fuente | [fichas gratis](https://support.google.com/merchants/answer/13889434?hl=en) | 24-dic-2026 | |
| GG-116 | planilla | a_mano | A .txt, .tsv, or .xml file of up to 4 GB | obligatoria | todos | cuando:se_importa | The .txt and .tsv are separated by tabs, with the English column names in section 5 | oficial | confirmada_en_la_fuente | [archivo de productos](https://support.google.com/merchants/answer/12631822?hl=en) | 24-dic-2026 | |
| GG-117 | planilla | a_mano | Deliver it as .tsv | recomendada | todos | cuando:se_importa | The pages for each field mention CSV too, but the file's page doesn't. With .tsv you meet both | criterio_nuestro | no_corresponde | [archivo de productos](https://support.google.com/merchants/answer/12631822?hl=en) | 24-dic-2026 | |
| GG-118 | todos_los_textos | a_mano | No brands or logos identical or nearly identical to someone else's | obligatoria | todos | todos | It applies to the listing and to the entire store. It's a serious violation: they can suspend the account | oficial | confirmada_en_la_fuente | [políticas](https://support.google.com/merchants/answer/6149970?hl=en) | 24-dic-2026 | |
| GG-119 | todos_los_textos | a_mano | No replica, imitation, clone, or look-alike next to someone else's brand | obligatoria | todos | todos | If they pass the product off as original, Google treats it as counterfeit | oficial | confirmada_en_la_fuente | [falsificaciones](https://support.google.com/merchants/answer/6149993?hl=en) | 24-dic-2026 | |
| GG-120 | todos_los_textos | a_mano | Compatible con (compatible with), and make clear that it isn't official | recomendada | todos | todos | Another brand can be named to say what your product works with | oficial | confirmada_en_la_fuente | [falsificaciones](https://support.google.com/merchants/answer/6149993?hl=en) | 24-dic-2026 | |
| GG-121 | todos_los_textos | a_mano | Characters, movies, and games, only with authorization | obligatoria | todos | todos | Google talks about copyrighted content; these examples are ours. What stops the listing is in `temas/marcas_y_personajes.md` | oficial | confirmada_en_la_fuente | [políticas](https://support.google.com/merchants/answer/6149970?hl=en) | 24-dic-2026 | |
| GG-122 | categoria | a_mano | No weapons, ammunition, tobacco, or drug accessories | obligatoria | todos | todos | They're prohibited products | oficial | confirmada_en_la_fuente | [políticas](https://support.google.com/merchants/answer/6149970?hl=en) | 24-dic-2026 | |
| GG-123 | categoria | a_mano | No 3D-printed weapon parts either | recomendada | todos | todos | That's our reading of the weapons ban: the page doesn't mention 3D printing | criterio_nuestro | no_corresponde | [políticas](https://support.google.com/merchants/answer/6149970?hl=en) | 24-dic-2026 | |
| GG-124 | categoria | a_mano | Adult items are marked as such | obligatoria | todos | todos | That content is restricted | oficial | confirmada_en_la_fuente | [políticas](https://support.google.com/merchants/answer/6149970?hl=en) | 24-dic-2026 | |
| GG-125 | categoria | a_mano | Products, not services | obligatoria | todos | todos | A service, like printing someone else's file, isn't accepted | oficial | confirmada_en_la_fuente | [contenido no admitido](https://support.google.com/merchants/answer/6150006?hl=en) | 24-dic-2026 | |
| GG-126 | categoria | a_mano | no_publicado | no_corresponde | todos | todos | The page doesn't mention STL files. Digital books and PDFs are left out of ads, not of free listings | no_publicado | confirmada_en_la_fuente | [contenido no admitido](https://support.google.com/merchants/answer/6150006?hl=en) | 24-dic-2026 | |

## 3. How it ranks results

**What Google says**
- It matches what the person searches for with the data in your listing. Meeting everything doesn't guarantee you'll appear ([free listings](https://support.google.com/merchants/answer/13889434?hl=en)).
- The title is one of the most visible parts. If it's specific and exact, it helps show it to the right people ([title](https://support.google.com/merchants/answer/6324415?hl=en)).
- Real brands and codes help. If the barcode exists and you don't enter it, the listing may be shown less ([identifiers](https://support.google.com/merchants/answer/160161?hl=en)).
- Merchant Center data can help you appear in Google's AI answers. You don't need an `llms.txt` file or special texts "for AI" ([Google Search's AI guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), page from 2-dic-2026).
- Listings can appear in search, the Shopping tab, Images, Lens, Maps, Gemini, and, in some countries, YouTube ([free listings](https://support.google.com/merchants/answer/13889434?hl=en)).
- Even if the product isn't in Merchant Center, Google can show what it read in your store ([free listings](https://support.google.com/merchants/answer/13889434?hl=en)). For that, the page carries, in a format Google understands, at least the name, the photo, and the price with its currency ([product structured data](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing), page from 8-sep-2026).

**What isn't known:** the ranking formula and how much each field weighs. Google doesn't publish it ([free listings](https://support.google.com/merchants/answer/13889434?hl=en)).

**What text and photos improve:** title, description, product data, questions, photos, and alt text.

**What text doesn't improve:** price, shipping cost, reviews, the account's history, and how many people search for the product.

The AI doesn't promise more sales or a place in the results.

## 4. How to export and upload products

We didn't go into any account: the menu names come from the help in English and your screen may say something else. If you can't find something, send the AI a screenshot without customers' details.

**Getting out what you already have.** We haven't looked into how to download products from Merchant Center. Download them from your store: the steps are in `tiendanube.md`, `shopify.md`, or `woocommerce.md`.

**Uploading.** Choose a route:

| Route | Who it's for | What you do |
|---|---|---|
| Your store sends the products | Tiendanube, Shopify, or WooCommerce | You connect your Google account from the store. After that you correct the texts in the store, not here |
| Google reads your store on its own | Another store with data Google can read | You accept it in the account. It looks for new products at least every 24 hours ([automatic upload](https://support.google.com/merchants/answer/12158480?hl=en)) |
| File | Anyone who wants to control each field, or tag the texts made with AI | You upload the file the AI builds for you (`GG-116`, `GG-117`) |
| Supplemental file | Anyone who already has the products uploaded and wants to add highlights or questions | You upload a file with the `id` column and only the new columns ([conversational attributes](https://support.google.com/merchants/answer/17085370?hl=en)) |

If the products go in from your store, there's nothing to paste on Google: the table in section 2 is for checking what you enter in the store. With a file, the listing's `forma_de_carga` is `importar`.

**With a file, step by step**
1. The AI builds the file with the column names in section 5 and one row per product or variant. A color or size without its own photo doesn't go in (`GG-38`): add it when there is one.
2. You save a copy of what you had before.
3. You open the file and look at the price, link, and code in each row.
4. You upload it to your Merchant Center account.
5. You check whether the account reports any problem and pass it to the AI.

**If an AI wrote the texts**
- Google wants to know (`GG-02`, `GG-16`). In the file it's written like this, with a made-up product:

```
structured_title
trained_algorithmic_media:"Maceta con plato, PLA, 12 cm, blanca"
```

- If the products go in from your store, the title and description travel as regular text, without that tag. The fields that carry it go in only by file or by program ([title](https://support.google.com/merchants/answer/6324415?hl=en)), and we didn't find how to add them to what the store sends. The AI has to tell you this before you choose.
- Read and correct each text anyway (`GG-18`). Google doesn't make clear whether an AI text corrected by a person stops counting as made with AI.

**If an AI made or retouched a photo**
- Google accepts it on one condition: the tag that says so goes inside the file, not written on the photo (`GG-44`, `GG-45`).
- The tag isn't erased. Resize or export first, and then check whether it's still there (`GG-46`, `GG-47`).
- The main photo is always a real photo. Google also accepts one made with AI ([AI content](https://support.google.com/merchants/answer/14743464?hl=en)); the condition is this repository's.

**Other routes you don't need to get started**
- Attribute rules change or fill in a field without touching the store. They're activated in Settings > Add-ons, with the "Advanced data source management" add-on ([attribute rules](https://support.google.com/merchants/answer/14994083?hl=en)).
- Google has an official connection for AI assistants, in a test version. It lets you look at products and problems, but not edit a product, and it asks for a Google Cloud project: it isn't for people who don't program ([Merchant's MCP](https://developers.google.com/merchant/api/guides/agentic-tools/merchant-data-mcp), page from 14-dic-2026).

## 5. Order of the fields on the screen

We didn't see the upload screen. The order is the one we suggest for the file, and `en_la_planilla` is the exact name of the column.

| orden | campo | en_la_pantalla | en_la_planilla | accion | sale_de |
|---|---|---|---|---|---|
| 1 | `codigo_propio` | sin_confirmar | `id` | `pegar` | lista |
| 2 | `titulo` | sin_confirmar | `title` | `pegar` | lista |
| 3 | `descripcion` | sin_confirmar | `description` | `pegar` | lista |
| 4 | `link_producto` | sin_confirmar | `link` | `pegar` | lista |
| 5 | `foto_1` | sin_confirmar | `image_link` | `subir` | lista |
| 6 | `foto_2` | sin_confirmar | `additional_image_link` | `subir` | lista |
| 7 | `foto_de_ambiente` | sin_confirmar | sin_confirmar | `subir` | `fotos` |
| 8 | `video` | sin_confirmar | `video_link` | `subir` | lista |
| 9 | `disponibilidad` | sin_confirmar | `availability` | `elegir` | lista |
| 10 | `precio` | sin_confirmar | `price` | `pegar` | lista |
| 11 | `precio_oferta` | sin_confirmar | `sale_price` | `pegar` | lista |
| 12 | `cuotas` | sin_confirmar | `installment` | `pegar` | `otro_cuotas` |
| 13 | `condicion` | sin_confirmar | `condition` | `elegir` | lista |
| 14 | `marca` | sin_confirmar | `brand` | `pegar` | lista |
| 15 | `codigo_de_barras` | sin_confirmar | `gtin` | `pegar` | lista |
| 16 | `codigo_fabricante` | sin_confirmar | `mpn` | `pegar` | lista |
| 17 | `motivo_sin_codigo` | sin_confirmar | `identifier_exists` | `elegir` | lista |
| 18 | `categoria` | sin_confirmar | `google_product_category` | `elegir` | lista |
| 19 | `categoria_propia` | sin_confirmar | `product_type` | `pegar` | `categoria` |
| 20 | `grupo_de_variantes` | sin_confirmar | `item_group_id` | `pegar` | `codigo_propio` |
| 21 | `color` | sin_confirmar | `color` | `pegar` | lista |
| 22 | `talle` | sin_confirmar | `size` | `pegar` | `variantes` |
| 23 | `material` | sin_confirmar | `material` | `pegar` | lista |
| 24 | `estampado` | sin_confirmar | `pattern` | `pegar` | `variantes` |
| 25 | `genero` | sin_confirmar | `gender` | `elegir` | lista |
| 26 | `edad` | sin_confirmar | `age_group` | `elegir` | lista |
| 27 | `es_conjunto` | sin_confirmar | `is_bundle` | `elegir` | `que_incluye` |
| 28 | `peso` | sin_confirmar | `product_weight` | `pegar` | lista |
| 29 | `medidas` | sin_confirmar | sin_confirmar | `pegar` | lista |
| 30 | `vineta_1` | sin_confirmar | `product_highlight` | `pegar` | lista |
| 31 | `caracteristicas` | sin_confirmar | `product_detail` | `pegar` | lista |
| 32 | `preguntas_y_respuestas` | sin_confirmar | `question_and_answer` | `pegar` | `otro_preguntas` |
| 33 | `variantes` | sin_confirmar | `id`, `title`, `image_link`, `mpn`, `color`, `size` | `elegir` | lista |

**To fill in the columns**
- **Texts made with AI:** instead of `title` and `description`, use `structured_title` and `structured_description` (`GG-02`, `GG-09`, `GG-16`, `GG-17`).
- **Variants:** `id` carries each variant's `codigo_propio`. `item_group_id` carries the product's `codigo_propio`, the same in all its rows. Each row also has its title (`GG-08`), its photo in `image_link` (`GG-38`), its color or size (`GG-84`), and its `mpn` (`GG-73`): they come from the `variantes` table.
- **Photos and video:** the spreadsheet takes the address, which is in the `link` column of the `fotos` table. `foto_3` onward uses the same column as `foto_2`.
- **If you make it and there's no barcode:** `brand` carries your business name and `mpn` your code. `gtin` stays empty and `identifier_exists` isn't used (`GG-66`, `GG-73`). The same goes for what you make to order. On Shopify it's the same (`SH-32`).
- **If there's no brand and no code at all:** `identifier_exists` carries `no` (`GG-77`). The sheet's `sin_marca` brand isn't copied (`GG-65`).
- **Availability:** `in_stock` is in stock and `out_of_stock`, out of stock. For a made-to-order product it comes from `otro_disponibilidad_en_la_tienda`. If it says preorder or backorder there, the AI doesn't choose on its own: `preorder` and `backorder` are on the list, but we didn't read when each one applies. It shows them to the person, and what they choose also goes in `confirmar_antes_de_pegar`.
- **Shipping** is set up in the account (`GG-115`). There's also a `shipping` column, but the sheet doesn't store that cost.
- **An optional field without a fact** stays empty. It isn't filled with anything.

**New keys on this platform:** `foto_de_ambiente`, `cuotas`, `categoria_propia`, `grupo_de_variantes`, `talle`, `estampado`, `es_conjunto`, and `preguntas_y_respuestas`. Installments and your customers' questions have no fixed place in the sheet: they're added as `otro_cuotas` and `otro_preguntas`. If there's a single size or pattern, it doesn't come from `variantes`: it comes from `otro_talle` or `otro_estampado`.

## 6. What we couldn't verify

- **Tagging AI texts when the product goes in from the store.** The supplemental file and the attribute rules look like the way, but no page confirms it, and the regular title wins if both are there.
- **What happens if an AI text goes in untagged.** We didn't find whether Google detects it or penalizes it.
- **How to add the AI tag to a photo that doesn't have it.** We didn't look into it. We also didn't see it made clear whether a small fix, like the light, needs it too.
- **What availability goes on a product that's made to order.** We read the list of values (`GG-54`), not what each one means or whether `preorder` and `backorder` ask for a date. The AI doesn't choose on its own: it asks what your store's page shows and puts the same (`GG-53`).
- **Whether shipping is required in your country.** In Argentina it isn't listed as required. For the other five it wasn't noted. Check whether your account asks for it (`GG-115`).
- **What the listings look like in Peru and Uruguay.** We didn't test it.
- **Whether the photo's framing is a requirement or a recommendation.** We put it as a recommendation (`GG-33`).
- **The names of three things in the file:** the column for the photo in a setting, the ones for the measurements, and the full list of ages.
- **The exact category that asks for a size.** We noted it in Spanish; Google's list is in English (`GG-87`).
- **Whether selling an STL file is accepted** (`GG-126`).
- **The steps inside the account.** We didn't go into any.
