# Image prompts

Texts ready to copy into an AI that makes images, along with the real photo of the product. They're for improving that photo or creating a scene around it.

- **The rule that governs everything:** the image never shows something the product doesn't have. If the piece changed after the AI worked on it, that image isn't used.
- **Where this comes from.** Anything with a link is from an official page, read on the day shown. Everything else is `criterio_nuestro` (24-dic-2026).
- **Each platform's numbers** (dimensions, shape, framing, file size) and its AI disclosure are in `paginas/`.

## 1. Before using a prompt

1. **First, the real photo.** Take it as `lista_de_fotos.md` says. If it already came out well, `pedido` is `no_hace_falta`.
2. **Without a real photo of the finished piece, there's no prompt.** A rendering, a screenshot of the design program, or a description isn't enough.
3. **The photo is yours or you have permission,** and it doesn't show customers, children, addresses, or papers.
4. **Choose the type of prompt:**

| Type | What the AI does | `origen` | Can it be `foto_1`? |
|---|---|---|---|
| A. Improve | Leaves the product as it is in your photo. Changes the background to a plain one, the light, or the crop, or removes something from the background | `retocada_con_ia` | Yes, if it passes the comparison in section 6 |
| B. Create | Makes up the place around the product, or redraws the entire image | `hecha_con_ia` | Never. Only as a secondary photo |

If in doubt between the two, note it as `hecha_con_ia`.

## 2. What can never change

| What | How you can tell it changed |
|---|---|
| Shape and proportions | Rounder edges, thinner walls, one hole more or less |
| Color | The white turned cream, or the color is more vivid than the piece's |
| Texture and finish | The layer lines or seams disappeared, or something matte is now shiny |
| Material | The plastic looks like ceramic, metal, glass, or wood |
| Quantity and pieces | There's one more unit, a lid is missing, a screw appeared |
| Size compared with other things | A small flowerpot looks large next to the chair |
| Text, engravings, and drawings on the piece | Letters changed or erased |
| Manufacturing marks | A scratch or a stain was erased. If that piece came out badly, take the photo of another one |
| What it does | It gives light, holds food, supports weight, or is out in the rain, and the sheet doesn't say so |

**What can change:** the background, the overall light without touching the color, the crop, and anything in the background that isn't part of the product.

## 3. How the AI fills them in

- **Whatever is in parentheses gets replaced** with the sheet fact of that name, in English. The person receives the text without parentheses, ready to copy.
- **If the fact is `FALTA`, `no_aplica`, or `nada`,** the whole sentence is deleted. It isn't filled in by guessing.
- **`(que_muestra)`** and **`(archivo)`** come from the `fotos` table. **`(color)`** is the one of the variant shown in that photo.
- **`(que_hay_que_sacar)` (what to remove), `(que_cambio)` (what changed),** and **`(fecha)` (the occasion)** come from the person.
- **`(forma)`** (square, vertical) and **`(encuadre)`** (framing) come from that platform's photo rules, in `paginas/`. If the platform doesn't publish them, it goes square and the part about framing is deleted.
- **`(lugar)`** is an ordinary place that matches `para_que_sirve` and doesn't contradict `para_que_no_sirve`.
- **If it isn't 3D printed,** "the layer lines" is deleted.
- **One prompt, one photo, one change.** With several changes together, it's harder to see what was modified.

If the chat's AI can make images, it offers to make it right there, with this same text and the real photo attached. If it can't, it delivers it with this message:

> Open your image AI, upload the file (archivo), and paste this text. Once you have the image, don't publish it yet: first we'll compare it with the real photo.

## 4. Prompts to improve (type A)

### A1. White background
For a platform that asks for a white background.

```
Use the attached photo. It's a real photo of a product I sell: (que_muestra).
Change only the background: pure white, even, without objects, without a gradient, and without strong shadows.
Don't change the product: not its shape, proportions, color, shine, texture, or quantity. Leave visible the layer lines, seams, engravings, and any marks it has.
Don't add text, logos, seals, borders, watermarks, people, or other objects.
If you can't do it without touching the product, tell me and don't make the image.
```

