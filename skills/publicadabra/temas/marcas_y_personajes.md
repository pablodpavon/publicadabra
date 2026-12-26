# Brands and characters

A character, a crest, or a logo has an owner. If it belongs to someone else and there's no written permission from them, the listing is stopped.

This isn't legal advice: it's what we read in each source, with its link and its date.

## 1. Rule table

The format is in `plantillas/formato_de_reglas.md`. What each platform prohibits is in its `paginas/` file, and section 4 says which rule to look at in each one.

| id | campo | tipo | valor | exigencia | pais | alcance | regla | nivel | rotulo | fuente | leido | rige_desde |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MP-01 | marcas_o_personajes | freno | contiene `ajeno` salvo permiso_de_la_marca | recomendada | todos | todos | With someone else's character, crest, or logo, the listing isn't put together without their written permission. Google requires that authorization (GG-121); stopping it on every platform is our own advice | criterio_nuestro | no_corresponde | [políticas de Google](https://support.google.com/merchants/answer/6149970?hl=en) | 24-dic-2026 | |
| MP-02 | marcas_o_personajes | a_mano | The permission comes from the owner of the character or brand, not from whoever modeled the file | obligatoria | todos | cuando:lo_fabrico | A Creative Commons license gives no permission over trademarks or patents. That this covers a character is our reading | oficial | confirmada_en_la_fuente | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/legalcode.en) | 24-dic-2026 | |
| MP-03 | todos_los_textos | palabra_con_prueba | `oficial`, `oficiales`, `réplica`, `réplicas`, `autorizado por`, `autorizada por`, `con licencia de` pide permiso_de_la_marca | recomendada | todos | todos | These words suggest a link with the brand, and they're used only with its owner's permission | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| MP-04 | todos_los_textos | palabra_con_prueba | `producto original`, `productos originales`, `100% original`, `100 % original`, `original de fábrica` pide prueba_guardada | recomendada | todos | cuando:lo_revendo | In a resale, you only say it's original if the person keeps the purchase receipt | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| MP-05 | foto | a_mano | No one else's logos or characters in view | recomendada | todos | cuando:lo_fabrico | If another brand's logo can be seen in the photo, it's best to take it again without it. On Mercado Libre and Google it's more than advice: ML-75 and GG-118 | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |

- **MP-03 and MP-04 in a resale.** Both facts are usually `no_aplica`, and then the word doesn't go in. If the person wants to use it and has something to back it up, note it: in `permiso_de_la_marca`, `si:` and the document that names them as a distributor; in `prueba_guardada`, `si:` and the purchase receipt.
- **For MP-01,** the AI doesn't say "the platform doesn't require it": it uses the text in section 3. It's the stop that `GG-121`, `SH-76`, and `AM-102` point to. If the platform has its own brand `freno`, like `FM-42`, mention both.
- **`réplica` and MP-03.** With permission, MP-03 lets it through. The rules of Google, the Meta catalog, and WhatsApp Business don't make that exception: it isn't used there, not even with permission (`GG-119`, `MW-108`). `TN-81`, from Pago Nube, doesn't make it clear.

## 2. What to note in the sheet

The questions are in `preguntas.md`, topic Brands. If the person only answers "I drew it", you still need to know whose character it is:
> Did you make it up, or is it from a series, a movie, a game, a club, or a company?

| Case | `marcas_o_personajes` | What happens |
|---|---|---|
| Nothing that belongs to others appears | `ninguno` | Go on |
| The person made it up and drew it | `propio:` and which one | Go on |
| The person drew it, but it's from a series, a movie, or a game | `ajeno:` and which one | Stop. Drawing it doesn't change whose it is |
| A club's crest, a company's logo | `ajeno:` and which one | Stop |
| It carries the name or an image of a movie, a series, or a game, even if there's no character | `ajeno:` and which one | Stop (`GG-121`) |
| A model with a license to sell, of a known character | `ajeno:` and which one | Stop (MP-02) |
| A copy of a brand's product or logo, or one made to look like it on purpose | `ajeno:` and which one | Stop |
| A customer orders pieces with their own logo | `ajeno:` and which one | That customer's written permission clears it |
| It's compatible with another brand and doesn't carry its logo | `ninguno` | Go on. Where and how that brand is named changes with the platform: section 4 |
| Resale of a branded product, bought from the manufacturer or a distributor | `ninguno` | Go on. The brand goes in `marca`. If they get paid through Pago Nube, in Argentina, something else is needed: see below |

The table is our own advice, except what MP-02 and the platform rules it names say.

- **Resale with Pago Nube, in Argentina.** Pago Nube is Tiendanube's payment method, and `TN-81` doesn't accept branded products without authorization, not even in a resale of originals. Asking about it is our own advice. The AI asks whether the person has that authorization. If they don't, it warns them before delivering.
- **The AI looks at the photos.** If it sees a character, a crest, or a logo that the sheet doesn't mention, it asks. It doesn't guess whose it is.
- **If the AI recognizes a character that already exists,** it says so, even if the person answers that they drew it.
- **What permission clears it:** a written one, from the owner of the brand or character, that allows selling that product. It's noted as `si:`, from whom, and from what day. Permission from whoever made the file doesn't work for this.

## 3. What the AI says

