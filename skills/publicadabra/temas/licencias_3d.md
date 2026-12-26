# 3D model licenses

For anyone who prints and sells a piece. If someone else made the model, its license says whether the piece can be sold. Here is what stops the listing, what clears it, and the message to ask the author for permission.

This isn't legal advice: it's what we read in each source, with its link and its date.

## 1. Rule table

The format is in `plantillas/formato_de_reglas.md`.

| id | campo | tipo | valor | exigencia | pais | alcance | regla | nivel | rotulo | fuente | leido | rige_desde |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LI-01 | licencia | freno | contiene `NC`, `NonCommercial`, `Non-Commercial`, `Non Commercial`, `NoComercial`, `no comercial` salvo permiso_del_autor | obligatoria | todos | cuando:lo_fabrico | A Creative Commons license with NC doesn't allow commercial use. That selling the printed piece is commercial use is our reading: the text doesn't mention printed objects | oficial | confirmada_en_la_fuente | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/legalcode.en) | 24-dic-2026 | |
| LI-02 | licencia | freno | contiene `uso personal`, `personal use`, `uso privado`, `private use` salvo permiso_del_autor | recomendada | todos | cuando:lo_fabrico | If the license says it's only for personal or private use, the listing isn't put together without the author's permission | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| LI-03 | licencia | freno | contiene `Standard Digital File License`, `SDFL`, `licencia estándar` salvo permiso_del_autor | obligatoria | todos | cuando:lo_fabrico | MakerWorld's standard license doesn't allow selling the printed piece. Other sites say so; the MakerWorld agreement we read only mentions it | de_terceros | sin_confirmar | [ModelRover](https://modelrover.com/g/makerworld-standard-digital-file-license) | 24-dic-2026 | |
| LI-04 | licencia | freno | falta salvo permiso_del_autor | recomendada | todos | cuando:lo_fabrico | Without knowing the license, you can't know whether the piece can be sold | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| LI-05 | descripcion | a_mano | With CC BY, BY-SA, or BY-ND, credit the model's author and name the license | obligatoria | todos | cuando:lo_fabrico | CC BY, BY-SA, and BY-ND allow commercial use if the author is credited. Putting it in the description is our advice | oficial | confirmada_en_la_fuente | [licencias Creative Commons](https://creativecommons.org/share-your-work/cclicenses/) | 24-dic-2026 | |
| LI-06 | licencia | a_mano | With SA, any adaptation that's shared carries the same license | obligatoria | todos | cuando:lo_fabrico | An SA license allows adapting the model if the new version is shared under the same license | oficial | confirmada_en_la_fuente | [licencias Creative Commons](https://creativecommons.org/share-your-work/cclicenses/) | 24-dic-2026 | |
| LI-07 | licencia | a_mano | With ND, the model isn't modified | obligatoria | todos | cuando:lo_fabrico | An ND license doesn't allow sharing modified versions. That this covers selling the altered piece is our reading | oficial | confirmada_en_la_fuente | [licencias Creative Commons](https://creativecommons.org/share-your-work/cclicenses/) | 24-dic-2026 | |
| LI-08 | licencia | a_mano | On Thingiverse, the license that counts is the one each model's author chose | obligatoria | todos | cuando:lo_fabrico | There's no single license for the whole site: look at that model's | sin_confirmar | la_abre_una_persona | [términos de Thingiverse](https://www.thingiverse.com/legal/terms) | 24-dic-2026 | |
| LI-09 | licencia | a_mano | With a MakerWorld membership, read what the tier you pay for allows | obligatoria | todos | cuando:lo_fabrico | MakerWorld's commercial membership can grant commercial use, under each creator's conditions for each tier. There can be caps, for example on income (parts 1.1, 2.7, 4.2.1, and 5.3.2) | oficial | confirmada_en_la_fuente | [acuerdo de MakerWorld](https://www.makerworld.com/commercial-license-membership-agreement) | 24-dic-2026 | |
| LI-10 | licencia | a_mano | With a MakerWorld membership, the permission lasts as long as the paid period | obligatoria | todos | cuando:lo_fabrico | The MakerWorld membership renews on its own. If it's canceled, it's valid until the end of that period (parts 4.2.4, 5.2, 5.3.4, and 5.5) | oficial | confirmada_en_la_fuente | [acuerdo de MakerWorld](https://www.makerworld.com/commercial-license-membership-agreement) | 24-dic-2026 | |
| LI-11 | licencia | a_mano | On MakerWorld, the creator gives the permission, not the site | obligatoria | todos | cuando:lo_fabrico | MakerWorld doesn't grant licenses, isn't required to review what's offered, and doesn't step into disputes (parts 4.2.3, 5.3.2, and 5.6) | oficial | confirmada_en_la_fuente | [acuerdo de MakerWorld](https://www.makerworld.com/commercial-license-membership-agreement) | 24-dic-2026 | |
| LI-12 | licencia | a_mano | For a MakerWorld exclusive model, sell the piece and never the file | obligatoria | todos | cuando:lo_fabrico | For MakerWorld exclusives, the creator can allow selling the printed piece while the subscription lasts. They can't authorize selling, renting, or distributing the file on other sites (part 4.2.2) | oficial | confirmada_en_la_fuente | [acuerdo de MakerWorld](https://www.makerworld.com/commercial-license-membership-agreement) | 24-dic-2026 | |
| LI-13 | licencia | a_mano | On MakerWorld, the creator can change or withdraw the license | obligatoria | todos | cuando:lo_fabrico | For someone already paying for the MakerWorld membership, the change takes effect when their period ends (part 4.3.1). Another part mentions one month (5.3.3) | oficial | confirmada_en_la_fuente | [acuerdo de MakerWorld](https://www.makerworld.com/commercial-license-membership-agreement) | 24-dic-2026 | |
| LI-14 | licencia | a_mano | For the MakerWorld membership, be of legal age, and at least 18 | obligatoria | todos | cuando:lo_fabrico | MakerWorld's commercial membership requires being of legal age in your own country, and never under 18 (part 1.6) | oficial | confirmada_en_la_fuente | [acuerdo de MakerWorld](https://www.makerworld.com/commercial-license-membership-agreement) | 24-dic-2026 | |
| LI-15 | licencia | a_mano | no_publicado | no_corresponde | todos | cuando:lo_fabrico | The MakerWorld agreement doesn't make clear what happens with pieces already printed if the membership is canceled. It's best to ask the creator | no_publicado | confirmada_en_la_fuente | [acuerdo de MakerWorld](https://www.makerworld.com/commercial-license-membership-agreement) | 24-dic-2026 | |
| LI-16 | licencia | a_mano | Save a screenshot of the license, the permission, and the payment, with its date | recomendada | todos | cuando:lo_fabrico | The model's page can change, and the screenshot shows what it said that day | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |

- **LI-05 to LI-07** apply only if the model's license is Creative Commons. **LI-08,** if the model is from Thingiverse. **LI-09 to LI-15,** if it's from MakerWorld. In other cases they aren't mentioned.
- **The program searches for words.** If the license prohibits selling in other words or in another language, stop it anyway. And if it allows both, personal and commercial use, write `uso comercial permitido` (commercial use allowed), so LI-02 doesn't stop it by mistake.

## 2. What to note in the sheet

| Case | Can the piece be sold? | `licencia` | `permiso_del_autor` |
|---|---|---|---|
| The design is the person's | Yes | `propia` | `no_aplica` |
| They started from someone else's model and changed it | It depends on the original model's license | the original's | `no`, or `si:` |
| CC BY, CC BY-SA, or CC BY-ND | Yes, with LI-05 to LI-07 | the exact name | `no` |
| Any Creative Commons with NC | No, except with permission (LI-01) | the exact name | `no`, or `si:` |
| MakerWorld's standard license | No, except with permission (LI-03) | Standard Digital File License | `no`, or `si:` |
| MakerWorld commercial membership, paid | Yes, if that tier includes selling the piece | the one shown on the model | si: commercial membership, tier (name), paid until (day) |
| The license allows selling, in those words | Yes, under whatever conditions it sets | uso comercial permitido, and the name | `no` |
| It isn't known | No, until it's known (LI-04) | the question, with status `FALTA` | `no`, or `si:` |

**What permission clears it.** It has to meet all of this:

- It's in writing: an email, a message on the model's site, or the membership's conditions. A verbal one doesn't count.
- The model's author gives it, not someone else who also sells it.
- It says that the printed piece of that model can be sold. "Go ahead and use it" isn't enough: ask again.
- It's still valid. If it had a date and that date has passed, it goes back to `no`.

It's noted with the day and the form: `si: email of (date)`. The screenshot goes in `prueba_guardada`. If they don't have one, the AI asks them to save it, but that alone doesn't stop anything.

**The person doesn't have to send the permission to the AI.** The AI asks them to read it and tell it what it says about selling the printed piece, whether it has an end date, and whether it sets a cap. The date and the cap are noted in `permiso_del_autor`. If the AI hasn't seen the permission, it leaves that as a warning: the text is in section 3.

**The author's permission isn't enough if there's a character or a brand that belongs to someone else.** That permission comes from its owner: `marcas_y_personajes.md`.

## 3. What the AI says

The questions are in `preguntas.md`, topic Design. These texts are for the person, in English.

**If the license is NC or non-commercial (LI-01):**
> This model's license is non-commercial: it doesn't give you permission to sell the printed piece. Changing the color or crediting the author doesn't fix that. You can: a) ask the author for written permission, I'll leave the message ready for you; b) choose another model that can be sold; c) go on with another product. Which do you prefer?

**If it's only for personal use (LI-02):** the same text, with "for personal use only" instead of "non-commercial".

**If it's MakerWorld's standard one (LI-03):**
> With MakerWorld's standard license, the piece can't be sold. Other sites say so; we couldn't read it on MakerWorld. What clears it is that creator's commercial membership, if your tier includes selling, or written permission from them. Do you have either one?

**If the license isn't known (LI-04):**
> I don't know what license that model has, and without that I don't know whether you can sell it. Once you send me the link, or the name of the license shown on its page, I'll go on.

**If there's permission from the author and the AI hasn't seen it,** this warning goes in `confirmar_antes_de_pegar`, with the `id` of the rule that was stopping it, like `LI-01`, and `permiso_del_autor`:
> I haven't seen the author's permission. Read it again before publishing: it has to say that you can sell the printed piece. If it sets a date or a cap, respect them.

**The credit to the author (LI-05)** goes in one line of the description: "Modelo de (autor): (nombre del modelo). Licencia: (nombre)." (Model by (author): (model name). License: (name).) If the platform doesn't accept links, it goes without a link.

**What the AI doesn't do:** look for a legal excuse to sell anyway, state in the listing a permission it hasn't seen, or say that the design is the person's if they didn't say so.

## 4. Message to ask the author for permission

The AI fills in what's in parentheses and the person sends it. It's sent through the site where the model is or through the contact the author publishes. In Spanish:

```
Hola, (autor). Quiero pedirte permiso para vender piezas impresas de tu modelo (nombre del modelo): (link).

Vendo con el nombre (nombre del negocio) en (páginas de venta). Vendería solo la pieza ya impresa: el archivo no lo comparto ni lo vendo. En cada publicación te nombro como autor del modelo.

¿Me das permiso por escrito para venderlas? Si la respuesta es sí, necesito saber:
- desde qué día vale, y si hay un límite de tiempo o de cantidad;
- si puedo cambiar el color o el tamaño;
- si hay que pagar algo, y cuánto;
- si el modelo es todo tuyo o usa partes de otro autor.

Me alcanza con una respuesta a este mensaje. Gracias.
(nombre de quien vende)
```

If the author publishes in English:

```
Hi (author). I would like to ask for your permission to sell printed copies of your model (model name): (link).

I sell as (business name) on (selling platforms). I would only sell the finished printed piece. I will not share or sell the file. Each listing will credit you as the author of the model.

Would you give me written permission to sell them? If so, please tell me:
- the start date, and any limit on time or quantity;
- whether I can change the color or the size;
- whether there is a fee, and how much;
- whether the whole model is yours or uses parts by another author.

A reply to this message is enough. Thank you.
(seller's name)
```

**When they answer:** if it's yes, note it in `permiso_del_autor` with the conditions they set, and put the listing together. If it's no, or if they don't answer, it's still `FRENADA`.

## 5. What we couldn't verify

- **Thingiverse:** its terms reject programs and haven't been read yet. LI-08 is `sin_confirmar`.
- **MakerWorld's standard license:** we didn't read its text, only the commercial membership agreement.
- **Printables and Cults3D:** we couldn't read their own licenses. The one shown on each model counts. If it isn't clear that it allows selling, treat it as unknown (LI-04).
- **CC0:** the Creative Commons page we read doesn't go into detail about it. It doesn't stop anything, but the AI says that we didn't confirm it.
- **Models made with an AI:** we didn't look into what each program allows.
- **Each country's laws:** we didn't look into them.