### A2. Plain, light background
For your own store, or a platform that doesn't ask for a background.

```
Use the attached photo. It's a real photo of a product I sell: (que_muestra).
Change only the background to a plain, light one in a single color that lets the product's edge stand out. Keep a soft shadow underneath, as in the photo.
Don't change the product: not its shape, proportions, color, shine, texture, or quantity. Leave visible the layer lines, seams, engravings, and any marks it has.
Don't add text, logos, seals, borders, watermarks, people, or other objects.
If you can't do it without touching the product, tell me and don't make the image.
```

### A3. Light
For a photo that's a little dark. If it's very dark or the color came out wrong, take it again.

```
Use the attached photo. It's a real photo of a product I sell: (que_muestra).
Brighten the photo evenly, as if it had more daylight. Don't use filters or effects.
The product's real color is (color) and the finish is (terminacion): they have to look like that, no more vivid and no shinier.
Don't change the shape, proportions, texture, or quantity. Don't smooth the surface: leave visible the layer lines, seams, engravings, and any marks it has.
Don't add or remove anything.
```

### A4. Remove something from the background
Only for things that aren't part of the product: a cable, a crumb, another piece behind it.

```
Use the attached photo. It's a real photo of a product I sell: (que_muestra).
Remove only this from the background: (que_hay_que_sacar). Fill that spot with the same background the photo already has.
Don't touch the product or anything resting on it: not its shape, color, texture, marks, or quantity.
Don't add anything.
```

### A5. Framing
To make it fit the shape the platform asks for. If the photo has space around it, cropping it on the phone is enough, without AI.

```
Use the attached photo. It's a real photo of a product I sell: (que_muestra).
Leave the product whole and centered, in a (forma) image. The product fills (encuadre).
If there isn't enough room at the sides, add more of the same background. Don't stretch, squash, or cut off the product.
Don't change anything else: not the shape, color, texture, or quantity.
```

## 5. Prompts to create (type B)

They go only as a secondary photo. If the platform asks for the cover in a setting, that one is taken for real.

### B1. The product where it's used

```
Use the attached photo as your only reference. It's a real photo of a product I sell: (que_muestra).
Show that same product in this place: (lugar). Soft daylight, few things around it, the product whole and in the foreground.
The product measures (medidas): respect that size compared with the furniture and objects.
It's made of (material) and its finish is (terminacion). It has to look like that, with the layer lines, seams, and marks in the photo. Don't improve it.
There are (cantidad) in total. Don't add other units, pieces, or accessories.
Don't show this: (no_incluye).
Don't show it being used in a way that isn't in the photo: no food, water, fire, lights turned on, or weight on top.
No people, hands, animals, brands, characters, text, or logos.
If you can't keep the product the same, tell me and don't make the image.
```

### B2. Scene for a special occasion
For a seasonal listing in your store.

```
Use the attached photo as your only reference. It's a real photo of a product I sell: (que_muestra).
Put that same product on a table, with simple (fecha) decorations in the background, slightly out of focus and apart from the product. It has to be clear that the decorations don't come with the purchase.
Don't change the product: not its shape, proportions, color, shine, texture, or quantity. Leave visible the layer lines, seams, and any marks it has. Don't decorate it.
No people, brands, characters, text, prices, or logos.
```

## 6. The comparison

