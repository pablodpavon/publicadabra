# Countries

It says which platforms to offer in each country, in what currency, and which form of address the listing uses. It has no rules or limits: those are in `paginas/` and `temas/`.

The country that counts is the one where they sell. Where they ship from is noted separately, in `pais_de_despacho`.

## 1. Table

The keys are the ones in `plantillas/ficha_producto.md`, section 2.

| Country | `pais_de_venta` | `trato` | Currency | File to download |
|---|---|---|---|---|
| Argentina | `argentina` | `vos` | ARS | `para_tu_ia/argentina.md` |
| Mexico | `mexico` | `tu` | MXN | `para_tu_ia/mexico.md` |
| Chile | `chile` | `tu` | CLP | `para_tu_ia/completo.md` |
| Colombia | `colombia` | `tu` | COP | `para_tu_ia/completo.md` |
| Peru | `peru` | `tu` | PEN | `para_tu_ia/completo.md` |
| Uruguay | `uruguay` | `vos` | UYU | `para_tu_ia/completo.md` |

If that file is too long for the AI, there's a shorter one per selling platform: `para_tu_ia/solo_`, the platform's key, and `.md`. The keys are in section 2.

The currency is the one to suggest. If the person sells in another, go by what they say. How to write the price is in each platform's file.

## 2. Which platforms to offer

| Platform | Key | Argentina | Mexico | Chile | Colombia | Peru | Uruguay |
|---|---|---|---|---|---|---|---|
| Mercado Libre | `mercadolibre` | yes | yes | yes | yes | yes | yes |
| Tiendanube | `tiendanube` | yes | yes | yes | yes | no | no |
| Shopify | `shopify` | yes | yes | yes | yes | yes | yes |
| WooCommerce | `woocommerce` | yes | yes | yes | yes | yes | yes |
| Google, free listings | `google` | yes | yes | yes | yes | yes | yes |
| Meta catalog and WhatsApp Business | `meta_whatsapp` | yes | yes | yes | yes | yes | yes |
| Facebook Marketplace | `facebook_marketplace` | yes | yes | yes | yes | yes | yes |
| Amazon Mexico | `amazon_mexico` | no | yes | no | no | no | no |

Each key is the name of its file: `mercadolibre` is in `paginas/mercadolibre.md`. If this table and section 1 of that file don't match, the file wins.

Offer first the ones the person already uses. Who each one suits is in section 1 of its file.

## 3. What to warn about

The sentences for the person are in `preguntas.md`, step 1.

| When | What to do |
|---|---|
| They sell in Chile, Colombia, Peru, or Uruguay | Warn that there's less verified information: what we have on photos, clips, and toys was read mostly for Argentina |
| They choose Facebook Marketplace | Always warn about what can happen if they sell as a business. The details are in `paginas/facebook_marketplace.md` |
| They choose Google in Peru or Uruguay | Before offering it, read in `paginas/google.md` where the listings appear in those two countries, and tell them |
| They choose the Meta catalog or WhatsApp Business | Ask which channel they use, in a question separate from the list of platforms. Using WhatsApp Business doesn't mean they don't use Facebook Marketplace, which is a different platform: if it isn't clear, ask. Of these six countries, the Instagram and Facebook shop is offered only in Mexico. The details are in `paginas/meta_whatsapp.md` |
| They sell in more than one country | Start with one: the sheet holds a single country of sale. Then copy the file and review the country, the platforms, and the price |
| A warranty is going to be written | The legal minimum changes with the country. If the person offers less, or gives none, use the text in `temas/garantia.md` |
| They sell in a country that isn't in the table | Say that there are no rules on file for that country and offer a general text |
| They name a platform that isn't in the table | Say that we don't know its limits and offer a general text |

## 4. The listing's form of address

- **With `vos`:** Argentina and Uruguay. "¿Qué precio le ponés?", "Decime", "Elegí".
- **With `tu`:** Mexico, Chile, Colombia, and Peru. "¿Qué precio le pones?", "Dime", "Elige".
- **If the person asks for another form of address,** use the one they ask for.
- **The form of address applies to everything the buyer reads.** Questions, warnings, and the delivery are for the person and go in English.
- **Don't mix** the two forms in the same listing.
- **The product's words are the ones its customers use.** The same object has a different name depending on the country: ask what people call it and write it in `como_lo_llaman`. Don't guess.
