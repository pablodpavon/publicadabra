# Tiendanube

The links in this file were read on the official page on 24-dic-2026. Tiendanube's help was read in its Argentine version; the two lengths that come from Brazil's help say so. No account was opened.

## 1. Countries and who it suits
- prefijo: TN
- paises: argentina, mexico, chile, colombia
- canales: no_tiene

**Where it works.** Its [terms](https://www.tiendanube.com/terminos-de-uso) name Argentina, Mexico, Colombia, Chile, and Brazil. We didn't see a version for Peru or Uruguay. In Brazil it's called Nuvemshop and it isn't part of this version.

**It suits you if** you want your own store without programming.

**Keep in mind** that the store doesn't bring buyers on its own: you have to connect it to Google and to social media.

## 2. Rule table

Google's own rules are in `google.md`. Here are the ones Tiendanube's help gives for sending products to Google. What stops a listing over other people's characters or brands is in `temas/marcas_y_personajes.md`.

| id | campo | tipo | valor | exigencia | pais | alcance | regla | nivel | rotulo | fuente | leido | rige_desde |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TN-01 | titulo | completar | si | obligatoria | todos | todos | Without a name there's no product to sell. The help doesn't give a list of required fields: it's our reading | criterio_nuestro | no_corresponde | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-02 | titulo | max_caracteres | no_publicado | no_corresponde | todos | todos | The help doesn't publish a maximum length for the name. If the product goes to Google, the one in `google.md` applies | no_publicado | confirmada_en_la_fuente | [nombre del producto](https://ayuda.tiendanube.com/es_AR/nombre-y-descripcion-del-producto/como-colocar-el-nombre-de-mis-productos) | 24-dic-2026 | |
| TN-03 | titulo | a_mano | It says what it is, clear, short, and without technical words | recomendada | todos | todos | The name says what the product is in words anyone understands | oficial | confirmada_en_la_fuente | [nombre del producto](https://ayuda.tiendanube.com/es_AR/nombre-y-descripcion-del-producto/como-colocar-el-nombre-de-mis-productos) | 24-dic-2026 | |
| TN-04 | titulo | texto_prohibido | `clase:mayusculas` | obligatoria | todos | cuando:va_a_google | Google doesn't accept a name all in capital letters | oficial | confirmada_en_la_fuente | [productos para canales de venta](https://ayuda.tiendanube.com/es_AR/123352-google-shopping/como-configurar-mis-productos-para-los-canales-de-venta) | 24-dic-2026 | |
| TN-84 | descripcion | texto_prohibido | `clase:mayusculas` | obligatoria | todos | cuando:va_a_google | Google doesn't accept a description all in capital letters | oficial | confirmada_en_la_fuente | [productos para canales de venta](https://ayuda.tiendanube.com/es_AR/123352-google-shopping/como-configurar-mis-productos-para-los-canales-de-venta) | 24-dic-2026 | |
| TN-05 | descripcion | max_caracteres | 500000 | obligatoria | todos | todos | Anything past that length is cut off. It accepts HTML | oficial | confirmada_en_la_fuente | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-06 | descripcion | max_caracteres | 32759 | recomendada | todos | cuando:se_importa | Excel cuts the cell at that length. Google Sheets empties it if it goes over 50000 | oficial | confirmada_en_la_fuente | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-07 | titulo_seo | max_caracteres | 70 | obligatoria | todos | todos | The search engine title accepts up to 70 characters | oficial | confirmada_en_la_fuente | [SEO del producto](https://ayuda.tiendanube.com/es_AR/160435-seo-del-producto/que-son-las-opciones-avanzadas-de-seo-de-mis-productos) | 24-dic-2026 | |
| TN-08 | titulo_seo | max_caracteres | 56 | recomendada | todos | todos | It's best not to go over 56. The idea comes from Brazil's help, which recommends that length | criterio_nuestro | no_corresponde | [planilla de Nuvemshop](https://atendimento.nuvemshop.com.br/pt_BR/importar-e-exportar-produtos/como-preencher-os-campos-da-planilha-de-carga-em-massa) | 24-dic-2026 | |
| TN-09 | titulo_seo | completar | si | recomendada | todos | todos | It's the title Google takes. If it's left empty, the name is used | criterio_nuestro | no_corresponde | [SEO del producto](https://ayuda.tiendanube.com/es_AR/160435-seo-del-producto/que-son-las-opciones-avanzadas-de-seo-de-mis-productos) | 24-dic-2026 | |
| TN-10 | descripcion_seo | max_caracteres | 160 | obligatoria | todos | todos | The description for search engines accepts up to 160. The page for programmers says 320: the stricter one goes here | oficial | confirmada_en_la_fuente | [SEO del producto](https://ayuda.tiendanube.com/es_AR/160435-seo-del-producto/que-son-las-opciones-avanzadas-de-seo-de-mis-productos) | 24-dic-2026 | |
| TN-11 | descripcion_seo | max_caracteres | 156 | recomendada | todos | todos | It's best not to go over 156. The idea comes from Brazil's help, which recommends that length | criterio_nuestro | no_corresponde | [planilla de Nuvemshop](https://atendimento.nuvemshop.com.br/pt_BR/importar-e-exportar-produtos/como-preencher-os-campos-da-planilha-de-carga-em-massa) | 24-dic-2026 | |
| TN-12 | descripcion_seo | completar | si | recomendada | todos | todos | It's the summary Google takes. If it's left empty, the description is used | criterio_nuestro | no_corresponde | [SEO del producto](https://ayuda.tiendanube.com/es_AR/160435-seo-del-producto/que-son-las-opciones-avanzadas-de-seo-de-mis-productos) | 24-dic-2026 | |
| TN-13 | etiquetas | completar | si | recomendada | todos | todos | The store's search uses the tags to find the product | criterio_nuestro | no_corresponde | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-14 | etiquetas | max_caracteres | no_publicado | no_corresponde | todos | todos | The help doesn't publish a maximum length for tags | no_publicado | confirmada_en_la_fuente | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-15 | categoria | a_mano | `Hogar > Cocina`; if there are several, separated by commas | obligatoria | todos | cuando:se_importa | The greater-than sign separates levels and the comma separates categories. If the name has one of those signs, put a backslash in front of it | oficial | confirmada_en_la_fuente | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-16 | categoria | a_mano | Choose the Google category for each category in the store | recomendada | todos | cuando:va_a_google | The Google category is set up in the store, by category | oficial | confirmada_en_la_fuente | [vincular Google Shopping](https://ayuda.tiendanube.com/es_AR/123352-google-shopping/como-vincular-tu-tiendanube-con-google-shopping) | 24-dic-2026 | |
| TN-17 | marca | completar | si | obligatoria | todos | cuando:va_a_google | To send the product to Google, the brand has to be filled in | oficial | confirmada_en_la_fuente | [productos para canales de venta](https://ayuda.tiendanube.com/es_AR/123352-google-shopping/como-configurar-mis-productos-para-los-canales-de-venta) | 24-dic-2026 | |
| TN-18 | marca | a_mano | Your business name | obligatoria | todos | cuando:lo_fabrico + cuando:va_a_google | If you make the product, the brand is your business name | oficial | confirmada_en_la_fuente | [productos para canales de venta](https://ayuda.tiendanube.com/es_AR/123352-google-shopping/como-configurar-mis-productos-para-los-canales-de-venta) | 24-dic-2026 | |
| TN-19 | marca | max_caracteres | no_publicado | no_corresponde | todos | todos | The help doesn't publish a maximum length for the brand | no_publicado | confirmada_en_la_fuente | [productos para canales de venta](https://ayuda.tiendanube.com/es_AR/123352-google-shopping/como-configurar-mis-productos-para-los-canales-de-venta) | 24-dic-2026 | |
| TN-20 | codigo_de_barras | a_mano | Leave the field empty | recomendada | todos | cuando:sin_codigo_de_barras | Only the real code is entered. If the product doesn't have one, the field stays empty | oficial | confirmada_en_la_fuente | [productos para canales de venta](https://ayuda.tiendanube.com/es_AR/123352-google-shopping/como-configurar-mis-productos-para-los-canales-de-venta) | 24-dic-2026 | |
| TN-21 | codigo_fabricante | a_mano | Leave it empty if you aren't sure | recomendada | todos | todos | Handmade items can go without this code (MPN) | oficial | confirmada_en_la_fuente | [productos para canales de venta](https://ayuda.tiendanube.com/es_AR/123352-google-shopping/como-configurar-mis-productos-para-los-canales-de-venta) | 24-dic-2026 | |
| TN-22 | codigo_fabricante | a_mano | Use your own code, only if you make the piece and nobody else sells it | recomendada | todos | cuando:lo_fabrico + cuando:va_a_google | Google prefers a code assigned by whoever makes it. Tiendanube accepts it being missing. Using the SKU is our suggestion | criterio_nuestro | no_corresponde | [identificadores de Google](https://support.google.com/merchants/answer/160161?hl=en) | 24-dic-2026 | |
| TN-23 | codigo_fabricante | max_caracteres | no_publicado | no_corresponde | todos | todos | The help doesn't publish a maximum length for the MPN | no_publicado | confirmada_en_la_fuente | [productos para canales de venta](https://ayuda.tiendanube.com/es_AR/123352-google-shopping/como-configurar-mis-productos-para-los-canales-de-venta) | 24-dic-2026 | |
| TN-24 | codigo_propio | max_caracteres | no_publicado | no_corresponde | todos | todos | The help doesn't publish a maximum length for the SKU | no_publicado | confirmada_en_la_fuente | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-25 | genero | completar | si | obligatoria | todos | cuando:va_a_google | To send the product to Google, the sex has to be filled in | oficial | confirmada_en_la_fuente | [productos para canales de venta](https://ayuda.tiendanube.com/es_AR/123352-google-shopping/como-configurar-mis-productos-para-los-canales-de-venta) | 24-dic-2026 | |
| TN-26 | genero | lista_de_valores | `Femenino`, `Masculino`, `Unisex` | obligatoria | todos | todos | Sex accepts only these three values | oficial | confirmada_en_la_fuente | [productos para canales de venta](https://ayuda.tiendanube.com/es_AR/123352-google-shopping/como-configurar-mis-productos-para-los-canales-de-venta) | 24-dic-2026 | |
| TN-27 | edad | completar | si | obligatoria | todos | cuando:va_a_google | To send the product to Google, the age range has to be filled in | oficial | confirmada_en_la_fuente | [productos para canales de venta](https://ayuda.tiendanube.com/es_AR/123352-google-shopping/como-configurar-mis-productos-para-los-canales-de-venta) | 24-dic-2026 | |
| TN-28 | edad | lista_de_valores | `0 a 3 meses`, `3 a 12 meses`, `1 a 5 años`, `5 a 13 años`, `Adulto` | obligatoria | todos | todos | The age range accepts only these five values | oficial | confirmada_en_la_fuente | [productos para canales de venta](https://ayuda.tiendanube.com/es_AR/123352-google-shopping/como-configurar-mis-productos-para-los-canales-de-venta) | 24-dic-2026 | |
| TN-29 | variantes | a_mano | Up to 3 properties | obligatoria | todos | cuando:tiene_variantes | A property is what changes: color, size, material | oficial | confirmada_en_la_fuente | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-30 | variantes | max_cantidad | 1000 | obligatoria | todos | cuando:tiene_variantes | A product accepts up to 1000 variants | oficial | confirmada_en_la_fuente | [API de productos](https://tiendanube.github.io/api-documentation/resources/product) | 24-dic-2026 | |
| TN-31 | variantes | a_mano | Without repeated property names or empty values | obligatoria | todos | cuando:tiene_variantes + cuando:se_importa | Each property has a different name and a value in every row | oficial | confirmada_en_la_fuente | [errores de la carga masiva](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/errores-comunes-de-la-carga-masiva) | 24-dic-2026 | |
| TN-32 | variantes | a_mano | One row per combination, all with the same URL identifier | obligatoria | todos | cuando:tiene_variantes + cuando:se_importa | Name, description, categories, and brand go only in the product's first row | oficial | confirmada_en_la_fuente | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-33 | variantes | a_mano | Don't add variants with the spreadsheet to a product that already has them | obligatoria | todos | cuando:tiene_variantes + cuando:se_importa | This page says it can't be done. Another one in the same help says values can be added to a property: the stricter one goes here. Do it by hand | oficial | confirmada_en_la_fuente | [qué se puede hacer con la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/que-se-puede-hacer-con-carga-masiva-de-productos-en-excel) | 24-dic-2026 | |
| TN-34 | precio | completar | si | obligatoria | todos | todos | Without a price the product isn't for sale. The help doesn't give a list of required fields: it's our reading | criterio_nuestro | no_corresponde | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-35 | precio | formato_de_dato | numero | obligatoria | todos | cuando:se_importa | It uses a point for decimals, with no comma and no peso sign | oficial | confirmada_en_la_fuente | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-36 | precio_oferta | a_mano | Lower than the price | recomendada | todos | todos | The promotional price has to be lower than the price | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| TN-37 | precio_oferta | a_mano | Request Google's approval without active discounts | obligatoria | todos | cuando:va_a_google | Only the original price goes to Google. With a promotion or a discount for bank transfer, it can reject the product | oficial | confirmada_en_la_fuente | [productos para canales de venta](https://ayuda.tiendanube.com/es_AR/123352-google-shopping/como-configurar-mis-productos-para-los-canales-de-venta) | 24-dic-2026 | |
| TN-38 | stock | formato_de_dato | entero | obligatoria | todos | cuando:se_importa | Decimals are cut off and negatives become 0 | oficial | confirmada_en_la_fuente | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-39 | stock | a_mano | Empty only if you want infinite stock | obligatoria | todos | cuando:se_importa | For a new product, an empty cell is loaded as infinite stock | oficial | confirmada_en_la_fuente | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-40 | paquete_peso | completar | si | recomendada | todos | todos | The weight is needed to calculate the shipping cost | oficial | confirmada_en_la_fuente | [subir un producto](https://ayuda.tiendanube.com/es_AR/122699-agregar-un-nuevo-producto/como-subir-un-producto-nuevo) | 24-dic-2026 | |
| TN-41 | paquete_peso | formato_de_dato | numero_kg | obligatoria | todos | cuando:se_importa | In kilos and without the unit: `0.35`. If you write `350g`, it saves 0.00 without warning | oficial | confirmada_en_la_fuente | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-42 | paquete_medidas | completar | si | recomendada | todos | todos | Height, width, and depth are needed to calculate the shipping cost | oficial | confirmada_en_la_fuente | [subir un producto](https://ayuda.tiendanube.com/es_AR/122699-agregar-un-nuevo-producto/como-subir-un-producto-nuevo) | 24-dic-2026 | |
| TN-43 | paquete_medidas | formato_de_dato | entero_cm | obligatoria | todos | cuando:se_importa | In centimeters, without decimals. The columns appear only if the store has an integrated shipping method | oficial | confirmada_en_la_fuente | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-44 | url_corta | formato_de_dato | sin_tildes_ni_espacios | obligatoria | todos | cuando:se_importa | It doesn't take ñ or capital letters either. Made-up example: `maceta-geometrica-pla` | oficial | confirmada_en_la_fuente | [errores comunes](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/errores-comunes-de-la-carga-masiva) | 24-dic-2026 | |
| TN-45 | url_corta | a_mano | Don't change it on a product that already exists | obligatoria | todos | cuando:se_importa | The URL identifier is the spreadsheet's key: if it changes, another product is created | oficial | confirmada_en_la_fuente | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-46 | visibilidad | lista_de_valores | `Visible`, `No listado`, `Oculto` | obligatoria | todos | cuando:se_importa | If the Mostrar en tienda (show in store) column is there too, this one takes priority | oficial | confirmada_en_la_fuente | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-47 | visibilidad | a_mano | New products go in as `Oculto` | recomendada | todos | todos | Upload new products hidden, review them, and only then publish them | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| TN-48 | envio_sin_cargo | lista_de_valores | `SI`, `NO` | obligatoria | todos | cuando:se_importa | In capital letters and without an accent | oficial | confirmada_en_la_fuente | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-49 | producto_fisico | lista_de_valores | `SI`, `NO` | obligatoria | todos | cuando:se_importa | In capital letters and without an accent. A digital product, like an STL file, takes `NO` | oficial | confirmada_en_la_fuente | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-50 | foto | foto_min_lado_corto_px | 1280 | recomendada | todos | todos | The help recommends 1280 on the short side, whether it's square or vertical | oficial | confirmada_en_la_fuente | [formato de foto](https://ayuda.tiendanube.com/es_AR/fotos-del-producto/cual-es-el-formato-ideal-de-la-fotografia-de-producto) | 24-dic-2026 | |
| TN-51 | foto | foto_min_px | no_publicado | no_corresponde | todos | todos | The help recommends a size, but doesn't publish a required minimum | no_publicado | confirmada_en_la_fuente | [formato de foto](https://ayuda.tiendanube.com/es_AR/fotos-del-producto/cual-es-el-formato-ideal-de-la-fotografia-de-producto) | 24-dic-2026 | |
| TN-52 | foto | foto_min_px | 1500x1500 | recomendada | todos | cuando:va_a_google | A photo of this size works for both Tiendanube and Google | criterio_nuestro | no_corresponde | [formato de foto](https://ayuda.tiendanube.com/es_AR/fotos-del-producto/cual-es-el-formato-ideal-de-la-fotografia-de-producto) | 24-dic-2026 | |
| TN-53 | foto | foto_proporcion | 1:1 | recomendada | todos | cuando:va_a_google | A square photo works for both Tiendanube and Google | criterio_nuestro | no_corresponde | [formato de foto](https://ayuda.tiendanube.com/es_AR/fotos-del-producto/cual-es-el-formato-ideal-de-la-fotografia-de-producto) | 24-dic-2026 | |
| TN-54 | foto | a_mano | All the photos with the same proportions | recomendada | todos | todos | The store doesn't adapt the proportions of the photos: they have to come the same | oficial | confirmada_en_la_fuente | [formato de foto](https://ayuda.tiendanube.com/es_AR/fotos-del-producto/cual-es-el-formato-ideal-de-la-fotografia-de-producto) | 24-dic-2026 | |
| TN-55 | foto | foto_max_mb | 0.5 | recomendada | todos | todos | The help recommends between 100 and 500 KB per photo | oficial | confirmada_en_la_fuente | [formato de foto](https://ayuda.tiendanube.com/es_AR/fotos-del-producto/cual-es-el-formato-ideal-de-la-fotografia-de-producto) | 24-dic-2026 | |
| TN-56 | foto | foto_max_mb | 10 | obligatoria | todos | todos | It's the cap through the API, the route programs use. The cap for uploading by hand isn't published | oficial | confirmada_en_la_fuente | [API de imágenes](https://tiendanube.github.io/api-documentation/resources/product-image) | 24-dic-2026 | |
| TN-57 | foto | foto_formatos | `webp`, `jpg`, `png`, `gif` | obligatoria | todos | todos | It doesn't accept AVIF | oficial | confirmada_en_la_fuente | [formato de foto](https://ayuda.tiendanube.com/es_AR/fotos-del-producto/cual-es-el-formato-ideal-de-la-fotografia-de-producto) | 24-dic-2026 | |
| TN-58 | foto | foto_formatos | `webp`, `jpg` | recomendada | todos | todos | Of the formats it accepts, the help prefers these two | oficial | confirmada_en_la_fuente | [formato de foto](https://ayuda.tiendanube.com/es_AR/fotos-del-producto/cual-es-el-formato-ideal-de-la-fotografia-de-producto) | 24-dic-2026 | |
| TN-59 | foto | a_mano | sRGB color | recomendada | todos | todos | The help recommends saving the photo in that color mode | oficial | confirmada_en_la_fuente | [formato de foto](https://ayuda.tiendanube.com/es_AR/fotos-del-producto/cual-es-el-formato-ideal-de-la-fotografia-de-producto) | 24-dic-2026 | |
| TN-60 | foto | max_cantidad | 250 | obligatoria | todos | todos | Up to 250 per product. The number comes from an API error message; no other is published for uploading by hand | oficial | confirmada_en_la_fuente | [API de imágenes](https://tiendanube.github.io/api-documentation/resources/product-image) | 24-dic-2026 | |
| TN-61 | foto | a_mano | no_publicado | no_corresponde | todos | todos | The help sets no rule on the background, or on text or logos in the photo. If it goes to Google, `google.md` applies | no_publicado | confirmada_en_la_fuente | [formato de foto](https://ayuda.tiendanube.com/es_AR/fotos-del-producto/cual-es-el-formato-ideal-de-la-fotografia-de-producto) | 24-dic-2026 | |
| TN-62 | foto | aviso_ia | no_publicado | no_corresponde | todos | todos | The store comes with an AI photo editor. We didn't find a rule that requires you to disclose it. If it goes to Google, `google.md` applies | no_publicado | confirmada_en_la_fuente | [editar fotos con IA](https://ayuda.tiendanube.com/es_AR/fotos-del-producto/editar-imagenes-para-tus-productos-tiendanube-usando-inteligencia-artificial) | 24-dic-2026 | |
| TN-63 | texto_alternativo | completar | si | recomendada | todos | todos | It helps Google know when to show the photo. It isn't in the spreadsheet: it's entered in the store | oficial | confirmada_en_la_fuente | [API de imágenes](https://tiendanube.github.io/api-documentation/resources/product-image) | 24-dic-2026 | |
| TN-64 | texto_alternativo | max_caracteres | no_publicado | no_corresponde | todos | todos | The help doesn't publish a maximum length for alt text | no_publicado | confirmada_en_la_fuente | [editar fotos con IA](https://ayuda.tiendanube.com/es_AR/fotos-del-producto/editar-imagenes-para-tus-productos-tiendanube-usando-inteligencia-artificial) | 24-dic-2026 | |
| TN-65 | video | max_cantidad | 1 | obligatoria | todos | todos | Only one video per product | oficial | confirmada_en_la_fuente | [video del producto](https://ayuda.tiendanube.com/es_AR/fotos-del-producto/como-agregar-un-video-en-el-detalle-de-mis-productos) | 24-dic-2026 | |
| TN-66 | video | a_mano | MP4 or MOV file, or a YouTube or Vimeo link | obligatoria | todos | todos | You can upload the file or paste a public link. Another, older help page mentions only the link | oficial | confirmada_en_la_fuente | [subir un producto](https://ayuda.tiendanube.com/es_AR/122699-agregar-un-nuevo-producto/como-subir-un-producto-nuevo) | 24-dic-2026 | |
| TN-67 | video | a_mano | From 15 to 30 seconds, preferably vertical | recomendada | todos | todos | A short, vertical video works best | oficial | confirmada_en_la_fuente | [video del producto](https://ayuda.tiendanube.com/es_AR/fotos-del-producto/como-agregar-un-video-en-el-detalle-de-mis-productos) | 24-dic-2026 | |
| TN-68 | video | a_mano | no_publicado | no_corresponde | todos | todos | The help doesn't publish a maximum size for the video file | no_publicado | confirmada_en_la_fuente | [subir un producto](https://ayuda.tiendanube.com/es_AR/122699-agregar-un-nuevo-producto/como-subir-un-producto-nuevo) | 24-dic-2026 | |
| TN-69 | planilla | a_mano | CSV separated by commas, in UTF-8 | obligatoria | todos | cuando:se_importa | It doesn't accept XLS or XLSX files | oficial | confirmada_en_la_fuente | [importar cambios](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-modificar-los-productos-de-forma-masiva) | 24-dic-2026 | |
| TN-70 | planilla | max_cantidad | 20000 | obligatoria | todos | cuando:se_importa | These are rows per file, and each variant counts as a row | oficial | confirmada_en_la_fuente | [errores comunes](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/errores-comunes-de-la-carga-masiva) | 24-dic-2026 | |
| TN-71 | planilla | a_mano | Don't delete any column or the first row | obligatoria | todos | cuando:se_importa | The spreadsheet goes back with the same columns it came out with | oficial | confirmada_en_la_fuente | [errores comunes](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/errores-comunes-de-la-carga-masiva) | 24-dic-2026 | |
| TN-72 | planilla | a_mano | Mark "Modificar productos ya existentes" (edit existing products) when correcting | obligatoria | todos | cuando:se_importa | If it isn't marked, the products are duplicated | oficial | confirmada_en_la_fuente | [importar cambios](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-modificar-los-productos-de-forma-masiva) | 24-dic-2026 | |
| TN-73 | planilla | a_mano | Empty changes nothing; a hyphen (`-`) deletes | obligatoria | todos | cuando:se_importa | It applies when editing a product that already exists. The hyphen deletes the price, or makes the stock infinite | oficial | confirmada_en_la_fuente | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-74 | planilla | a_mano | Photos are uploaded separately | obligatoria | todos | cuando:se_importa | The spreadsheet doesn't upload photos | oficial | confirmada_en_la_fuente | [qué se puede hacer con la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/que-se-puede-hacer-con-carga-masiva-de-productos-en-excel) | 24-dic-2026 | |
| TN-75 | planilla | a_mano | Test with one product before uploading the rest | recomendada | todos | cuando:se_importa | The help recommends avoiding accents and ñ, because Excel can break them. We keep them, save in UTF-8, and test first. The address always goes without accents | criterio_nuestro | no_corresponde | [cómo completar la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos) | 24-dic-2026 | |
| TN-76 | cuenta | a_mano | The spreadsheet needs a paid plan | obligatoria | todos | cuando:se_importa | It doesn't work on the Inicial or free plan | oficial | confirmada_en_la_fuente | [qué se puede hacer con la planilla](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/que-se-puede-hacer-con-carga-masiva-de-productos-en-excel) | 24-dic-2026 | |
| TN-77 | cuenta | a_mano | Already have one product entered by hand | obligatoria | todos | cuando:se_importa | It's needed before importing the first spreadsheet | oficial | confirmada_en_la_fuente | [importar cambios](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-modificar-los-productos-de-forma-masiva) | 24-dic-2026 | |
| TN-78 | cuenta | a_mano | Up to 100000 products per store | obligatoria | todos | todos | It's the cap on products in a store | oficial | confirmada_en_la_fuente | [API de productos](https://tiendanube.github.io/api-documentation/resources/product) | 24-dic-2026 | |
| TN-79 | cuenta | a_mano | A returns page and contact details in the footer | obligatoria | todos | cuando:va_a_google | The store needs them to connect with Google Shopping | oficial | confirmada_en_la_fuente | [vincular Google Shopping](https://ayuda.tiendanube.com/es_AR/123352-google-shopping/como-vincular-tu-tiendanube-con-google-shopping) | 24-dic-2026 | |
| TN-80 | cuenta | a_mano | Don't violate trademarks or copyright | obligatoria | todos | todos | Each owner answers for what they sell. There can be a warning, a suspension, or a closed account | oficial | confirmada_en_la_fuente | [términos](https://www.tiendanube.com/terminos-de-uso) | 24-dic-2026 | |
| TN-81 | cuenta | a_mano | No replicas or branded products without authorization | obligatoria | argentina | todos | It applies if you get paid through Pago Nube, Tiendanube's payment method. It also covers reselling original products without an authorized channel | oficial | confirmada_en_la_fuente | [rubros sin Pago Nube](https://ayuda.tiendanube.com/es_AR/pago-nube-2/industrias-no-permitidas-para-operar-con-pago-nube) | 24-dic-2026 | |
| TN-82 | cuenta | a_mano | No products "inspired by" a brand that use its name, its logo, or its photos | obligatoria | argentina | todos | It applies if you get paid through Pago Nube | oficial | confirmada_en_la_fuente | [rubros sin Pago Nube](https://ayuda.tiendanube.com/es_AR/pago-nube-2/industrias-no-permitidas-para-operar-con-pago-nube) | 24-dic-2026 | |
| TN-83 | cuenta | a_mano | No weapons, weapon parts, or weapon replicas | obligatoria | argentina | todos | It applies if you get paid through Pago Nube | oficial | confirmada_en_la_fuente | [rubros sin Pago Nube](https://ayuda.tiendanube.com/es_AR/pago-nube-2/industrias-no-permitidas-para-operar-con-pago-nube) | 24-dic-2026 | |

**Pago Nube and 3D printing.** Pago Nube's list applies to getting paid through that method; it isn't a general list for the store. A keychain with a club's crest, a figure from a movie, or a piece with a brand's logo is left out if there's no license. That last part is our reading of rules TN-81 and TN-82.

## 3. How it ranks results

**Inside your store**
- You decide the order, by hand or with the "Organizar" (organize) option ([Lumi](https://ayuda.tiendanube.com/es_AR/consejos-de-uso/como-me-puede-ayudar-lumi-a-gestionar-mi-catalogo-de-productos)).
- The store's search uses the tags to find the product ([how to fill in the spreadsheet](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos)).
- A "No listado" (unlisted) product doesn't show up in searches, or in the sitemap that search engines read, or in the sales channels ([products API](https://tiendanube.github.io/api-documentation/resources/product)).

**On Google**
- A name that describes the product helps in search engines ([product name](https://ayuda.tiendanube.com/es_AR/nombre-y-descripcion-del-producto/como-colocar-el-nombre-de-mis-productos)).
- Google takes the title and description for search engines. If they're empty, the name and description are used ([product SEO](https://ayuda.tiendanube.com/es_AR/160435-seo-del-producto/que-son-las-opciones-avanzadas-de-seo-de-mis-productos)).
- The alt text helps it know when to show a photo ([images API](https://tiendanube.github.io/api-documentation/resources/product-image)).
- For its AI answers, Google asks for good content, a page that can be found in search, and Merchant Center ([Google's AI guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)).

**On ChatGPT**
- Tiendanube's connection with ChatGPT is for paid ads, and it doesn't pass on your catalog by itself ([ChatGPT Ads](https://ayuda.tiendanube.com/es_AR/chatgpt-ads/que-es-chatgpt-ads-y-como-funciona-con-tiendanube)).
- To appear without paying, ChatGPT depends on what it reads on the web and on other data providers ([shopping in ChatGPT](https://help.openai.com/en/articles/11128490-shopping-with-chatgpt-search)).

**What isn't known**
- In what order Google Shopping shows the products. What Google does tell is in `google.md`.
- Whether your store's design passes the product's data to Google in a format it can read on its own. We didn't find an official page that says so.

| Text and photos improve it | Text and photos don't improve it |
|---|---|
| Name, description, title and description for search engines | Price and shipping cost |
| Tags and brand | Reviews |
| Photos and alt text | Speed of the store's design |
| | Age of the web address |

None of this guarantees sales or a place in the results.

## 4. How to export and upload products

The AI prepares the texts and the spreadsheet. You go into your account and upload. Never give it your password.

| Route | Good for | What you need |
|---|---|---|
| By hand | A few products, and always for photos | Your account |
| Spreadsheet | Many products, or correcting the ones already there | What TN-76 and TN-77 ask for, a computer, and permission to export |
| AI connector | Having the AI upload or correct from the chat | Claude, ChatGPT, or another compatible program |
| Lumi, Tiendanube's AI | Creating from a photo, writing the texts for search engines and the alt text | It's in every store; what it does depends on the plan |

### Getting the products out
1. On your computer, go to Productos > Lista de productos > Importar y exportar.
2. Export the entire catalog, or only what you filtered.
3. Mark the checkbox for descriptions. If not, the file comes out without them.
4. Save the CSV. Make a copy and don't touch it: it's your backup.
5. Give the CSV to the AI. The photos don't come in the file: send them separately.

Source: [download the list](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-descargar-la-lista-de-productos-de-mi-tiendanube). If your plan doesn't include the spreadsheet, copy each product's text and paste it into the chat.

### Uploading by hand
1. Open the product in your store, or create a new one.
2. Paste each field. The listing gives them to you one by one.
3. Upload the photos in the order shown and write the alt text for each one.
4. Add the video, if you have one: the file or the link (TN-66).
5. Review everything before making it visible.

### Uploading with the spreadsheet
1. The AI fills in the CSV you got from your store and doesn't change the first row. If you don't have that file, it can't build one from memory: the exact headers aren't published.
2. First test with a file that has a single product (TN-75).
3. Go to Productos > Lista de productos > Importar y exportar, and choose the new file.
4. If you're correcting products that are already there, mark "Modificar productos ya existentes" (TN-72).
5. If you don't want to touch a column, mark "Ignorar esta columna" (ignore this column). Don't delete it from the file.
6. Import. Once it starts, it can't be canceled ([what you can do with the spreadsheet](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/que-se-puede-hacer-con-carga-masiva-de-productos-en-excel)).
7. Look at the test product: accents, price, weight, stock, and variants. If it's right, upload the rest.
8. Upload the photos by hand. For many, there are apps from other companies ([photos in bulk](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-cargar-fotos-de-productos-de-forma-masiva-en-mi-tiendanube)).

The spreadsheet creates and edits products, but it doesn't delete them. Source for the steps: [import changes](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-modificar-los-productos-de-forma-masiva).

**The columns, as the help names them.** They're here so you can recognize them. The header in your file can be different, and it changes if your store has more than one language: go by the one in your file. Source: [how to fill in the spreadsheet](https://ayuda.tiendanube.com/es_AR/122710-importar-y-exportar-productos/como-completar-el-excel-de-carga-masiva-de-productos).

| Column in the help | Key in the listing |
|---|---|
| Identificador de URL | `url_corta` |
| Nombre | `titulo` |
| Categorías | `categoria` |
| Nombre y Valor de propiedad 1, 2 y 3 | `variantes` |
| Precio | `precio` |
| Precio promocional | `precio_oferta` |
| Peso | `paquete_peso` |
| Alto, Ancho, Profundidad | `paquete_medidas` |
| Stock | `stock` |
| SKU | `codigo_propio` |
| Código de barras | `codigo_de_barras` |
| Mostrar en tienda | `visibilidad`, with `SI` or `NO`. The Visibilidad column takes priority |
| Envío sin cargo | `envio_sin_cargo` |
| Descripción | `descripcion` |
| Tags | `etiquetas` |
| Título para SEO | `titulo_seo` |
| Descripción para SEO | `descripcion_seo` |
| Marca | `marca` |
| Producto físico | `producto_fisico` |
| MPN | `codigo_fabricante` |
| Sexo | `genero` |
| Rango de edad | `edad` |
| Costo | None. It's your own information: the AI doesn't ask for it or change it |
| Visibilidad | `visibilidad` |

### Uploading with the AI connector
It's optional. Tiendanube has an official connector so an AI can create and edit products from the chat ([AI connector](https://ayuda.tiendanube.com/es_AR/conectores-de-ia/como-gestionar-mi-tiendanube-con-herramientas-de-ia-sin-entrar-al-administrador)).

1. Follow Tiendanube's guide for your program: [connect Claude](https://ayuda.tiendanube.com/es_AR/conectores-de-ia/como-conectar-mi-tiendanube-a-claude) or [other AI tools](https://ayuda.tiendanube.com/es_AR/conectores-de-ia/como-conectar-mi-tiendanube-con-herramientas-de-ia-compatibles-con-mcp).
2. You log in on Tiendanube's page. The AI doesn't see your password.
3. Ask it to show you first what it's going to change.
4. Product changes go straight to the store, without a draft. Ask it to create new products hidden (TN-47).
5. Look at each confirmation request before accepting: in Claude, the connector also has actions that delete.

The connector doesn't generate images ([AI connector](https://ayuda.tiendanube.com/es_AR/conectores-de-ia/como-gestionar-mi-tiendanube-con-herramientas-de-ia-sin-entrar-al-administrador)). The guide for Claude contradicts itself ([connect Claude](https://ayuda.tiendanube.com/es_AR/conectores-de-ia/como-conectar-mi-tiendanube-a-claude)): in one part it says it works only in the desktop app, and in another, that it also works on the web with a Pro or Max plan.

### Uploading with Lumi
Lumi works with up to 20 products at a time, and with up to 50 variants for price and stock ([Lumi](https://ayuda.tiendanube.com/es_AR/consejos-de-uso/como-me-puede-ayudar-lumi-a-gestionar-mi-catalogo-de-productos)). What it writes is compared with the sheet before publishing: it can't add facts that aren't there.

### Connecting with Google and social media
- **Google:** it's connected in Canales de venta > Google Shopping ([link Google Shopping](https://ayuda.tiendanube.com/es_AR/123352-google-shopping/como-vincular-tu-tiendanube-con-google-shopping)). Before that, check TN-37 and TN-79.
- **Instagram and Facebook Shopping:** of the four countries in this file, the help offers them only for Mexico ([products for sales channels](https://ayuda.tiendanube.com/es_AR/123352-google-shopping/como-configurar-mis-productos-para-los-canales-de-venta)).

## 5. Order of the fields on the screen

We didn't see the upload screen from the inside. This order is that of the spreadsheet columns in the help, with the photos and the video at the end. If your screen shows another order, follow the one on your screen. Where it says `sin_confirmar`, the AI uses the name from the column table in section 4 as the field's title; for what isn't in the spreadsheet, Foto 1, Texto alternativo 1, and Video.

| orden | campo | en_la_pantalla | en_la_planilla | accion | sale_de |
|---|---|---|---|---|---|
| 1 | url_corta | sin_confirmar | sin_confirmar | pegar | lista |
| 2 | titulo | sin_confirmar | sin_confirmar | pegar | lista |
| 3 | categoria | sin_confirmar | sin_confirmar | elegir | lista |
| 4 | variantes | sin_confirmar | sin_confirmar | elegir | lista |
| 5 | precio | sin_confirmar | sin_confirmar | pegar | lista |
| 6 | precio_oferta | sin_confirmar | sin_confirmar | pegar | lista |
| 7 | paquete_peso | sin_confirmar | sin_confirmar | pegar | lista |
| 8 | paquete_medidas | sin_confirmar | sin_confirmar | pegar | lista |
| 9 | stock | sin_confirmar | sin_confirmar | pegar | lista |
| 10 | codigo_propio | sin_confirmar | sin_confirmar | pegar | lista |
| 11 | codigo_de_barras | sin_confirmar | sin_confirmar | pegar | lista |
| 12 | envio_sin_cargo | sin_confirmar | sin_confirmar | elegir | otro_envio_sin_cargo |
| 13 | descripcion | sin_confirmar | sin_confirmar | pegar | lista |
| 14 | etiquetas | sin_confirmar | sin_confirmar | pegar | lista |
| 15 | titulo_seo | sin_confirmar | sin_confirmar | pegar | lista |
| 16 | descripcion_seo | sin_confirmar | sin_confirmar | pegar | lista |
| 17 | marca | sin_confirmar | sin_confirmar | pegar | lista |
| 18 | producto_fisico | sin_confirmar | sin_confirmar | elegir | otro_producto_fisico |
| 19 | codigo_fabricante | sin_confirmar | sin_confirmar | pegar | lista |
| 20 | genero | sin_confirmar | sin_confirmar | elegir | lista |
| 21 | edad | sin_confirmar | sin_confirmar | elegir | lista |
| 22 | visibilidad | sin_confirmar | sin_confirmar | elegir | lista |
| 23 | foto_1 | sin_confirmar | no_tiene | subir | lista |
| 24 | texto_alternativo_1 | sin_confirmar | no_tiene | pegar | lista |
| 25 | foto_2 | sin_confirmar | no_tiene | subir | lista |
| 26 | texto_alternativo_2 | sin_confirmar | no_tiene | pegar | lista |
| 27 | video | sin_confirmar | no_tiene | subir | lista |

- **Two keys are new:** `envio_sin_cargo` and `producto_fisico`. They come from facts added at the end of the sheet, with `otro_` in front. The person decides `envio_sin_cargo`. `producto_fisico` is `NO` only if a digital file is being sold.
- **`url_corta` is generated on its own** when uploading by hand. In the spreadsheet it's the product's key (TN-45).
- **`genero` and `edad` aren't guessed.** If the sheet doesn't say who the product is for, ask. The person decides whether to use `Adulto` or `Unisex`.
- **The video can go in two ways:** a file is uploaded; a link is pasted (TN-66).
- **Weight and measurements:** we use those of the closed package, because shipping is worked out from them. That's our own advice.

## 6. What we couldn't verify

- **The exact headers of the spreadsheet** and the names of the fields on the screen. It takes a file exported from a real store.
- **The maximum lengths** of the name, SKU, brand, MPN, tags, and alt text. The help doesn't publish the ones for categories and address either.
- **The maximum size** of a photo uploaded by hand, and of a video.
- **Whether the weight and measurements** are asked for with the package or without it.
- **Whether variants can be added** with the spreadsheet to a product that already has them: two pages of the help contradict each other (TN-33).
- **Whether the AI connector** can upload photos from a link, alt text, texts for search engines, or the MPN.
- **Whether the store keeps the AI tag** inside a photo. Google requires it: the rule is in `google.md`. It still has to be tested with a photo.
- **Whether the connection with Google** reports that a product has no barcode, or that a text was made with AI.
- **Whether the full terms** say anything about texts or photos made with AI. We didn't find a prohibition on the summary page ([terms](https://www.tiendanube.com/terminos-de-uso)).
- **Whether Pago Nube's rules** are the same outside Argentina. If you sell in another country, ask Tiendanube.
- **How much the apps cost** that upload many photos, and what cap they have.