Mercado Libre, which has its own photo generator, leaves it to the seller to [check that the product hasn't changed](https://vendedores.mercadolibre.com.ar/nota/agrega-fotos-con-ia-mas-facil-y-rapido) (`oficial`, Argentina page, read on 24-dic-2026). Here it's always done, with any AI and for any platform. After each image, the AI says:

> Put the real photo next to it. Did the shape, color, texture, or quantity change? If anything changed, don't use it.

To look at it calmly, in this order:

1. Count the units and the pieces.
2. Follow the edge with your finger: holes, tips, and thickness.
3. Zoom in on the surface: are the layer lines and the finish still there?
4. Compare the color with the piece in your hand, not only with the other photo.
5. Read the letters and the engravings.
6. In a scene, look at the size compared with what's next to it.
7. Look for what you didn't ask for: a logo, an odd shadow, an object that seems to be included.

- **If the chat's AI can see both images,** it compares them too and says what it found. The final decision belongs to the person, who has the piece.
- **If it failed,** use C1 once. If it fails again, publish the real photo.
- **If it passed,** it still has to be measured: compare it with the dimensions, format, and file size the platform asks for. If it came out small, don't enlarge it: use the real photo.
- **The discarded image** is noted in the sheet with `no:` in `se_usa` and the reason.

### C1. Correct an image that came out wrong
It works for A and for B. Use it only once per image.

```
The product changed in your image: (que_cambio).
Go back to the original photo I sent you and start again from there, not from your last image.
Follow the same request, with the product exactly the same as in the photo. If you can't, tell me.
```

## 7. What not to ask for

| Don't ask for | Why | What to do |
|---|---|---|
| Changing the color to show another variant | Nobody has verified that the piece comes out in that color | A real photo of each color |
| Erasing layer lines, seams, or flaws | It shows a finish that won't arrive | The close-up, an honest one |
| Erasing someone else's logo or character from the piece | The piece still has it | See `temas/marcas_y_personajes.md` |
| Adding people, hands, or children | It can mislead about size, and some platforms ask you to disclose it | A real photo with your hand |
| Writing measurements on the photo | An image AI can change the numbers | The photo with the ruler. If the platform accepts text, write it with a photo editor, copied from the sheet |
| Adding seals, stars, discounts, or "best seller" | It's advertising on the photo, and sometimes it's false | Nothing: the photo stays clean |
| Making the piece from a rendering | It doesn't show the printed piece | Print one and take photos of it |
| Enlarging a small photo | It makes up details that weren't there | Take it again |
| Starting from a photo by another seller or the model's author | It isn't yours, even if the AI changes it | Your own photo |
| A video that's animated or made with AI | It doesn't show the real piece | Film it, as `lista_de_fotos.md` says |

## 8. Disclosing that it's AI

1. **The AI looks at the `aviso_ia` rules** of each chosen platform, in `paginas/`, and at the `foto` ones that talk about AI or retouching. They say whether it has to be disclosed, in which cases, and how.
2. **The prompt doesn't add the disclosure.** It's a separate step, after the comparison:

| The rule says | What to do |
|---|---|
| `archivo:` | The disclosure is saved inside the image. If the chat's AI can work with the file, it writes it and opens the file again to verify that it's there. If it can't, that image doesn't go to that platform: use the real photo. For Google, the steps are below, under "Google's tag" |
| `campo:` | That field is filled in as the rule says: in the spreadsheet or in the text |
| `pantalla:` | The person marks the option when publishing |
| There's no rule, or its value is `no_publicado` | Tell them: "We didn't find that this platform asks you to disclose it. We didn't read that it says you don't need to, either." |

3. **The disclosure isn't deleted.** Google doesn't allow removing it: the rule is in `paginas/google.md`. Add it at the end, after cropping and resizing. From then on, don't take a screenshot of it or send it in a chat as a photo: the disclosure can get lost. What erases it is explained below.
4. **Even without a rule, you can be clear.** For a created scene, the AI offers to add this sentence to the description: "La foto de ambiente está hecha con IA. El producto es el de las otras fotos." (The photo in a setting was made with AI. The product is the one in the other photos.)
5. **Disclosing doesn't fix a misleading image.** If the product changed, it isn't used even if it carries the disclosure.

### Google's tag, inside the file

It's a piece of data that can't be seen in the photo and says that an AI made it or retouched it. It's called `DigitalSourceType`. Which word goes in each case is in `paginas/google.md` (GG-44 and GG-45). Google requires it on a photo made with AI. On a real photo that was retouched, it only asks you not to delete it if it's already there. What's saved in the file is an address that ends with that word: `http://cv.iptc.org/newscodes/digitalsourcetype/(valor)` ([IPTC guide](https://www.iptc.org/std/photometadata/documentation/userguide/), 24-dic-2026).

There's another tag, C2PA: a certificate of origin that goes inside the file. Google asks you not to remove it (GG-46). We didn't find whether it says that one alone is enough.

**What each AI adds on its own, according to its help pages**

| AI | What it says it adds | Does it say it adds `DigitalSourceType`? | Source |
|---|---|---|---|
| ChatGPT | C2PA and an invisible mark, SynthID. It can vary with the product and the file type | not published | [OpenAI help](https://help.openai.com/en/articles/8912793-provenance-signals-in-openai-generated-content), 24-dic-2026 |
| Gemini | C2PA, SynthID, and a visible mark, which can be turned off in Settings, Media Watermark | not published | [Gemini help](https://support.google.com/gemini/answer/17405358?hl=en), 24-dic-2026 |
| Grok | A visible watermark. It can't be turned off, and removing or covering it isn't allowed. It says nothing about C2PA | not published | [Grok help](https://grok.com/help/imagine/why-do-my-generated-images-videos-have-a-grok-watermark-can), 24-dic-2026 |
| Claude | [It doesn't generate photos](https://support.claude.com/en/articles/9002504-can-claude-produce-images). It adds C2PA to the PNG and JPEG files it makes | not published | [Claude help](https://support.claude.com/en/articles/16266773-how-claude-marks-ai-generated-content), 24-dic-2026 |

- **IPTC, which created the tag,** reported on 18-mar-2026 that ChatGPT and Gemini write it inside the C2PA, not in the usual place ([IPTC note](https://iptc.org/news/ai-disclosure-on-social-media-a-work-in-progress/), 24-dic-2026).
- **A visible watermark** doesn't work on a platform that asks for a clean photo. Don't erase it or crop it out: use the real photo.

**What can erase it**

| What you do | What happens | Source |
|---|---|---|
| A screenshot | The screenshot doesn't carry the original image's C2PA | [Content Authenticity questions](https://opensource.contentauthenticity.org/docs/getting-started/faqs/), 24-dic-2026 |
| Editing, converting, or sharing the file | The C2PA can get lost | [OpenAI guide](https://developers.openai.com/api/docs/guides/content-provenance), 24-dic-2026 |
| Saving it again, making it smaller, or converting it with a program | Depends on the program. In our test, one erased Google's tag without warning (Pillow) and another kept it (sips, on the Mac) | our own test with made-up images, 24-dic-2026 |
| Sending it on WhatsApp | Unconfirmed: we couldn't read its help pages. Just in case, don't send it that way | none |
| Uploading it to WordPress or WooCommerce | When it makes the smaller copies, it depends on how the server is set up: [with GD it erases it](https://developer.wordpress.org/reference/hooks/image_strip_meta/) and [with Imagick it keeps it](https://developer.wordpress.org/reference/classes/wp_image_editor_imagick/strip_meta/). We don't know what each plugin does | WordPress reference, 24-dic-2026 |
| Uploading it to Shopify | Unconfirmed. There were complaints that it erased it. On 27-jul-2026 a Shopify account answered that it should already be fixed, and nobody reported whether it worked | [Shopify forum](https://community.shopify.dev/t/shopify-cdn-stripping-iptc-metadata-of-images/33886), not its help pages, 24-dic-2026 |
| Uploading it to Tiendanube | Not published | none |

**How to look at it, free and without installing anything**

1. Open [the IPTC viewer](https://getpmd.iptc.org/) (read on 24-dic-2026) on a computer and choose the file. Look for the `Digital Source Type` line. If it isn't there, the tag isn't in the usual place.
2. If the photo is already published, paste the photo's link there. That way you see the copy that ended up in your store.
3. To see the C2PA, upload the file to [Content Credentials Verify](https://verify.contentauthenticity.org/), which is [free](https://c2pa.org/wp-content/uploads/sites/33/2026/07/Content-Credentials-Deployment-Guidance.pdf) (24-dic-2026).

The file gets uploaded to those sites: don't do it with a photo that shows people or private information. If no tag appears, that doesn't prove the image isn't AI.

**How to add it**

We didn't find a simple, free, and safe way to add it without installing anything. **For Google, the safest option is the real photo** (our own advice). If the person still wants to use the AI image, this is what can be tried:

1. **Get the image ready,** already cropped and resized, and look at it in the IPTC viewer. If the tag is there and ends with the rule's word, don't touch it again.
2. **If it isn't there, add it.** Upload the file to the chat's AI with the text below. `(valor)` is the word in Google's rule, with the first letter in lowercase. If the image came with C2PA, warn the person first: adding data [makes that certificate invalid](https://iptc.org/news/iptc-photo-metadata-standard-2025-1-adds-ai-properties/) (24-dic-2026), and we didn't find what Google does in that case. It isn't deleted on purpose.

```
Add one piece of data to this file, without changing the image: the XMP property Iptc4xmpExt:DigitalSourceType, with the value http://cv.iptc.org/newscodes/digitalsourcetype/(valor)
Don't save the photo again with an image program: insert the data into the file as it is and keep any other data it has.
Then open the new file, show me the data that was written, and give me the file to download.
If you can't work with files, tell me. Don't say you did it if you didn't verify it.
```

3. **Verify it in the IPTC viewer,** even if the AI says it's there. If the line doesn't appear, or ends with another word, the real photo goes to Google.
4. **Look again once the photo is published.** If the store erased it, replace it with the real photo.

In our test (24-dic-2026), inserting the data this way in a JPG and a PNG didn't change the image, and another program could read it. We didn't test it inside each AI, in the IPTC viewer, or on Google. If the platform has a checkbox for disclosing, mark it anyway: the saved tag [doesn't replace a visible disclosure](https://help.openai.com/en/articles/8912793-provenance-signals-in-openai-generated-content) (24-dic-2026).

### Always note it down

Each finished image is a new row in the sheet's `fotos` table, with its `origen` and which photo it came from. The listing carries `origen` and, if there's a rule, `aviso_ia`.

## 9. Full example

> MADE-UP EXAMPLE: it's flowerpot P01 from `plantillas/ficha_producto.md`.

The person wants a scene for their own store. That's prompt B1. The AI starts from `foto_1` and delivers it like this:

```
Use the attached photo as your only reference. It's a real photo of a product I sell: 1 white flowerpot with its saucer, from the front.
Show that same product in this place: a wooden shelf inside a home, away from the window. Soft daylight, few things around it, the product whole and in the foreground.
The product measures 12 x 12 x 12 cm: respect that size compared with the furniture and objects.
It's made of PLA and its finish is matte. It has to look like that, with the layer lines, seams, and marks in the photo. Don't improve it.
There is 1 in total. Don't add other units, pieces, or accessories.
Don't show this: the plant.
Don't show it being used in a way that isn't in the photo: no food, water, fire, lights turned on, or weight on top.
No people, hands, animals, brands, characters, text, or logos.
If you can't keep the product the same, tell me and don't make the image.
```

The place is away from the window because the sheet says "No dejar al sol fuerte" (don't leave in strong sun).

The first image came out with a wider saucer. C1 was used and the second one passed the comparison. Both stay in the sheet:

| foto | archivo | que_muestra | variante | origen | persona_en_la_foto | de_quien_es | se_usa | link | de_donde_salio | estado |
|---|---|---|---|---|---|---|---|---|---|---|
| foto_3 | maceta_03.jpg | 1 maceta blanca con su plato, en un estante | v1 | hecha_con_ia | no | propia | no: the saucer came out wider | no_aplica | prompt B1 on foto_1, (today's date) | lo_dijo_la_persona |
| foto_4 | maceta_04.jpg | 1 maceta blanca con su plato, en un estante | v1 | hecha_con_ia | no | propia | si | no_aplica | prompt C1 on foto_1, (today's date) | lo_dijo_la_persona |