These texts are for the person, in English.

**When it's stopped:**
> This product shows (which one), which belongs to someone else. Without written permission from its owner, I won't put the listing together: some platforms prohibit it and can suspend your account. It isn't enough that the model's file may be sold. You can: a) ask the owner for permission; b) make your own version, without the character or the logo; c) go on with another product. Which do you prefer?

**What the AI doesn't do:**

- Change or remove the character's name, or write it with other letters, and publish the same thing.
- Take the brand out of the text and leave it in the photo.
- Write "inspirado en" (inspired by) to name someone else's brand.

**How to make clear that it isn't from the brand.** The check searches for words and doesn't understand a "no": "no es un producto oficial" (it isn't an official product) triggers it too. Write it like this, in the description: "Compatible con (marca), sin relación con esa marca." (Compatible with (brand), not affiliated with that brand.) It doesn't name your business because the Meta catalog recommends not putting it there (`MW-22`).

## 4. What each platform requires

The full rule, its link, and its date are in each platform's file. Where they require different things, the one for the platform where you publish counts.

| Platform | With something on the product that belongs to someone else | To say which other brand it works with |
|---|---|---|
| Mercado Libre | No replicas, and no brands that didn't make or authorize the product (`ML-98`). Photos without other people's logos, characters, or brands (`ML-75`). Clips only with your own or authorized material (`ML-92`) | "Para" (for) or "compatible con" (compatible with), in the title too (`ML-07`). Never "tipo" (type) or "símil" (similar to) (`ML-08`). A printed piece isn't joined to the original's product page (`ML-24`) |
| Tiendanube | Violating trademarks or copyright can cost you the account (`TN-80`). With Pago Nube, in Argentina, replicas, branded products without authorization (`TN-81`), and anything "inspired by" a brand that uses its name, logo, or photos (`TN-82`) aren't allowed either | No rule of its own in its file |
| Shopify | Nothing that infringes trademarks or copyright (`SH-76`) | No rule of its own in its file |
| WooCommerce | No rule of its own. Our reading: the country's law, the hosting, and the payment method count (section 1 of its file) | No rule of its own in its file |
| Google | No brands or logos identical or nearly identical to someone else's (`GG-118`). No replica, imitation, clone, or look-alike next to someone else's brand (`GG-119`). Characters, movies, and games, only with authorization (`GG-121`). Selling counterfeits can get the account suspended ([counterfeits](https://support.google.com/merchants/answer/6149993?hl=en), read on 24-dic-2026) | "Compatible con" (compatible with), making clear that it isn't from that brand (`GG-120`). The brand and the manufacturer's code are those of whoever made the product (`GG-75`) |
| Facebook Marketplace | It has its own stop: no counterfeits, no imitations, and nothing that suggests a link with a brand (`FM-42`) | Better not in the title (`FM-06`). In the description, with the sentence in section 3 |
| Meta catalog and WhatsApp Business | No replicas, imitations, or false links with a brand (`MW-108`) | No rule of its own in its file. With the sentence in section 3, so it doesn't suggest a link |
| Amazon Mexico | Without copying other people's trademarks, patents, designs, or works (`AM-102`) | "Compatible con" (compatible with) or "repuesto para" (replacement part for), before the brand, in the description and the bullets (`AM-35`). Never in the hidden terms (`AM-37`) or to compare yourself (`AM-22`) |

- **Where they come from.** They're `oficial`, except two groups: `ML-08`, `ML-28`, `ML-75`, and `ML-98` are `sin_confirmar`; `ML-24`, `FM-06`, and `WC-26` are our own advice.
- **Where there's no rule of its own,** use the sentence in section 3. That's our own advice. If the store sends the product to Google, Google's rules apply too.
- **What goes in `marca` if it isn't a resale.** Your business name on Tiendanube, Shopify, WooCommerce, Google, and the Meta catalog (`TN-18`, `SH-19`, `WC-26`, `GG-66`, `MW-34`). Your brand or "Genérica" on Mercado Libre (`ML-28`). The one on the product, or generic, on Amazon (`AM-47`). Google doesn't accept "genérico" (`GG-65`). Someone else's brand doesn't go on any of them: `ML-28`, `MW-34`, `AM-48`, and `GG-75` say so, and on the others it's our own advice.

## 5. What we couldn't verify

- **Mercado Libre:** its guide on [intellectual property](https://vendedores.mercadolibre.com.ar/aprender/nota/como-publicar-sin-infringir-propiedad-intelectual?guideKeyId=GE31) wasn't opened. `ML-08`, `ML-28`, `ML-75`, `ML-98`, and `ML-99`, the one about brand complaints, are `sin_confirmar`.
- **Naming another brand on Mercado Libre:** the page for `ML-98` wasn't opened. The exception it carries, for saying "compatible con", doesn't come from there: we took it from `ML-07`, read on Argentina's official page. We didn't verify it for the other countries.
- **The factory logo in a resale:** `ML-75` doesn't make clear whether it covers the logo the product already carries.
- **Patents and registered designs:** Amazon mentions them (`AM-102`), but the sheet doesn't ask about them and no `freno` detects them.
- **Fan art, parodies, and old characters:** we didn't look into what each country's law allows. They're treated as someone else's.
