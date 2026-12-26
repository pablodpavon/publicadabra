# Meta catalog and WhatsApp Business

## 1. Countries and who it suits
- prefijo: MW
- paises: argentina, mexico, chile, colombia, peru, uruguay
- canales: whatsapp_business, catalogo_de_meta

The rules were read on Meta's and WhatsApp's official pages on 24-dic-2026. Facebook Marketplace is something else and has its own file.

| Channel | What it is | Who it suits |
|---|---|---|
| `whatsapp_business` | The catalog you build in the WhatsApp Business app and share by chat | Anyone who sells by chat and anyone without a website: the link is optional |
| `catalogo_de_meta` | The product list you upload in Commerce Manager, Meta's panel for businesses. It feeds the shop and the tags on Instagram and Facebook, and the ads | Anyone with a website. It can also be connected to the WhatsApp Business app |

**What there is in each country**

| Country | Shop and tags on Instagram and Facebook | Where people pay | What to use |
|---|---|---|---|
| Argentina, Chile, Colombia, Peru, Uruguay | [Not available](https://www.facebook.com/business/help/549256849084694) | On your website, or however you arrange it by chat | The WhatsApp Business catalog. On Instagram, regular posts with your link or an "escribime" (message me) |
| Mexico | [Yes, in open beta](https://www.facebook.com/business/help/549256849084694) | [On your website](https://www.facebook.com/business/help/1314349509894768) | The shop with tags, and the WhatsApp Business catalog |

- **The country comes first.** Outside Mexico, the AI doesn't promise a shop or tags on Instagram.
- **If there's no website,** the AI suggests `whatsapp_business`. That's our own advice (MW-68).
- **We didn't find an official list of countries** for the WhatsApp catalog or for the ads catalog. We didn't see a restriction for these six either.

## 2. Rule table

The example values are made up. The rules on characters, other people's brands, licenses, and toys are in `temas/`.

| id | campo | tipo | valor | exigencia | pais | alcance | regla | nivel | rotulo | fuente | leido | rige_desde |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MW-01 | cuenta | a_mano | Without a shop or product tags | obligatoria | argentina, chile, colombia, peru, uruguay | cuando:canal_catalogo_de_meta | These countries aren't on Meta's list with a shop and product tags on Instagram and Facebook | oficial | confirmada_en_la_fuente | [países con tienda](https://www.facebook.com/business/help/549256849084694) | 24-dic-2026 | |
| MW-02 | cuenta | a_mano | Shop and tags, in open beta | obligatoria | mexico | cuando:canal_catalogo_de_meta | Mexico does have a shop and tags, still as a feature in testing | oficial | confirmada_en_la_fuente | [países con tienda](https://www.facebook.com/business/help/549256849084694) | 24-dic-2026 | |
| MW-03 | cuenta | a_mano | True business, domain, and details | obligatoria | mexico | cuando:canal_catalogo_de_meta | For the shop, the account is trustworthy, follows the policies, and represents your business and your domain | oficial | confirmada_en_la_fuente | [requisitos de comercio](https://www.facebook.com/business/help/2347002662267537) | 24-dic-2026 | |
| MW-04 | cuenta | a_mano | Payment is on your website | obligatoria | mexico | cuando:canal_catalogo_de_meta | The shop sends people to the seller's website to pay; they don't pay inside the app | oficial | confirmada_en_la_fuente | [pago en la web](https://www.facebook.com/business/help/1314349509894768) | 24-dic-2026 | |
| MW-05 | cuenta | a_mano | Up to 500 products | obligatoria | todos | cuando:canal_whatsapp_business | The app's catalog accepts up to 500 products | oficial | confirmada_en_la_fuente | [crear el catálogo de WhatsApp](https://faq.whatsapp.com/405903568419894) | 24-dic-2026 | |
| MW-06 | cuenta | a_mano | By hand, with fewer than 50 products | recomendada | todos | cuando:canal_catalogo_de_meta | Uploading by hand is recommended for fewer than 50 products; with more, a spreadsheet | oficial | confirmada_en_la_fuente | [carga a mano](https://www.facebook.com/business/help/1670875312991238) | 24-dic-2026 | |
| MW-07 | cuenta | a_mano | Up to 100 appeals at a time | obligatoria | todos | cuando:canal_catalogo_de_meta | If Meta rejects products, you can appeal for up to 100 at once | oficial | confirmada_en_la_fuente | [revisión de productos](https://www.facebook.com/business/help/2741254916111768) | 24-dic-2026 | |
| MW-08 | titulo | completar | si | obligatoria | todos | cuando:canal_catalogo_de_meta | The title is required | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-09 | titulo | max_caracteres | 200 | obligatoria | todos | cuando:canal_catalogo_de_meta | The title accepts up to 200 characters | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-10 | titulo | max_caracteres | 65 | recomendada | todos | cuando:canal_catalogo_de_meta | A title of up to 65 characters is recommended | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-11 | titulo | texto_prohibido | `oferta`, `envío gratis`, `más vendido`, `regalo ideal`, `clase:mayusculas` | recomendada | todos | cuando:canal_catalogo_de_meta | The title has no promotions, no praise, and isn't all in capital letters | oficial | confirmada_en_la_fuente | [títulos](https://www.facebook.com/business/help/2104231189874655) | 24-dic-2026 | |
| MW-12 | titulo | texto_prohibido | `clase:repetida_3` | recomendada | todos | cuando:canal_catalogo_de_meta | Meta asks you not to stuff the title with words. Counting three repetitions is the measure we chose | criterio_nuestro | no_corresponde | [títulos](https://www.facebook.com/business/help/2104231189874655) | 24-dic-2026 | |
| MW-13 | titulo | a_mano | What it is and the detail that sets it apart | recomendada | todos | cuando:canal_catalogo_de_meta | The title says what the product is and what makes it different from the others | oficial | confirmada_en_la_fuente | [títulos](https://www.facebook.com/business/help/2104231189874655) | 24-dic-2026 | |
| MW-14 | titulo | completar | si | obligatoria | todos | cuando:canal_whatsapp_business | The name is required | oficial | confirmada_en_la_fuente | [cargar un ítem en WhatsApp](https://faq.whatsapp.com/833697274483076/) | 24-dic-2026 | |
| MW-15 | titulo | a_mano | Different for each product | obligatoria | todos | cuando:canal_whatsapp_business | There can't be two products with the same name in the catalog | oficial | confirmada_en_la_fuente | [cargar un ítem en WhatsApp](https://faq.whatsapp.com/833697274483076/) | 24-dic-2026 | |
| MW-16 | titulo | max_caracteres | no_publicado | no_corresponde | todos | cuando:canal_whatsapp_business | We didn't find the maximum length of the name published | no_publicado | confirmada_en_la_fuente | [cargar un ítem en WhatsApp](https://faq.whatsapp.com/833697274483076/) | 24-dic-2026 | |
| MW-17 | titulo | max_caracteres | <65 | recomendada | todos | cuando:canal_whatsapp_business | With fewer than 65, the same title works on WhatsApp and in the Meta catalog | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| MW-18 | descripcion | completar | si | obligatoria | todos | cuando:canal_catalogo_de_meta | The description is required | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-19 | descripcion | min_caracteres | 30 | obligatoria | todos | cuando:canal_catalogo_de_meta | The description has at least 30 characters | oficial | confirmada_en_la_fuente | [descripciones](https://www.facebook.com/business/help/2302017289821154) | 24-dic-2026 | |
| MW-20 | descripcion | max_caracteres | 9999 | obligatoria | todos | cuando:canal_catalogo_de_meta | The description accepts up to 9999 characters | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-21 | descripcion | texto_prohibido | `clase:html`, `clase:link`, `clase:mayusculas` | obligatoria | todos | cuando:canal_catalogo_de_meta | The description is plain text, without links and not all in capital letters | oficial | confirmada_en_la_fuente | [descripciones](https://www.facebook.com/business/help/2302017289821154) | 24-dic-2026 | |
| MW-110 | descripcion | texto_prohibido | `clase:telefono`, `clase:mail`, `!!!`, `envío`, `envíos` | recomendada | todos | cuando:canal_catalogo_de_meta | Meta recommends not putting contact details, shipping information, or repeated punctuation | oficial | confirmada_en_la_fuente | [descripciones](https://www.facebook.com/business/help/2302017289821154) | 24-dic-2026 | |
| MW-22 | descripcion | a_mano | No details about the business or the delivery | recomendada | todos | cuando:canal_catalogo_de_meta | The description talks about the product. Who sells it, the shipping, and the days to ship don't go there | oficial | confirmada_en_la_fuente | [descripciones](https://www.facebook.com/business/help/2302017289821154) | 24-dic-2026 | |
| MW-23 | descripcion | a_mano | Longer than the title and different | recomendada | todos | cuando:canal_catalogo_de_meta | The description doesn't repeat the title: it adds material, measurements, use, and care | oficial | confirmada_en_la_fuente | [descripciones](https://www.facebook.com/business/help/2302017289821154) | 24-dic-2026 | |
| MW-24 | descripcion | max_caracteres | no_publicado | no_corresponde | todos | cuando:canal_whatsapp_business | We didn't find the maximum length of the description published; on WhatsApp it's optional | no_publicado | confirmada_en_la_fuente | [cargar un ítem en WhatsApp](https://faq.whatsapp.com/833697274483076/) | 24-dic-2026 | |
| MW-25 | codigo_propio | completar | si | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | Each row has your code, without repeats | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-26 | codigo_propio | max_caracteres | 100 | obligatoria | todos | cuando:canal_catalogo_de_meta | Your own code accepts up to 100 characters | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-27 | codigo_propio | a_mano | Always written the same way and different from the group code | obligatoria | todos | cuando:canal_catalogo_de_meta | Meta tells capital letters from lowercase: `mac-01` and `MAC-01` are two different codes | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-28 | grupo_de_variantes | completar | si | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa + cuando:tiene_variantes | All of a product's variants have the same group code | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-29 | grupo_de_variantes | max_caracteres | 100 | obligatoria | todos | cuando:canal_catalogo_de_meta | The group code accepts up to 100 characters | oficial | confirmada_en_la_fuente | [campos, para programadores](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/catalog/fields) | 24-dic-2026 | |
| MW-30 | variantes | a_mano | One row per combination | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa + cuando:tiene_variantes | Each variant goes in its row, with its code and at least one detail that changes | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-31 | variantes | a_mano | One product with the options in the description; if the price changes, one for each option | recomendada | todos | cuando:canal_whatsapp_business + cuando:tiene_variantes | We didn't find how the app handles variants; this way the buyer sees everything and no name is repeated | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| MW-32 | marca | completar | si | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | The help requires the brand. The technical documentation accepts the barcode or the manufacturer's code in its place: the stricter one goes here | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-33 | marca | max_caracteres | 100 | obligatoria | todos | cuando:canal_catalogo_de_meta | The brand accepts up to 100 characters | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-34 | marca | a_mano | Your brand or your business name | obligatoria | todos | cuando:canal_catalogo_de_meta | The page asks for the brand. Using the business name when the sheet says `sin_marca` is our own advice. Someone else's brand that the product doesn't have never goes in | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-35 | codigo_de_barras | formato_de_dato | digitos:8,12,13,14 | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:con_codigo_de_barras | The barcode has digits only, and it's the product's real one | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-36 | codigo_de_barras | a_mano | Leave out the `gtin` column | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa + cuando:sin_codigo_de_barras | Without a barcode, the brand is enough. One isn't made up | oficial | confirmada_en_la_fuente | [campos, documentación técnica](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/catalog/fields) | 24-dic-2026 | |
| MW-37 | motivo_sin_codigo | a_mano | `no`, only if brand, barcode, and manufacturer's code are all missing | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | The `identifier_exists` column says that there's none of the three; empty, it gives an error. With the brand filled in, it isn't needed | oficial | confirmada_en_la_fuente | [campos, documentación técnica](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/catalog/fields) | 24-dic-2026 | |
| MW-38 | codigo_fabricante | max_caracteres | 100 | obligatoria | todos | cuando:canal_catalogo_de_meta | The manufacturer's code is optional and accepts up to 100 characters | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-39 | condicion | completar | si | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | The condition is required | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-40 | condicion | lista_de_valores | `new`, `refurbished`, `used` | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | The condition goes in English, exactly like that. The technical documentation accepts more values; we use the three that are on both pages | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-41 | categoria | a_mano | The most specific one on Google's or Facebook's list | recomendada | todos | cuando:canal_catalogo_de_meta | The category is optional; if there is one, the most specific is best, and not "Otros" (Other) | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-42 | categoria_propia | max_caracteres | 1000 | obligatoria | todos | cuando:canal_catalogo_de_meta | Your own category is optional and accepts up to 1000 characters | oficial | confirmada_en_la_fuente | [campos, para programadores](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/catalog/fields) | 24-dic-2026 | |
| MW-43 | color | max_caracteres | 200 | obligatoria | todos | cuando:canal_catalogo_de_meta | The color accepts up to 200 characters | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-44 | color | a_mano | In words | obligatoria | todos | cuando:canal_catalogo_de_meta | The color is written with its name, like red, and not with a code | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-45 | material | max_caracteres | 200 | obligatoria | todos | cuando:canal_catalogo_de_meta | The material accepts up to 200 characters | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-46 | estampado | max_caracteres | 100 | obligatoria | todos | cuando:canal_catalogo_de_meta | The pattern accepts up to 100 characters | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-47 | talle | completar | si | obligatoria | mexico | cuando:canal_catalogo_de_meta + categoria: Ropa; Calzado | In the shop, clothing and footwear have a size | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-48 | talle | max_caracteres | 200 | obligatoria | todos | cuando:canal_catalogo_de_meta | The size accepts up to 200 characters | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-49 | otras_opciones | max_cantidad | 3 | obligatoria | todos | cuando:canal_catalogo_de_meta | For what changes and has no column of its own: up to three options, written like `Altura:12 cm` | oficial | confirmada_en_la_fuente | [campos, para programadores](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/catalog/fields) | 24-dic-2026 | |
| MW-50 | genero | a_mano | A value from Meta's list, like `unisex` | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | Gender is optional and doesn't accept free text | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-51 | edad | a_mano | A value from Meta's list, like `adult` or `kids` | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | The age group is optional and doesn't accept free text | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-52 | pais_de_origen | completar | si | obligatoria | todos | cuando:canal_whatsapp_business | When creating or editing a product, you choose the country where it was made. We read it in the steps for WhatsApp Web | oficial | confirmada_en_la_fuente | [cargar un ítem en WhatsApp](https://faq.whatsapp.com/833697274483076/) | 24-dic-2026 | |
| MW-53 | precio | completar | si | obligatoria | todos | cuando:canal_catalogo_de_meta | The price is required | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-54 | precio | formato_de_dato | numero_y_moneda | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | A number with a point, a space, and the currency in three letters: `15000.00 ARS`. Without the peso sign and without a comma | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-55 | precio | formato_de_dato | numero | obligatoria | todos | cuando:canal_whatsapp_business | The price is optional and goes as a number | oficial | confirmada_en_la_fuente | [cargar un ítem en WhatsApp](https://faq.whatsapp.com/833697274483076/) | 24-dic-2026 | |
| MW-56 | precio_oferta | formato_de_dato | numero_y_moneda | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | The sale price is written the same way as the price | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-57 | precio_oferta | a_mano | Lower than the price | obligatoria | todos | cuando:canal_catalogo_de_meta | The sale price is lower than the regular one; if it's the same or higher, it fails | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-58 | fechas_de_oferta | a_mano | Start, slash, and end, with time and time zone | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | The sale dates are optional. The start is written like `2026-12-24T00:00-03:00` | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-59 | disponibilidad | completar | si | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | Availability is required | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-60 | disponibilidad | lista_de_valores | `in stock`, `out of stock` | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | Availability goes in English, exactly like that. `preorder` is for enabled integrations | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-61 | disponibilidad | a_mano | `in stock` if you can take the order today; if not, `out of stock` | recomendada | todos | cuando:canal_catalogo_de_meta + cuando:a_pedido | We didn't find which value Meta asks for on items made to order | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| MW-62 | stock | formato_de_dato | entero | obligatoria | todos | cuando:canal_catalogo_de_meta | Units are optional and go as a whole number | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-63 | paquete_peso | a_mano | Number, space, and unit: `0.35 kg` or `350 g` | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | The shipping weight is optional and has the unit written | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-64 | visibilidad | lista_de_valores | `active`, `archived` | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | The status is optional and accepts only one of these two values | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-65 | link_producto | completar | si | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | The help requires the link. The technical documentation recommends it, and requires it only for the shop: the stricter one goes here | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-66 | link_producto | a_mano | That product's page on your website, with `http://` or `https://` | obligatoria | todos | cuando:canal_catalogo_de_meta | The link opens that product. The home page or a Facebook page doesn't work | oficial | confirmada_en_la_fuente | [campos, documentación técnica](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/catalog/fields) | 24-dic-2026 | |
| MW-67 | link_producto | a_mano | From your own domain | obligatoria | mexico | cuando:canal_catalogo_de_meta | In the shop, the link can only be from your domain | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-68 | link_producto | a_mano | Without a website, use WhatsApp Business | recomendada | todos | cuando:canal_catalogo_de_meta | In the WhatsApp app the link is optional; for the Meta catalog, we don't know whether it lets you save without a link | criterio_nuestro | no_corresponde | [cargar un ítem en WhatsApp](https://faq.whatsapp.com/833697274483076/) | 24-dic-2026 | |
| MW-69 | foto_1 | completar | si | obligatoria | todos | cuando:canal_catalogo_de_meta | At least one photo is needed. A placeholder image doesn't work | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-70 | foto_1 | completar | si | obligatoria | todos | cuando:canal_whatsapp_business | At least one photo or one video is needed. We always ask for the photo | oficial | confirmada_en_la_fuente | [cargar un ítem en WhatsApp](https://faq.whatsapp.com/833697274483076/) | 24-dic-2026 | |
| MW-71 | foto | foto_min_px | 500x500 | obligatoria | todos | cuando:canal_catalogo_de_meta | Every photo measures at least 500 by 500 | oficial | confirmada_en_la_fuente | [campos, documentación técnica](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/catalog/fields) | 24-dic-2026 | |
| MW-72 | foto | foto_min_px | 1024x1024 | recomendada | todos | cuando:canal_catalogo_de_meta | 1024 by 1024 is recommended | oficial | confirmada_en_la_fuente | [fotos de producto](https://www.facebook.com/business/help/686259348512056) | 24-dic-2026 | |
| MW-73 | foto | foto_proporcion | 1:1 | recomendada | todos | cuando:canal_catalogo_de_meta | Facebook and Instagram shops show the photo as a square | oficial | confirmada_en_la_fuente | [fotos de producto](https://www.facebook.com/business/help/686259348512056) | 24-dic-2026 | |
| MW-74 | foto | foto_max_mb | <8 | obligatoria | todos | cuando:canal_catalogo_de_meta | The photo is under 8 MB | oficial | confirmada_en_la_fuente | [campos, documentación técnica](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/catalog/fields) | 24-dic-2026 | |
| MW-75 | foto | foto_formatos | `jpg`, `png` | obligatoria | todos | cuando:canal_catalogo_de_meta | The photo is JPEG or PNG | oficial | confirmada_en_la_fuente | [campos, documentación técnica](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/catalog/fields) | 24-dic-2026 | |
| MW-76 | foto | min_cantidad | 4 | recomendada | todos | cuando:canal_catalogo_de_meta | Four photos or more are recommended | oficial | confirmada_en_la_fuente | [fotos de producto](https://www.facebook.com/business/help/686259348512056) | 24-dic-2026 | |
| MW-77 | foto | max_cantidad | 21 | obligatoria | todos | cuando:canal_catalogo_de_meta | One main one and up to 20 more in the spreadsheet. The technical documentation says 50 more: the stricter one goes here | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-78 | foto_1 | a_mano | A link to the image; if the photo changes, the link changes | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | In the spreadsheet, the photo goes as a link. A new photo with the old link isn't enough | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-79 | foto | a_mano | No text, calls to buy, codes, or watermarks that cover the product, and no information that expires | recomendada | todos | cuando:canal_catalogo_de_meta | The photo is clean, with nothing on top of the product | oficial | confirmada_en_la_fuente | [fotos de producto](https://www.facebook.com/business/help/686259348512056) | 24-dic-2026 | |
| MW-80 | foto | a_mano | It represents the product that's delivered | obligatoria | todos | cuando:canal_catalogo_de_meta | What's seen in the photo is what the person receives | oficial | confirmada_en_la_fuente | [fotos de producto](https://www.facebook.com/business/help/686259348512056) | 24-dic-2026 | |
| MW-81 | foto | a_mano | White background | recomendada | todos | cuando:canal_catalogo_de_meta | A white background is recommended, but it isn't required | oficial | confirmada_en_la_fuente | [fotos de producto](https://www.facebook.com/business/help/686259348512056) | 24-dic-2026 | |
| MW-82 | foto | a_mano | Whole product, other angles, detail, and use | recomendada | todos | cuando:canal_catalogo_de_meta | It's best to show the complete product, from several sides, up close, and in use | oficial | confirmada_en_la_fuente | [fotos de producto](https://www.facebook.com/business/help/686259348512056) | 24-dic-2026 | |
| MW-83 | foto | max_cantidad | 10 | obligatoria | todos | cuando:canal_whatsapp_business | Up to 10 between photos and videos: each video takes the place of a photo | oficial | confirmada_en_la_fuente | [cargar un ítem en WhatsApp](https://faq.whatsapp.com/833697274483076/) | 24-dic-2026 | |
| MW-84 | foto | foto_min_px | 1024x1024 | recomendada | todos | cuando:canal_whatsapp_business | We didn't find a size for WhatsApp: we use the one recommended for the Meta catalog | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| MW-85 | foto | a_mano | Without text on it and faithful to the product | recomendada | todos | cuando:canal_whatsapp_business | The same photo from the Meta catalog works for WhatsApp | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| MW-86 | video | max_cantidad | 20 | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | The spreadsheet accepts up to 20 videos per product | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-87 | video | a_mano | Up to 200 MB each | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | Each video in the spreadsheet is up to 200 MB | oficial | confirmada_en_la_fuente | [campos, documentación técnica](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/catalog/fields) | 24-dic-2026 | |
| MW-88 | video | a_mano | Direct download link | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | The link downloads the file. A YouTube one doesn't work | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-89 | video | a_mano | Aspect ratio 4:5 | recomendada | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | A video a little taller than it is wide is recommended | oficial | confirmada_en_la_fuente | [campos, documentación técnica](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/catalog/fields) | 24-dic-2026 | |
| MW-90 | video | a_mano | Up to 100 MB and from 500 x 500 | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_pega | Uploaded by hand, the video has a different size cap | oficial | confirmada_en_la_fuente | [carga a mano](https://www.facebook.com/business/help/1670875312991238) | 24-dic-2026 | |
| MW-91 | video | a_mano | Up to 50 MB | obligatoria | todos | cuando:canal_whatsapp_business | In the app, each video is up to 50 MB | oficial | confirmada_en_la_fuente | [cargar un ítem en WhatsApp](https://faq.whatsapp.com/833697274483076/) | 24-dic-2026 | |
| MW-92 | foto | aviso_ia | pantalla:aviso de contenido hecho con IA, solo en publicaciones, reels e historias | obligatoria | todos | cuando:foto_hecha_con_ia | If the photo or video looks real and is shared there, it's disclosed. Without the disclosure, Meta stops recommending it | oficial | confirmada_en_la_fuente | [transparencia de IA](https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/) | 24-dic-2026 | |
| MW-93 | foto | a_mano | Disclose it if the change was important and looks real | obligatoria | todos | cuando:foto_retocada_con_ia | It applies to posts, reels, and stories. Blurring the background, correcting color, or using filters isn't disclosed | oficial | confirmada_en_la_fuente | [transparencia de IA](https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/) | 24-dic-2026 | |
| MW-94 | foto | aviso_ia | no_publicado | no_corresponde | todos | cuando:canal_catalogo_de_meta | We didn't find a rule on photos made with AI inside the catalog. What applies is that the photo be faithful to the product | no_publicado | confirmada_en_la_fuente | [fotos de producto](https://www.facebook.com/business/help/686259348512056) | 24-dic-2026 | |
| MW-95 | todos_los_textos | aviso_ia | no_publicado | no_corresponde | todos | cuando:texto_hecho_con_ia | We didn't find that Meta prohibits texts made with AI or that it asks you to disclose them | no_publicado | sin_confirmar | [descripciones](https://www.facebook.com/business/help/2302017289821154) | 24-dic-2026 | |
| MW-96 | cuenta | a_mano | AI label on the profile | obligatoria | todos | todos | An account that shows a person created with AI has the label on its profile | oficial | confirmada_en_la_fuente | [transparencia de IA](https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/) | 24-dic-2026 | |
| MW-97 | planilla | a_mano | CSV, TSV, XLSX, Google Sheets, or XML | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | The spreadsheet goes in one of these formats | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-98 | planilla | a_mano | Up to 100 MB per upload; 4 GB if it's scheduled | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | The size cap depends on whether you upload it or Meta reads it on its own | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-99 | planilla | a_mano | The names in row 1 aren't touched | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | The columns keep their English names, just as they come in the template | oficial | confirmada_en_la_fuente | [plantilla](https://www.facebook.com/business/help/1898524300466211) | 24-dic-2026 | |
| MW-100 | planilla | a_mano | A single currency per file | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | Currencies aren't mixed in the same spreadsheet | oficial | confirmada_en_la_fuente | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| MW-101 | planilla | a_mano | If the fact is missing, the column doesn't go in | obligatoria | todos | cuando:canal_catalogo_de_meta + cuando:se_importa | An optional fact that isn't known is left out; it isn't made up | oficial | confirmada_en_la_fuente | [campos, documentación técnica](https://developers.facebook.com/documentation/ads-commerce/commerce-platform/catalog/fields) | 24-dic-2026 | |
| MW-102 | planilla | a_mano | Price and stock up to date, once a day or more | recomendada | todos | cuando:canal_catalogo_de_meta | Updating price and stock at least once a day is recommended | oficial | confirmada_en_la_fuente | [calidad del catálogo](https://www.facebook.com/business/help/2086567618225367) | 24-dic-2026 | |
| MW-103 | categoria | a_mano | Nothing to download | obligatoria | todos | todos | Digital files, like PDFs, music, or games, aren't sold | oficial | confirmada_en_la_fuente | [productos digitales](https://www.facebook.com/policies_center/commerce/subscriptions_and_digital_products) | 24-dic-2026 | |
| MW-104 | categoria | a_mano | No STL files either | recomendada | todos | todos | The rule doesn't mention STLs. We understand they're covered: sell the printed piece, not the file | criterio_nuestro | no_corresponde | [productos digitales](https://www.facebook.com/policies_center/commerce/subscriptions_and_digital_products) | 24-dic-2026 | |
| MW-105 | categoria | a_mano | No weapons, weapon parts, or accessories | obligatoria | todos | todos | It includes grips, magazines, sights, airsoft, knives, and swords | oficial | confirmada_en_la_fuente | [armas](https://www.facebook.com/policies_center/commerce/weapons_ammunition_and_explosives) | 24-dic-2026 | |
| MW-106 | categoria | a_mano | Nothing for tobacco or drugs, and no medical products | obligatoria | todos | todos | Accessories for tobacco or drugs and medical products aren't sold | oficial | confirmada_en_la_fuente | [políticas de comercio](https://www.facebook.com/policies_center/commerce/) | 24-dic-2026 | |
| MW-107 | categoria | a_mano | No airbags, catalytic converters, or emissions defeat devices | obligatoria | todos | todos | They're the auto parts the policy prohibits | oficial | confirmada_en_la_fuente | [autopartes](https://www.facebook.com/policies_center/commerce/vehicle_parts) | 24-dic-2026 | |
| MW-108 | marca | a_mano | No replicas, imitations, or false links with a brand | obligatoria | todos | todos | Nothing is sold that imitates a brand or makes people believe there's a relationship with it | oficial | confirmada_en_la_fuente | [derechos de terceros](https://www.facebook.com/policies_center/commerce/third_party_infringement) | 24-dic-2026 | |
| MW-109 | categoria | a_mano | Services don't go in this catalog | obligatoria | todos | cuando:canal_catalogo_de_meta | Printing to order is a service: it goes in the WhatsApp Business app or as appointments | oficial | confirmada_en_la_fuente | [políticas de comercio](https://www.facebook.com/policies_center/commerce/) | 24-dic-2026 | |
**Two cases in which Meta adds the AI disclosure on its own:** when the file already has the [technical AI tag](https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/) and when the image goes in an [ad](https://about.fb.com/news/2025/02/gen-ai-transparency-metas-ads-products/). Ads about politics and social issues have separate rules.

## 3. How it ranks results

**What Meta says**
- Complete and exact data [improves the ads](https://www.facebook.com/business/help/2086567618225367) and the presence in AI-assisted shopping.
- It recommends a single catalog, with the variants grouped and the most specific category (same page).
- [Instagram's search](https://transparency.meta.com/features/explaining-ranking/ig-search/) looks at the words searched, the type of content, and what that person interacts with. For accounts, it compares the search with the username and the profile name.

**What isn't known**
- How products are ordered inside the shop, or between one seller and another. We didn't find it in [Meta's explanations](https://transparency.meta.com/features/explaining-ranking/).
- How the WhatsApp catalog orders products.

**What text and photos improve, and what they don't** (this is our reading)
- **Yes:** title, description, material, category, and photos. On Instagram, saying what you sell in the profile name.
- **No:** the price, the account's age and trust, and who the buyer interacts with.

None of this guarantees sales or a place in the list.

## 4. How to export and upload products

We read the help in English and without going into an account. That's why we don't give the exact name of each button: on your screen it may be different.

### Getting out what you already have
- We didn't find a way to download the Meta catalog to a spreadsheet from the screen.
- If your products are already in your own store, get them from there: the steps are in that store's file.
- If they're only on WhatsApp or Meta, copy each product's text, paste it to the AI, and add the photos.

### Uploading to WhatsApp Business
1. Open the catalog in the WhatsApp Business app and add a product.
2. Upload the photos.
3. Paste the name and choose the country of origin.
4. If you like, fill in price, sale, description, link, and code. They're optional.
5. Save. WhatsApp [reviews each product](https://faq.whatsapp.com/833697274483076/) before showing it.
6. Share it: each product and the entire catalog have [their own link](https://faq.whatsapp.com/487917009931629/) to send by chat, status, or email.

We didn't find a way to upload many products together inside the app. If you already have a Meta catalog, it [can be connected](https://faq.whatsapp.com/405903568419894).

### Uploading to the Meta catalog with a spreadsheet
1. Go into Commerce Manager with your business account and open or create the catalog.
2. Download [the template](https://www.facebook.com/business/help/1898524300466211) and save an untouched copy.
3. Give the template to the AI. It fills in the rows and leaves row 1 as it is (MW-99).
4. Upload the spreadsheet yourself, to the same catalog.
5. If an error appears, copy the message and paste it to the AI.

In the spreadsheet, photos and videos go as links (MW-78). If your photos aren't on the internet, it's better to upload by hand.

Meta can also reread on its own a spreadsheet that's on the internet, every hour, day, or week. If it's a Google Sheet, it reads the first tab and the link has to be open. Anyone who has that link can see it: don't put in customers' details or costs.

### Other ways
- **By hand:** product by product, with photo, title, description, and price (MW-06).
- **With your store connected:** Shopify, WooCommerce, and Wix are on [Meta's list](https://www.facebook.com/business/help/365831587397584). Tiendanube isn't on it.
- **With Meta's official connector for AI:** it's [optional](https://developers.facebook.com/documentation/mcp). Here we use it only to [see the products](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-tools-catalog-creation-and-management), with read permission. Meta doesn't publish which countries it works in, and the permission can be removed whenever you want.

### Before changing something that's already uploaded
- If you change the title, the description, or the photos, the product [goes back under review](https://www.facebook.com/business/help/2086567618225367). That doesn't happen with price and stock.
- Don't change the own code of an uploaded product (MW-27).

**The AI doesn't go into your Facebook, your Instagram, or your WhatsApp.** [Meta's terms](https://www.facebook.com/legal/terms) prohibit going in with automated programs without permission, even with your own session. It doesn't ask you for the password either: you do the uploading.

## 5. Order of the fields on the screen

We couldn't see the screens. The order is the one we use to deliver the fields to you, and it may not be the one on yours. From `foto_3` onward they go in the same place as `foto_2`.

### Channel whatsapp_business

| orden | campo | en_la_pantalla | en_la_planilla | accion | sale_de |
|---|---|---|---|---|---|
| 1 | foto_1 | sin_confirmar | no_tiene | subir | lista |
| 2 | foto_2 | sin_confirmar | no_tiene | subir | lista |
| 3 | video | sin_confirmar | no_tiene | subir | lista |
| 4 | titulo | sin_confirmar | no_tiene | pegar | lista |
| 5 | pais_de_origen | sin_confirmar | no_tiene | elegir | lista |
| 6 | precio | sin_confirmar | no_tiene | pegar | lista |
| 7 | precio_oferta | sin_confirmar | no_tiene | pegar | lista |
| 8 | descripcion | sin_confirmar | no_tiene | pegar | lista |
| 9 | link_producto | sin_confirmar | no_tiene | pegar | lista |
| 10 | codigo_propio | sin_confirmar | no_tiene | pegar | lista |
| 11 | variantes | sin_confirmar | no_tiene | elegir | lista |

- **`variantes`** stays in the listing so it can be checked: it isn't uploaded. Colors and sizes go in `descripcion` (`MW-31`).

### Channel catalogo_de_meta

| orden | campo | en_la_pantalla | en_la_planilla | accion | sale_de |
|---|---|---|---|---|---|
| 1 | codigo_propio | sin_confirmar | id | pegar | lista |
| 2 | titulo | sin_confirmar | title | pegar | lista |
| 3 | descripcion | sin_confirmar | description | pegar | lista |
| 4 | disponibilidad | sin_confirmar | availability | elegir | lista |
| 5 | condicion | sin_confirmar | condition | elegir | lista |
| 6 | precio | sin_confirmar | price | pegar | lista |
| 7 | link_producto | sin_confirmar | link | pegar | lista |
| 8 | foto_1 | sin_confirmar | image_link | subir | lista |
| 9 | marca | sin_confirmar | brand | pegar | lista |
| 10 | foto_2 | sin_confirmar | additional_image_link | subir | lista |
| 11 | video | sin_confirmar | video[0].url | subir | lista |
| 12 | codigo_de_barras | sin_confirmar | gtin | pegar | lista |
| 13 | codigo_fabricante | sin_confirmar | mpn | pegar | lista |
| 14 | motivo_sin_codigo | sin_confirmar | identifier_exists | elegir | lista |
| 15 | categoria | sin_confirmar | google_product_category | elegir | lista |
| 16 | categoria_propia | sin_confirmar | product_type | pegar | categoria |
| 17 | grupo_de_variantes | sin_confirmar | item_group_id | pegar | codigo_propio |
| 18 | color | sin_confirmar | color | pegar | lista |
| 19 | material | sin_confirmar | material | pegar | lista |
| 20 | talle | sin_confirmar | size | pegar | variantes |
| 21 | estampado | sin_confirmar | pattern | pegar | variantes |
| 22 | otras_opciones | sin_confirmar | additional_variant_attribute | pegar | variantes |
| 23 | genero | sin_confirmar | gender | elegir | lista |
| 24 | edad | sin_confirmar | age_group | elegir | lista |
| 25 | precio_oferta | sin_confirmar | sale_price | pegar | lista |
| 26 | fechas_de_oferta | sin_confirmar | sale_price_effective_date | pegar | otro_fechas_de_oferta |
| 27 | stock | sin_confirmar | quantity_to_sell_on_facebook | pegar | lista |
| 28 | paquete_peso | sin_confirmar | shipping_weight | pegar | lista |
| 29 | visibilidad | sin_confirmar | status | elegir | lista |
| 30 | variantes | sin_confirmar | id, color, size, image_link | elegir | lista |

- **New keys on this platform:** `grupo_de_variantes`, `categoria_propia`, `talle`, `estampado`, `otras_opciones`, and `fechas_de_oferta`.
- **`grupo_de_variantes`** is the product's `codigo_propio`. Each variant goes in its row (`MW-30`) and uses its own in `id`, the one in the `variantes` table. Without variants, `item_group_id` doesn't go in.
- **`identifier_exists`** is left out if the brand is filled in (MW-37).
- **`condicion`:** `nuevo` is `new`, `reacondicionado` is `refurbished`, and `usado` is `used`.
- **`disponibilidad`:** `en_stock` is `in stock`. For `a_pedido`, see MW-61.
- **`talle` and `estampado`** come from the `variantes` table. If there's only one, from `otro_talle` and `otro_estampado`.
- **The product's measurements go in the description.** `size` is for the clothing size.
- **`additional_image_link`** carries all the extra photos in one cell, separated by commas. The other videos go in `video[1].url`, `video[2].url`, and so on.
- **For the category,** use `google_product_category` or `fb_product_category`.
- **Columns we don't use:** `rich_text_description`, because it isn't shown in ads, and the internal labels `internal_label` and `custom_label_0` to `custom_label_4`, because the buyer doesn't see them.

## 6. What we couldn't verify

- **The maximum length of the name and description on WhatsApp Business.** If your screen shows a number, that one counts.
- **Whether the Meta catalog lets you save a product without a link,** with a spreadsheet or by hand, and whether it accepts a WhatsApp link instead.
- **Which countries** the WhatsApp catalog, the ads catalog, and Meta's connector for AI work in.
- **The WhatsApp steps on a phone.** We read the ones for WhatsApp Web.
- **The names of the buttons in Spanish,** the AI disclosure one included, and the order of the fields in both channels.
- **Whether Meta rejects a product for not following its guides** on titles, descriptions, and photos. We noted them as required to be on the safe side.
- **Which availability fits items made to order.**
- **How the WhatsApp app handles variants,** and what photo size it asks for.
- **Whether WhatsApp's product cap** (MW-05) also applies when a Meta catalog is connected.
- **What the buyer sees when a product is in `archived`.**
- **Whether you have to disclose that a photo in the catalog was made with AI.** The rule we found talks about posts, reels, and stories.
- **How Meta orders products** inside a shop.

**The rules for the WhatsApp Business app and the ones for the AI disclosure (`MW-92`, `MW-93`, and `MW-96`) were read only once,** on 24-dic-2026. When we tried to verify them with a program, the pages came without the text.

Rereading Meta's help may take a person: for some programs the page comes without the text.
