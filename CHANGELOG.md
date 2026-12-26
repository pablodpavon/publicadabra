# Changes

Newest first. How entries are written is in [`docs/actualizacion_mensual.md`](docs/actualizacion_mensual.md), step 7.

## 1.0.0 (26-dic-2026): first version

This is the English version. It has the same rules as the Spanish one: the AI talks to you in English and writes the listings in Spanish. **It hasn't been tested with an AI:** the tests mentioned below were done with the Spanish version.

**What's in it**

- Eight selling platforms: Mercado Libre, Tiendanube, Shopify, WooCommerce, Google, Meta catalog and WhatsApp Business, Facebook Marketplace, and Amazon Mexico.
- Six countries: Argentina, Mexico, Chile, Colombia, Peru, and Uruguay. The last four have less verified information.
- Rules on 3D model licenses, brands and characters, toys, and risky uses.
- A photo checklist, plus ready-made prompts to improve or create photos with AI.
- An automatic check, and the same review to do by hand.
- Ready-made files to give your AI: one per country, one per selling platform (`solo_`), and a shorter one per platform (`liviano_`).
- The sources were read on 24-dic-2026. The rules we couldn't confirm are in [`docs/para_abrir_a_mano.md`](docs/para_abrir_a_mano.md).

**What changed on 26-dic-2026, after testing it end to end**

- The AI asks all its questions at once, in a single list. Before, it asked one per message.
- The AI delivers with whatever the person answers. Anything missing gets noted, and a question about a photo doesn't hold up the text.
- The rule tables in the files for the AI are shorter: each link appears only once, in a list below. The Argentina and Mexico files carry only their own country's rules.
- The AI reads one selling platform at a time and starts its delivery by saying whether it received all the rules.
- If a product is stopped, the AI is instructed not to hand over a draft either. It doesn't always comply: with someone else's character, it may give in if the person insists. The seller is responsible for having permission.
- The instructions were changed because of four mistakes an AI made while testing them: a made-up quality ("antiderrame", spill-proof), the product weight mixed up with the boxed weight, a missing category with no warning, and the date on the sample sheet copied as if it were its own.
- The AI is instructed to use "tú" in Mexico, Chile, Colombia, and Peru, and "vos" in Argentina and Uruguay, in every listing it writes. It talks to the seller in English.
- The Mercado Libre title goes without punctuation, as unconfirmed advice.
- The README explains how to download a file, which one to choose, and what to tell the AI, with a before-and-after example.
- The examples say that their photos are drawings. Two sample titles for Mercado Libre no longer have a comma.

**What's left to do**

- Repeat the tests with an AI: the instructions changed afterward.
- Test whether the ChatGPT, Claude, and Gemini apps open the link and accept these files. What has been tested is in [`docs/pruebas.md`](docs/pruebas.md).
