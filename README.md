# Publicadabra

You give these instructions to your AI (ChatGPT, Claude, Gemini, Grok, or another) and it writes the listing for each product, for each platform where you sell: title, description, details, and which photos to take. You review, copy, paste, and publish.

It's for people who sell online in Latin America. **The AI talks to you in English and writes the listings in Spanish,** the way people speak in the country where you sell, because that's how they get published.

It's free, and you don't need to know how to program. It works if you make what you sell, for example with a 3D printer, and also if you resell.

**It's in testing.** We haven't tested it in the ChatGPT, Claude, or Gemini apps yet, and **this English version hasn't been tested with any AI.** [Further down](#whats-tested-and-what-isnt) is what we did test, with the Spanish version.

It's an independent project. None of the companies named here made it or endorses it.

## How to use it

Have the photos, measurements, and price of up to three products at hand. There are two ways to start. Try the first one first.

### Way 1: with the link

Open a new chat in your AI and paste this:

```
I want you to open this link and follow its instructions to put together the listings for my products: https://github.com/pablodpavon/publicadabra
```

If it asks you which country and which platforms you sell on, it's going well. If it says it can't open the link, or answers without having read it, use way 2.

### Way 2: with a file

1. Choose your file in this table and open it. You'll see a long text: you don't need to read it.

   | Where you sell | Your file |
   |---|---|
   | On several platforms in Argentina | [`argentina.md`](para_tu_ia/argentina.md) |
   | On several platforms in Mexico | [`mexico.md`](para_tu_ia/mexico.md) |
   | On several platforms in Chile, Colombia, Peru, or Uruguay | [`completo.md`](para_tu_ia/completo.md) |
   | On a single platform | The one for that platform, in the [list of platforms](#which-platforms-it-works-for) |

2. Download it: tap the three dots (**···**) at the top right and then **Download**. It's the same on a computer and on a phone.
3. Open a new chat in your AI, attach the file, and paste this:

```
I want you to follow the instructions in this file to put together the listings for my products.
```

**If the app rejects the file, or the AI says it arrived cut off,** use a shorter one:

- **The ones that start with `solo_`** have a single selling platform. They're about half the size of the one for your country.
- **The ones that start with `liviano_`** also have a single platform, and are about a quarter of the size of a `solo_`. Use them if the `solo_` doesn't fit either. They have the main part: if you sell someone else's design, something with a character, or a toy, the AI has to ask you for one more file, which is in the [`temas`](skills/publicadabra/temas) folder.

If you sell on several platforms, do one per chat. At the end, the AI gives you your products in a text to save. Paste it into the next chat, with the other platform's file, and you won't start from zero.

**To download everything together,** go to the [project's main page](https://github.com/pablodpavon/publicadabra), tap the green **Code** button, and then **Download ZIP**. Unzip what you downloaded: the files for your AI are in the `para_tu_ia` folder. Attach just one, not the ZIP.

### What happens next

The AI asks you where you sell and asks for your products. Then it gives you a numbered list with everything it's missing: answer briefly, by number. With that it delivers the listings, each field ready to copy.

An AI can make mistakes: read everything before you paste it. If your screen shows something different, go by your screen.

## An example

It's [a made-up example](ejemplos/salidas/P05_botella/P05_mercadolibre_mexico.md): a thermal bottle that someone resells in Mexico. The person handed over their store's spreadsheet and answered the questions. The texts are in Spanish, as they would be published.

**Before, in their store**

Title, 106 characters:

```
Botella térmica de acero inoxidable con doble pared y tapa de rosca Marca Ejemplo Andes color negro 750 ml
```

Description:

```
Botella térmica Marca Ejemplo, modelo Andes, de acero inoxidable con doble pared y tapa de rosca. Capacidad: 750 ml. Mide 26 cm de alto y 7.5 cm de diámetro. Color negro.
```

**After, for Mercado Libre Mexico**

Title, 59 characters. The limit we use is 60, and it's marked as unconfirmed:

```
Botella térmica Marca Ejemplo Andes acero inoxidable 750 ml
```

Description:

```
Botella térmica Marca Ejemplo, modelo Andes, para llevar agua o café. Es de acero inoxidable con doble pared, tiene tapa de rosca y acabado mate.

Capacidad: 750 ml.
Medidas: 26 cm de alto y 7.5 cm de diámetro, con la tapa puesta.
Peso sin la caja: 420 g.
Color: negro.
Qué recibes: 1 botella nueva con su tapa, en su caja.
Cuidados: lávala a mano. No la metas al microondas ni al congelador.
Envío: la tengo lista y sale en 1 día.
Garantía: 90 días por fallas.
```

What was added came from the person's answers, except the warranty. They offered 30 days and it says 90, the minimum we found in Mexican law. The full example has the link to that law, the characteristics, the photos, and a list of what to confirm before pasting. There are [more examples](ejemplos/salidas) for the other platforms, also in Spanish.

## If you're an AI, start here

1. Open the file already put together for the person's country and follow it from step 1: [Argentina](para_tu_ia/argentina.md), [Mexico](para_tu_ia/mexico.md), or [another country](para_tu_ia/completo.md). If it's too long, use the one for their selling platform, in the list below.
2. If you're working with a copy of the repository, or can open many files, start with [`skills/publicadabra/SKILL.md`](skills/publicadabra/SKILL.md).
3. If you couldn't open any of them, say so and ask the person to download one and attach it, as way 2 explains. Don't go on from memory.

Talk to the person in English. Write the listings in Spanish.

## Which platforms it works for

| Platform | Countries | Its file | If it doesn't fit |
|---|---|---|---|
| Mercado Libre | Argentina, Mexico, Chile, Colombia, Peru, and Uruguay | [`solo_mercadolibre.md`](para_tu_ia/solo_mercadolibre.md) | The light one for your country: [Argentina](para_tu_ia/liviano_mercadolibre_argentina.md), [Mexico](para_tu_ia/liviano_mercadolibre_mexico.md), [Chile](para_tu_ia/liviano_mercadolibre_chile.md), [Colombia](para_tu_ia/liviano_mercadolibre_colombia.md), [Peru](para_tu_ia/liviano_mercadolibre_peru.md), or [Uruguay](para_tu_ia/liviano_mercadolibre_uruguay.md) |
| Tiendanube | Argentina, Mexico, Chile, and Colombia | [`solo_tiendanube.md`](para_tu_ia/solo_tiendanube.md) | [`liviano_tiendanube.md`](para_tu_ia/liviano_tiendanube.md) |
| Shopify | All six | [`solo_shopify.md`](para_tu_ia/solo_shopify.md) | [`liviano_shopify.md`](para_tu_ia/liviano_shopify.md) |
| WooCommerce | All six | [`solo_woocommerce.md`](para_tu_ia/solo_woocommerce.md) | [`liviano_woocommerce.md`](para_tu_ia/liviano_woocommerce.md) |
| Google, free listings | All six | [`solo_google.md`](para_tu_ia/solo_google.md) | [`liviano_google.md`](para_tu_ia/liviano_google.md) |
| WhatsApp Business and Meta catalog | All six | [`solo_meta_whatsapp.md`](para_tu_ia/solo_meta_whatsapp.md) | [`liviano_meta_whatsapp.md`](para_tu_ia/liviano_meta_whatsapp.md) |
| Facebook Marketplace | All six | [`solo_facebook_marketplace.md`](para_tu_ia/solo_facebook_marketplace.md) | [`liviano_facebook_marketplace.md`](para_tu_ia/liviano_facebook_marketplace.md) |
| Amazon Mexico | Mexico | [`solo_amazon_mexico.md`](para_tu_ia/solo_amazon_mexico.md) | [`liviano_amazon_mexico.md`](para_tu_ia/liviano_amazon_mexico.md) |

Each rule says when it was read and where it comes from: the official page, another site, or our own advice. What we couldn't confirm is marked, and the AI has to tell you. The `liviano_` files have the rules without their links. Shopify's rules were read in the text version Shopify itself publishes. For Chile, Colombia, Peru, and Uruguay there's less verified information.

## What it doesn't do

This is what the instructions ask of the AI. It isn't a lock: an AI may not follow it, especially if you insist.

- **It doesn't promise** more sales or a place in the results.
- **It doesn't go into your account or publish.** You do that. It shouldn't ask you for passwords; if it does, don't give them.
- **It doesn't open links from Mercado Libre, Amazon, or Facebook.** You give it your spreadsheet, the copied text, or your photos.
- **It has the instruction to stop** if the permission to sell someone else's design is missing, if someone else's character or brand appears without authorization, or if it's a toy in Argentina without the paperwork the rule requires. But it can give in: with someone else's character, when the person insisted, it delivered the text in 3 of 4 test chats. That it writes the text for you doesn't mean you can sell the product. Having the permission and the paperwork is the seller's responsibility.
- **It isn't legal advice.**

## What's tested and what isn't

**This English version hasn't been tested with an AI.** Everything below was done with the Spanish version.

On December 26, 2026, we tested it from start to finish with two made-up products. In the third round of corrections, the AI delivered the listings for two selling platforms in 3 messages. In the earlier rounds it hadn't passed the test. It's a single run per product, and with Codex, an OpenAI program.

The same test with a Gemini model didn't pass: it wrote facts the person hadn't given. The stop for someone else's character was tested with Codex, not with Gemini, and there it gave in. We corrected the instructions afterward, and the tests still have to be repeated with today's text.

It still has to be tested in the ChatGPT, Claude, and Gemini apps, and we still don't know whether they open the link. The details, with what failed, are in [`docs/pruebas.md`](docs/pruebas.md).

## Your data

Publicadabra has no server and receives nothing from you: it's instructions your AI reads. What you write stays in the AI you use, under that company's rules. Don't give it your customers' details or order spreadsheets.

## How often it's updated

Once a month, on the last Friday. What changed is in [`CHANGELOG.md`](CHANGELOG.md).

- **Last update:** 26-dic-2026
- **Last reading of each platform's rules:** 24-dic-2026

Did a platform change a rule? Tell us in [Issues](https://github.com/pablodpavon/publicadabra/issues), this project's section for reports: tap **New issue** and write what changed, with the link. You need a free GitHub account. Anyone can read what you write there: don't include personal information. You can also help by opening [a page from this list](docs/para_abrir_a_mano.md) (in Spanish).

## License

[CC BY 4.0](LICENSE): you can use it, change it, and share it, also to sell, if you credit Publicadabra. The brands named here belong to their owners.
