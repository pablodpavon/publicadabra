# Facebook Marketplace

## 1. Countries and who it suits

- prefijo: FM
- paises: argentina, mexico, chile, colombia, peru, uruguay
- canales: no_tiene

It's for selling nearby and arranging things by chat. It doesn't ask for a website or a spreadsheet. The six countries are on the [availability list](https://www.facebook.com/help/1968285150185577/), read on the official page on 24-dic-2026.

**The first thing the AI tells the person, always:** Meta designed Marketplace for private individuals. If a business publishes, it can block it or remove its listings (`FM-46`). That's why it works best as one more channel, never the only one: this last part is our own advice.

- **The explicit prohibition** for businesses is written for the European Economic Area, the Philippines, and India. It doesn't mention Latin America ([commerce policies](https://www.facebook.com/policies_center/commerce/), read on 24-dic-2026).
- **Who can get in:** adults with an active Facebook account (`FM-47`).
- **What isn't sold here,** even if it can be on another platform: files to download, weapons and their accessories, imitations, services, and health products (`FM-41` to `FM-45`). Check this before writing anything.

## 2. Rule table

| id | campo | tipo | valor | exigencia | pais | alcance | regla | nivel | rotulo | fuente | leido | rige_desde |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FM-01 | titulo | completar | si | obligatoria | todos | todos | The help asks you to fill in the details and doesn't give the list; we take the title as required | criterio_nuestro | no_corresponde | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |
| FM-02 | titulo | max_caracteres | 65 | recomendada | todos | todos | A title of up to 65 characters is best; the idea comes from the Meta catalog's titles | criterio_nuestro | no_corresponde | [títulos del catálogo](https://www.facebook.com/business/help/2104231189874655) | 24-dic-2026 | |
| FM-03 | titulo | max_caracteres | no_publicado | no_corresponde | todos | todos | The help doesn't publish a maximum title length, and the numbers on other sites don't match | no_publicado | la_abre_una_persona | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |
| FM-04 | titulo | a_mano | What it is, material or size, and use, in the buyer's words | recomendada | todos | todos | Meta compares the product's words with what people search for; how to build the title is our own advice | criterio_nuestro | no_corresponde | [orden de Marketplace](https://transparency.meta.com/features/explaining-ranking/fb-marketplace/) | 24-dic-2026 | |
| FM-05 | titulo | texto_prohibido | `clase:mayusculas` | recomendada | todos | todos | The title isn't all in capital letters | criterio_nuestro | no_corresponde | [títulos del catálogo](https://www.facebook.com/business/help/2104231189874655) | 24-dic-2026 | |
| FM-06 | titulo | a_mano | No filler words or other people's brands | recomendada | todos | todos | The title has no filler and doesn't name other people's brands | criterio_nuestro | no_corresponde | [títulos del catálogo](https://www.facebook.com/business/help/2104231189874655) | 24-dic-2026 | |
| FM-07 | precio | completar | si | obligatoria | todos | todos | The help asks you to fill in the details and doesn't give the list; we take the price as required | criterio_nuestro | no_corresponde | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |
| FM-08 | precio | formato_de_dato | numero | recomendada | todos | todos | The price goes in digits, without words like "consultar" (ask) | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| FM-09 | precio | a_mano | The real price, never 0 or 1 to attract attention | recomendada | todos | todos | Put what's going to be charged; the help says that with 0 the listing appears as free | criterio_nuestro | no_corresponde | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |
| FM-10 | categoria | completar | si | obligatoria | todos | todos | The help asks you to fill in the details and doesn't give the list; we take the category as required | criterio_nuestro | no_corresponde | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |
| FM-11 | categoria | a_mano | The most specific one the screen offers | recomendada | todos | todos | Meta uses the category to find similar products; choosing the most specific one is our own advice | criterio_nuestro | no_corresponde | [orden de Marketplace](https://transparency.meta.com/features/explaining-ranking/fb-marketplace/) | 24-dic-2026 | |
| FM-12 | condicion | completar | si | obligatoria | todos | todos | The help asks you to fill in the details and doesn't give the list; we take the condition as required | criterio_nuestro | no_corresponde | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |
| FM-13 | condicion | a_mano | New, if it was just made | recomendada | todos | cuando:lo_fabrico | Meta uses the condition to find similar products; a piece that was just made goes as new | criterio_nuestro | no_corresponde | [orden de Marketplace](https://transparency.meta.com/features/explaining-ranking/fb-marketplace/) | 24-dic-2026 | |
| FM-14 | descripcion | completar | si | recomendada | todos | todos | The help recommends a detailed description | oficial | confirmada_en_la_fuente | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |
| FM-15 | descripcion | min_caracteres | 300 | recomendada | todos | todos | It's best to reach 300 characters so the facts in FM-18 fit | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| FM-16 | descripcion | max_caracteres | 1000 | recomendada | todos | todos | It's best not to go over 1000 characters | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| FM-17 | descripcion | max_caracteres | no_publicado | no_corresponde | todos | todos | The help doesn't publish a maximum length for the description | no_publicado | la_abre_una_persona | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |
| FM-18 | descripcion | a_mano | Measurements, material, color, quantity, days to make it, and how it's delivered | recomendada | todos | todos | The description answers what the buyer would ask by chat, only with true facts | criterio_nuestro | no_corresponde | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |
| FM-19 | ubicacion | completar | si | obligatoria | todos | todos | The help asks you to fill in the details and doesn't give the list; we take the location as required | criterio_nuestro | no_corresponde | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |
| FM-20 | ubicacion | a_mano | City or neighborhood, never the exact address | recomendada | todos | todos | Meta uses the distance to the buyer; not giving the address is our own advice | criterio_nuestro | no_corresponde | [orden de Marketplace](https://transparency.meta.com/features/explaining-ranking/fb-marketplace/) | 24-dic-2026 | |
| FM-21 | stock | a_mano | Quantity only if there are identical units ready | recomendada | todos | todos | With 10 units or fewer, the listing shows how many are left; when to enter it is our own advice | criterio_nuestro | no_corresponde | [editar una publicación](https://www.facebook.com/help/514314075439323/) | 24-dic-2026 | |
| FM-22 | codigo_de_barras | completar | no_publicado | no_corresponde | todos | todos | The selling guide doesn't ask for a barcode | no_publicado | confirmada_en_la_fuente | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |
| FM-23 | caracteristicas | a_mano | no_publicado | no_corresponde | todos | todos | We didn't find which extra details each category asks for | no_publicado | la_abre_una_persona | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |
| FM-24 | variantes | a_mano | no_publicado | no_corresponde | todos | cuando:tiene_variantes | We didn't find how a product's colors or sizes are entered | no_publicado | la_abre_una_persona | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |
| FM-25 | variantes | a_mano | One listing per product, with colors and sizes in the description | recomendada | todos | cuando:tiene_variantes | Since we don't know whether there are variants on the screen, colors and sizes are told in the text | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| FM-26 | foto_1 | completar | si | obligatoria | todos | todos | Adding photos is a step in the selling guide | oficial | confirmada_en_la_fuente | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |
| FM-27 | foto | max_cantidad | 10 | obligatoria | todos | todos | Maximum number of photos the item for sale screen lets you upload, counting the main one | sin_confirmar | la_abre_una_persona | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |
| FM-28 | foto | min_cantidad | 4 | recomendada | todos | todos | It's best to upload at least 4 photos, as Meta recommends for its catalog | criterio_nuestro | no_corresponde | [fotos de producto](https://www.facebook.com/business/help/686259348512056) | 24-dic-2026 | |
| FM-29 | foto | a_mano | Several, clear, and taken by the person | recomendada | todos | todos | The help recommends your own photos and not ones downloaded from a company's website | oficial | confirmada_en_la_fuente | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |
| FM-30 | foto | foto_min_px | no_publicado | no_corresponde | todos | todos | The help doesn't publish a photo size | no_publicado | confirmada_en_la_fuente | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |
| FM-31 | foto | foto_min_px | 1024x1024 | recomendada | todos | todos | A photo of 1024 by 1024 or more is best, the size for the Meta catalog | criterio_nuestro | no_corresponde | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| FM-32 | foto | foto_proporcion | 1:1 | recomendada | todos | todos | A square photo is best: that's how Facebook and Instagram shops show it | criterio_nuestro | no_corresponde | [fotos de producto](https://www.facebook.com/business/help/686259348512056) | 24-dic-2026 | |
| FM-33 | foto | foto_max_mb | <8 | recomendada | todos | todos | It's best under 8 MB; Marketplace's help doesn't publish a cap | criterio_nuestro | no_corresponde | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| FM-34 | foto | foto_formatos | `jpg` | recomendada | todos | todos | JPG is best; Marketplace's help doesn't publish which formats it accepts | criterio_nuestro | no_corresponde | [campos del catálogo](https://www.facebook.com/business/help/120325381656392) | 24-dic-2026 | |
| FM-35 | foto | a_mano | Without text written on it | recomendada | todos | todos | Marketplace says nothing about background, text, or logos; the Meta catalog asks for photos without text on them | criterio_nuestro | no_corresponde | [fotos de producto](https://www.facebook.com/business/help/686259348512056) | 24-dic-2026 | |
| FM-36 | video | a_mano | no_publicado | no_corresponde | todos | todos | We didn't find in the help whether it accepts video or with what limits | no_publicado | la_abre_una_persona | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |
| FM-37 | foto | a_mano | Only as a photo in a setting; the product is shown with real photos | recomendada | todos | cuando:foto_hecha_con_ia | A photo made with AI isn't used to show what the product is like | criterio_nuestro | no_corresponde | [transparencia de IA](https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/) | 24-dic-2026 | |
| FM-38 | foto | aviso_ia | campo:descripcion=La foto de ambiente está hecha con IA | recomendada | todos | cuando:foto_hecha_con_ia | Meta requires a disclosure on posts if something looks real and an AI made it; it doesn't mention Marketplace, and disclosing it in the description is our own advice | criterio_nuestro | no_corresponde | [transparencia de IA](https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/) | 24-dic-2026 | |
| FM-39 | foto | a_mano | Disclose it in the description if the retouching changed something important | recomendada | todos | cuando:foto_retocada_con_ia | Meta's general rule doesn't ask for a disclosure for minor retouching, like color or blurring the background | criterio_nuestro | no_corresponde | [transparencia de IA](https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/) | 24-dic-2026 | |
| FM-40 | foto | aviso_ia | no_publicado | no_corresponde | todos | cuando:foto_hecha_con_ia | We don't know whether the Marketplace screen has an option to disclose that a photo is AI | no_publicado | la_abre_una_persona | [transparencia de IA](https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/) | 24-dic-2026 | |
| FM-41 | nombre | freno | contiene `STL`, `PDF`, `archivo digital`, `descargable` | obligatoria | todos | todos | Files to download aren't sold. Meta names PDFs, music, and games; that an STL falls under that is our reading | oficial | confirmada_en_la_fuente | [productos digitales](https://www.facebook.com/policies_center/commerce/subscriptions_and_digital_products) | 24-dic-2026 | |
| FM-42 | marcas_o_personajes | freno | contiene `ajeno` salvo permiso_de_la_marca | obligatoria | todos | todos | Counterfeits, imitations, and anything that suggests a link with a brand aren't sold. That this covers a character is our reading | oficial | confirmada_en_la_fuente | [derechos de terceros](https://www.facebook.com/policies_center/commerce/third_party_infringement) | 24-dic-2026 | |
| FM-43 | categoria | a_mano | No weapon, weapon part or accessory, airsoft, or knife | obligatoria | todos | todos | Weapons, their parts and accessories, airsoft, and knives are prohibited | oficial | confirmada_en_la_fuente | [armas](https://www.facebook.com/policies_center/commerce/weapons_ammunition_and_explosives) | 24-dic-2026 | |
| FM-44 | categoria | a_mano | No services, not even 3D printing to order | obligatoria | todos | todos | A service doesn't go as an item; it's only offered in the jobs section | oficial | confirmada_en_la_fuente | [qué no se puede vender](https://www.facebook.com/help/130910837313345/) | 24-dic-2026 | |
| FM-45 | categoria | a_mano | No medical or health products | obligatoria | todos | todos | Medical and health products are prohibited | oficial | confirmada_en_la_fuente | [políticas de comercio](https://www.facebook.com/policies_center/commerce/) | 24-dic-2026 | |
| FM-46 | cuenta | a_mano | Warn that it's for private individuals and that a business can lose listings | recomendada | todos | todos | Meta defines Marketplace as being for private individuals; it can block a business or remove its listings | oficial | confirmada_en_la_fuente | [disponibilidad](https://www.facebook.com/help/1968285150185577/) | 24-dic-2026 | |
| FM-47 | cuenta | a_mano | An adult with an active Facebook account | obligatoria | todos | todos | A new or unused account, or an additional profile, may not have access to Marketplace | oficial | confirmada_en_la_fuente | [disponibilidad](https://www.facebook.com/help/1968285150185577/) | 24-dic-2026 | |
| FM-48 | cuenta | a_mano | No program that goes in or collects data on its own | obligatoria | todos | todos | The terms prohibit automated access without permission, even with your own account | oficial | confirmada_en_la_fuente | [términos de Meta](https://www.facebook.com/legal/terms) | 24-dic-2026 | |
| FM-49 | planilla | a_mano | no_publicado | no_corresponde | todos | todos | We didn't find in the help a spreadsheet for a private individual to upload several products | no_publicado | confirmada_en_la_fuente | [vender algo](https://www.facebook.com/help/561376580709359/) | 24-dic-2026 | |

A title built this way, for a made-up product: `Soporte de auriculares para escritorio, PLA negro, 25 cm`.

We chose the words in `FM-41` so the check detects a file. If the product is a file and its name doesn't use them, stop it anyway.

## 3. How it ranks results

What follows comes from Meta's page on [how Marketplace ranks](https://transparency.meta.com/features/explaining-ranking/fb-marketplace/), dated 30-sep-2026 and read on the official page on 24-dic-2026. Meta gathers new and relevant listings, keeps about a thousand, and gives each one a score.

| What it looks at | What the page says | Can text and photos improve it? |
|---|---|---|
| Words | It compares what the person searched for or looked at with the product's words | Yes: title and description |
| Category and condition | It uses them to find similar products | Yes: choosing them well |
| Clicks | How many people open the listing | Yes: first photo, title, and a clear price |
| Photos | Whether people tap them and move from one to another | Yes: several useful ones |
| Reading | How far people scroll down the page | Yes: a description that answers questions |
| Messages, saves, and shares | They add up | Partly |
| Fraud, low quality, or something against the rules | The listing drops or disappears | Yes: don't do it |
| Newness | How recent it is | No |
| Distance | How close the buyer is | No |
| Price | It's one of the signals | No |

**What isn't known**

- How much each thing weighs: Meta doesn't publish it. Nobody can promise a place in the list.
- Whether deleting and publishing again helps. We didn't find that Meta says so, and the [terms](https://www.facebook.com/legal/terms) prohibit spam.
- Whether answering fast changes the order. What it does give is a [seller badge](https://www.facebook.com/help/1684084458520855/); there are also ones for sales and for ratings.

Also, the buyer can [sort the list](https://www.facebook.com/help/1889067784738765) by suggested, by distance, or by date.

## 4. How to export and upload products

**In short:** it's uploaded by hand, one listing at a time. The AI writes and the person pastes. The `forma_de_carga` is always `pegar`.

### Getting out what's already published

We didn't find a way to export your own listings. It's done by hand:

1. Open each of your listings.
2. Copy the title, the price, the category, the condition, and the description, and paste them to the AI.
3. Give it the original photos too, if you have them.
4. Save a copy of that text before changing anything.

### Uploading a product

The steps come from the help page [sell something](https://www.facebook.com/help/561376580709359/), read in English on the official page on 24-dic-2026. We give the button names in Spanish; they may be called something slightly different.

1. Go into Facebook with your account and open **Marketplace**.
2. Tap **Crear publicación** (create listing).
3. Choose **Artículo en venta** (item for sale).
4. Upload the photos in the order the AI gave you, with `foto_1` first.
5. Paste each text in its place and choose the category, the condition, and the location.
6. Tap **Siguiente** (next). If the button stays gray, something required is missing.
7. Review everything and tap **Publicar** (publish).
8. Note the date in the tracking sheet.

**If they reject a listing,** you can ask for a review up to 180 days later ([rejected listing](https://www.facebook.com/help/2193854224216494/), read on 24-dic-2026).

### Other routes, and why not

| Route | What happens |
|---|---|
| Programs or extensions that publish, renew, or read on their own | Don't use them. The terms prohibit automated access without permission (`FM-48`); that this covers these extensions is our reading |
| Giving your password to the AI or another program | Never. It isn't needed for this |
| Meta's [Seller App](https://about.fb.com/news/2026/07/introducing-seller-app-facebook-marketplace/), which uploads several together | As of 24-jul-2026, only for iPhone and in the United States |
| [AI help](https://about.fb.com/news/2026/03/facebook-marketplace-new-meta-ai-tools-make-selling-faster-and-easier/) inside Marketplace, like the draft from a photo | The note, from 12-mar-2026, doesn't say in which countries. If you see it, compare what it writes with your sheet before publishing |
| [Connection for partners](https://developers.facebook.com/docs/marketplace/partnerships) | It's for Meta's partner companies |
| [Meta's connector for AI](https://developers.facebook.com/documentation/mcp) | As of 15-dic-2026, its list covers catalog and ads. Marketplace isn't there |

## 5. Order of the fields on the screen

The help says that the photos go first and then the details. We couldn't see the order among the details: this is the one we use. If your screen shows another, follow the one on your screen.

| orden | campo | en_la_pantalla | en_la_planilla | accion | sale_de |
|---|---|---|---|---|---|
| 1 | foto_1 | sin_confirmar | no_tiene | subir | lista |
| 2 | foto_2 | sin_confirmar | no_tiene | subir | lista |
| 3 | titulo | sin_confirmar | no_tiene | pegar | lista |
| 4 | precio | sin_confirmar | no_tiene | pegar | lista |
| 5 | categoria | sin_confirmar | no_tiene | elegir | lista |
| 6 | condicion | sin_confirmar | no_tiene | elegir | lista |
| 7 | descripcion | sin_confirmar | no_tiene | pegar | lista |
| 8 | ubicacion | sin_confirmar | no_tiene | elegir | lista |
| 9 | stock | sin_confirmar | no_tiene | pegar | lista |
| 10 | variantes | sin_confirmar | no_tiene | elegir | lista |

- **`foto_2`** covers all the ones that follow: `foto_3`, `foto_4`.
- **`stock`** goes in only if there are identical units ready (`FM-21`).
- **Colors and sizes** go inside `descripcion` (`FM-25`). The `variantes` table stays in the listing so it can be checked: it isn't uploaded.

## 6. What we couldn't verify

We read Meta's help without going into any account. You only see this on the item for sale screen:

- **How many photos it lets you upload (`FM-27`).** While that row says `sin_confirmar`, its number is the lowest of the ones other sites give, which don't match each other. If your screen shows another, go by the one on your screen.
- **The maximum length of the title and the description** (`FM-03` and `FM-17`).
- **Which fields are required,** what they're called in Spanish, and what order they appear in.
- **Whether there are variants** and which extra details each category asks for (`FM-23` and `FM-24`).
- **Whether it accepts video** and with what limits (`FM-36`).
- **Whether there's an option to disclose that a photo is AI** (`FM-40`).

**Facebook's help pages were read only once,** on 24-dic-2026. When we tried to verify them with a program, they came without the text.

We didn't find this in the pages we read either:

- What photo dimensions, file size, and format it accepts (`FM-30`, `FM-33`, and `FM-34`).
- Whether there's a cap on listings per day. An outside site gives a number without saying where it comes from, and we don't use it.
- Whether Meta's AI help already works in Latin America.
- Whether publishing again improves the place in the list.
- Whether Meta treats a product that's made to order differently. We didn't look into it.
