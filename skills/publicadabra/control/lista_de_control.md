# Checklist

For checking a listing before delivering it. An AI or a person follows it, with the sheet at hand. It works with the `controlar.py` program and also without it, with the same field names.

## With or without the program

**If the program already ran:**

1. If it answered `NO SE PUDO CONTROLAR` (couldn't check), it didn't check anything. Fix what it says and run it again. If that isn't possible, carry on as if there were no program.
2. Correct every FRENO (stop), FALTA (missing), and ERROR, and settle every AVISO (warning).
3. Do the items marked **(by eye)**. A `PASA` (pass) doesn't cover them.
4. Look at every line under `PARA MIRAR A MANO` (to check by hand, step 9): the program names them, it doesn't verify them.
5. If it didn't have the photo files, do steps 7 and 8 too.

**If you can't run programs** (some AI chats can't):

1. Do **all** the items, in order, marked or unmarked. The marks are about the program: they don't save you anything here.
2. Count the length as step 6 says and put `largo_contado_por: ia` in the header.
3. Whatever you can't measure or open, like a photo's file, is an AVISO.
4. Don't say you ran the program. Say you checked it with this list.

| Mark | What the program does |
|---|---|
| unmarked | It checks it. Section 3 says whether it's an ERROR or an AVISO |
| **(warns)** | It notices, but only gives an AVISO and the listing passes anyway. You settle it |
| **(by eye)** | It doesn't see it. If it's wrong, it says nothing |

- **This list carries no limits.** Each number is read in the platform's rule table, at that moment. Never from memory.
- **Check one listing at a time:** one product, one platform, one country, and, if there is one, one channel.
- **What couldn't be looked at isn't taken as good.** It's an AVISO, and you say so.

## 1. What to have at hand

| File | What for |
|---|---|
| The product sheet, with the business details | It's the only thing that backs up what the listing says |
| The listing | It's what gets checked |
| `paginas/`, that platform's file, section 2 | Its rules and its numbers |
| `temas/`, the five files | What stops a listing, the words that need proof, and each country's warranty |
| `plantillas/formato_de_reglas.md` | How to read each rule `tipo` (section 3) and each `alcance` (section 4) |

## 2. Which rules count

Go through the tables row by row and write down the `id` of each rule that counts. A rule counts if all four are true:

1. **`pais`** says `todos` or names the listing's country.
2. **`alcance`** matches this product:
   - `todos` and `segun_la_categoria`: they always count.
   - `cuando:`: it counts if the condition is met. If there are two joined with ` + `, both have to be met.
   - `categoria:`: it counts if the product goes in one of those categories. The program knows on its own only if the sheet or the listing writes the same name as the rule, alone or as a segment: `Hogar > Macetas` is `Hogar`. With another name **(warns)**. If your product goes there, section 3 gives the result. If you aren't sure, it's an AVISO.
   - `categoria: Hecho a Mano` is an Amazon Mexico program, not a category: it counts if `otro_hecho_a_mano` says `si`. With `no`, or in a resale, it doesn't count. With no answer, it's an AVISO.
3. **`campo`** is in the listing, or the rule asks to complete it. The keys that group several fields, like `todos_los_textos` or `foto`, are explained in `publicacion.md`, section 4. In a `freno`, `campo` is a fact from the sheet.
4. **`nivel`** isn't `no_publicado`. If it is, there's no limit to break.

When you finish, every `id` you wrote down must have a result. If one is missing it, that check wasn't done.

**(by eye)** If the `leido` date is old, say what day the rule was read. When it counts as old is in `formato_de_reglas.md`, section 5. The program says it on its own only for rules that aren't met.

## 3. ERROR or AVISO

When something doesn't comply, the first line that fits applies. It's the same order as in `formato_de_reglas.md`, section 6; if they ever don't match, that file rules. The photo case, in line 2, applies even if that file doesn't mention it.

| Order | What happens | Result |
|---|---|---|
| 1 | A `freno` rule is met, at any level | Status `FRENADA` |
| 2 | A field with a `completar` and `obligatoria` rule, at any level, is empty; a required sheet fact is `FALTA`; or the photo they have doesn't meet one of the platform's `obligatoria` rules already in force (step 7) | Status `FALTA_UN_DATO_TUYO` |
| 3 | A **fixed check** fails: that's how all five are marked in section 4 | `ERROR` |
| 4 | There's a `palabra_con_prueba` and the sheet doesn't have the backing | `ERROR` |
| 5 | An `oficial` and `obligatoria` rule already in force is broken, and its scope isn't `segun_la_categoria` | `ERROR` |
| 6 | Anything else: a `recomendada`, `de_terceros`, `sin_confirmar`, or `criterio_nuestro` rule, one that isn't in force yet (`rige_desde`), or a `segun_la_categoria` one | `AVISO` |

- **With an ERROR, the listing isn't delivered.** It's corrected and checked again.
- **An AVISO is corrected anyway, if possible.** If not, it goes in `confirmar_antes_de_pegar`. **(by eye)** The program doesn't look at that section.
- **If the person's screen shows another limit,** their screen wins.

## 4. The steps, in this order

### Step 1. Does anything stop it?

Look at each `freno` rule in `temas/` and in the platform's file against the sheet. How to read `falta`, `contiene`, and `salvo` is in `formato_de_reglas.md`, section 3.

- [ ] **Design and license** (`temas/licencias_3d.md`): `quien_lo_diseno`, `licencia`, and `permiso_del_autor`. If the design is someone else's, `licencia_link` and `prueba_guardada` aren't missing either.
- [ ] **Fixed check.** If the person makes someone else's design, the license allows selling or there's permission from the author. The program accepts CC BY, CC BY-SA, CC BY-ND, CC0, and "uso comercial permitido" (commercial use allowed); with any other, and no permission, it's an `ERROR`. If it isn't clear, `licencia` goes to `FALTA`.
- [ ] **(by eye)** The license and the designer written down are the true ones, and the permission says the piece can be sold. The program doesn't open the link or read the permission. If you haven't seen the permission either, ask the person to read it and tell you what it says (`temas/licencias_3d.md`, section 2), and leave it as an AVISO.
- [ ] **Brands and characters** (`temas/marcas_y_personajes.md`): `marcas_o_personajes`, `permiso_de_la_marca`.
- [ ] **(by eye)** Each permission is in writing, was given by the owner, allows selling this piece, and is still valid. The program only checks that it starts with `si:`; it doesn't read what follows. The model author's permission doesn't replace the character owner's.
- [ ] **(by eye)** No character, crest, or logo that the sheet doesn't mention appears in the photos and texts, nor one that belongs to someone else noted as `propio`. If one appears, ask whose it is.
- [ ] **Toys** (`temas/juguetes.md`): `para_jugar`, `edad`, `papel_ensayo`, `papel_declaracion`, `papel_qr`.
- [ ] **(by eye)** The paperwork is for that toy and hasn't expired. The program doesn't read what follows `si:` here either.
- [ ] **(by eye)** `para_jugar` matches what the photos and texts show. If it doesn't, ask. Never suggest calling it "decorative" to get around the rule.
- [ ] **Risky uses** (`temas/usos_con_riesgo.md`), if it has any `freno` rule. If not, `como_se_probo` and `para_que_no_sirve` are looked at in step 2.
- [ ] **(by eye)** `usos_con_riesgo` names every use the texts and photos tell about: food, heat, water, electricity, weight.
- [ ] **The platform:** the `freno` rules in its table, if it has any.

**If something stops it, end here.** The program stops too: it doesn't look at the other steps. Deliver only the header and `motivo_del_freno`: the `id`, the fact, the reason, and what would clear it. No text to paste.

- [ ] **(warns)** The `motivo_del_freno` section is there.
- [ ] **(by eye)** That section says all four things, and its row in the tracking sheet is up to date.

### Step 2. Is a fact missing?

- [ ] Every field with a `completar` rule has something in it. `no_tiene` counts as complete; `FALTA` and `no_aplica` don't. If the rule is only `recomendada`, it's an AVISO.
- [ ] `titulo`, `descripcion`, and `foto_1` are there. If `tiene_variantes` is `si`, `variantes` too.
- [ ] No required sheet fact is `FALTA`. The `sin_preguntar` ones don't count, unless this platform asks for them.
- [ ] No cell in the `variantes` table says `FALTA`.
- [ ] **(by eye)** No row in `caracteristicas` says `FALTA`.
- [ ] **(warns)** Every missing fact has its line in `falta`.
- [ ] **(by eye)** The spreadsheet, the old text, the photos, and the answers don't contradict each other. If two sources say different things, the row becomes `FALTA` and you ask. Don't choose yourself.

If something is missing, the status is `FALTA_UN_DATO_TUYO` and the question goes in `falta`. If what's missing is a photo that meets what the platform requires, its image prompt goes too, already written. Go on with the other steps anyway, for what's already written.

### Step 3. Is any fact made up?

Go field by field, including `caracteristicas`, `variantes`, and the alt texts. Mark each fact and look for its row in the sheet.

- [ ] **Fixed check.** Every number, material, and measurement is in the sheet, in a row that isn't `FALTA`. Numbers written as words count too. Only exact unit conversions are accepted, without rounding. An age range equal to the sheet's is fine; one that contradicts it is an `ERROR`, and one that fits but isn't written down is an `AVISO`.
- [ ] **(by eye)** Each number is about the same thing as in the sheet. In a text, the program accepts it if it's in any row: it doesn't notice if the package's measurement became the product's. It's an ERROR.
- [ ] **(by eye)** What the program doesn't recognize: numbers in words above one hundred ("doscientos", "mil"), "docena", "el doble", and less common materials, like felt or marble. If they aren't in the sheet, it's an ERROR.
- [ ] **(warns)** Every measurement has its unit. Words that can be a material or a color (goma, papel, oro, plata, "símil madera") match the sheet.
- [ ] **(warns)** `marca`, `modelo`, `codigo_fabricante`, `codigo_propio`, `link_producto`, and `pais_de_origen` say the same as the sheet.
- [ ] In `variantes`, each row carries its own variant's `codigo_propio`, `codigo_de_barras`, `precio`, and `stock`, not another's. If the `codigo_fabricante` column is filled in, the same applies. If not, it's an ERROR.
- [ ] **(warns)** Each variant's options are the sheet's, and no variant is extra or missing.
- [ ] **(by eye)** The `fotos` column in `variantes` names that variant's photos.
- [ ] **(by eye)** Whatever else the text states also comes from the sheet: colors, uses, finish, origin, what's included, warranty, delivery. If it isn't there, delete it or ask. It's an AVISO that always gets corrected.
- [ ] **(by eye)** The warranty isn't less than that country's law, and no text says "no doy garantía" (I give no warranty) or "sin garantía" (no warranty) (`temas/garantia.md`). If the legal one is used, the reason and the link are in `confirmar_antes_de_pegar`. The program doesn't know those periods.
- [ ] **(by eye)** The text doesn't contradict `no_incluye` or `para_que_no_sirve`.
- [ ] **(warns)** It doesn't use anything in `no_decir`. The program looks for the exact word: if the sheet says "barato", it doesn't see "baratos".
- [ ] **(by eye)** `sale_de` names the rows that really back up the text. The program doesn't read that line.
- [ ] **(by eye)** Run `plantillas/control_chat_nuevo.md` in another chat: an AI that didn't write the text compares it with the sheet.

### Step 4. Are there words that shouldn't be there?

- [ ] **`palabra_con_prueba`:** if the text uses one of those words, the sheet has the backing the rule asks for. `no`, a bare `si`, `no_tiene`, `no_se_probo`, `ninguno`, `FALTA`, and `no_aplica` don't back up anything. A document or a permission is written with `si:` and which one it is. If it isn't there, the word is taken out.
- [ ] **(warns)** If the word is negated ("no es apta para alimentos", not food-safe), the sentence says what it has to say.
- [ ] Those words aren't in `caracteristicas`, `garantia`, the variants' options and titles, or the alt texts either.
- [ ] **(by eye)** The same promise isn't made in other words.
- [ ] **(by eye)** The document backs up exactly that. A test report for something else doesn't work.
- [ ] **(by eye)** The text doesn't imply the same thing in other words.
- [ ] **`texto_prohibido`:** no word, symbol, or group from the list appears (links, phone numbers, emails, and the others in `formato_de_reglas.md`, section 3). Whole words are searched, ignoring capitals and accents.
- [ ] **(by eye)** There's no disguised link or email, like "arroba" (at) or "punto com" (dot com).
- [ ] **`lista_de_valores`:** the value is one from the list, written the same way.
- [ ] **`formato_de_dato`:** the number or the code is written the way the platform asks.
- [ ] **(by eye)** The price in the `variantes` table is written that way too. There, the program only looks at the format of the codes.

### Step 5. Are the codes right?

- [ ] **Fixed check.** `codigo_de_barras` is the sheet's, digit by digit, and the last digit works out (calculation below). If the sheet says `no_tiene`, so does the listing. The same goes for each variant's code.
- [ ] **(warns)** The code has one of the known lengths. If not, the program can't do the calculation: look at the platform's rule.
- [ ] **(by eye)** If the sheet has a code and the platform has that field, the listing doesn't leave it out or say `no_aplica`.
- [ ] **Fixed check.** Each variant has its own `codigo_propio` and no two are the same.
- [ ] **(by eye)** No two variants have the same barcode either, if the platform asks for one per variant.

**Calculating the last digit.** Write it out in full; don't do it in your head:

1. Set aside the last digit. It's the one to verify.
2. With the others, from right to left, multiply the first by 3, the second by 1, the third by 3, and so on to the end.
3. Add everything up.
4. What's needed to reach the next multiple of ten has to equal the last digit. If the sum already ends in 0, the last digit is 0.

> MADE-UP EXAMPLE: 2001234567893. The last digit is 3. The others, from right to left, add up to 27 + 8 + 21 + 6 + 15 + 4 + 9 + 2 + 3 + 0 + 0 + 2 = 97. It takes 3 to reach 100: it's right. This is only to practice the calculation: Google doesn't accept codes that start with 2 (GG-69).

Google requires that last digit to be correct ([GTIN](https://support.google.com/merchants/answer/6324461?hl=en), 24-dic-2026).

This calculation is `sin_confirmar`: we haven't noted the official page that explains it yet.

**If it doesn't work out,** go over the calculation. If it still doesn't, ask the person to read the code on the packaging again, and the row becomes `FALTA`. Never change a digit to make it work.

### Step 6. Does it fit the length?

Find each field's rule and compare it with the length of the text.

| `tipo` | What's counted |
|---|---|
| `max_caracteres`, `min_caracteres` | Letters, numbers, punctuation, and spaces |
| `max_palabras`, `min_palabras` | Words |
| `max_bytes`, `min_bytes` | Bytes: accented letters and ñ take up more than the others |
| `max_caracteres_total` | The sum of all the parts of the field, like the bullets |
| `max_cantidad`, `min_cantidad` | How many bullets, tags, variants, or photos there are |

The program counts the four things in the last row, and also features, videos, and alt texts. It also measures the title and the codes of each variant. Other quantities, and the length of anything else that goes in a table, are left under `PARA MIRAR A MANO`.

- [ ] Each text is within its maximum and its minimum.
- [ ] **(by eye)** If it had to be shortened, it still says what sets the product apart and no word was cut off.
- [ ] **(warns)** The `largo` line gives the text's actual length.
- [ ] **(by eye)** No text to paste was left without its `largo` line. It also gives the limit, the rule's `id`, and the level if it isn't `oficial`. The program doesn't look at any of that.
- [ ] **(by eye)** `largo_contado_por` tells the truth: `programa` if it ran, `ia` if not.
- [ ] **If an AI counted without a program,** the text stayed below the limit with the margin in `publicacion.md`, section 3, and the person received this warning: "I counted the length myself; it's worth checking the number your screen shows."

**To count without a program:** write down how many letters each word has, add them up, and add the spaces and the punctuation. Count twice. If the results don't match, count again. A person can paste the text into a word processor, which shows the number.

### Step 7. Do the photos work?

- [ ] **Fixed check.** `foto_1` isn't `hecha_con_ia`, in the listing or in the sheet.
- [ ] **(by eye)** Each photo's `origen` is true. The program believes what's written.
- [ ] **(warns)** `foto_1` isn't a rendering either: it doesn't replace the real photo. The program notices only if `que_muestra` says "render".
- [ ] If the platform asks for one photo per variant, each row of `variantes` names one that's already there. On the other platforms **(warns)** if the photo it names is `FALTA`.
- [ ] The number of photos, counting the main one, is within what the platform accepts.
- [ ] The file's dimensions, proportions, format, and size meet the `foto_` rules. They're checked in the file's data, not by looking. If it didn't have the files, the program believes what `medida` says. If that wasn't possible, `medida` says `sin_medir` and it goes as an AVISO.
- [ ] **(by eye)** The photo also meets the `obligatoria` rules the program doesn't measure, like the background or how much the product fills. If it doesn't, `archivo` becomes `FALTA` and another one is requested, as `publicacion.md` says, section 3. If the rule is `recomendada`, is `sin_confirmar`, or isn't in force yet, it's an AVISO.
- [ ] **(warns)** Each photo is in the sheet, with the same `origen`. None has `no:` in `se_usa` or is `ajena`. If that happens, the photo is changed, even if the program lets it through.
- [ ] **(by eye)** The photo is true to the product: same shape, color, texture, and quantity. Put the real photo next to it, especially if it was retouched or made with AI. If anything changed, it isn't used.
- [ ] **(by eye)** It shows the variant it says and matches `que_muestra`, `que_incluye`, and `cantidad`. If something that isn't included can be seen, it's in `no_incluye`.

### Step 8. Does AI use have to be disclosed?

- [ ] Look at the platform's `aviso_ia` rules. They depend on `textos_hechos_por`, on each photo's `origen`, and on `persona_en_la_foto`.
- [ ] The disclosure is where the rule asks for it: in the file, in a field, or on the screen.
- [ ] **(warns)** If it goes inside the file and the file can't be opened to verify it, it's an AVISO.
- [ ] **(by eye)** The block's `aviso_ia` line says what has to be marked. If the disclosure goes on the screen, the program only sees that the line isn't empty.
- [ ] **(by eye)** If the platform has no `aviso_ia` rule, say that we didn't find one. Don't say it's allowed.

### Step 9. What's left to check on the screen?

- [ ] **(by eye)** Each `a_mano` rule that counts: read it and compare. If it can't be verified from the chat, it's an AVISO. The program gathers them under `PARA MIRAR A MANO`, each one only once: if it's about the photos, look at it in all of them.
- [ ] **(by eye)** Each `segun_la_categoria` rule: the person looks at the number on their screen. The program uses the one in the table and, if the text fits, says nothing.
- [ ] **(by eye)** The fields are in the order of the screen (section 5 of the platform's file).

### Step 10. Only if importing with a spreadsheet

Almost all of this step is **(by eye)**. The program warns if the `para_importar` section is missing, names the `planilla` rules without verifying them, and, where a rule asks for the link to each photo (Google, `GG-27`), checks that it's in the sheet and in the spreadsheet.

- [ ] The headers are those of the spreadsheet the person downloaded, written the same way and in the same order. There are no new columns. Columns can be missing only if that platform's file allows it. On Shopify, the ones that don't change can be removed, except the ones named in section 4 of `shopify.md`. If they didn't download any, for Google they're the ones in section 5 of `google.md` and for Shopify the ones in section 4 of `shopify.md`.
- [ ] The rules with `planilla` in `campo` are met.
- [ ] Only the rows of the products worked on changed, and `para_importar` says how many.
- [ ] The original spreadsheet, if there was one, is untouched. The filled-in one has a different name.
- [ ] If the platform allows it, the new items go in as drafts or hidden.

## 5. How to note it and how to close

One line for each thing that doesn't comply. The fixed checks have no `id`.

```
result · id · field · what happens · what was done
```

MADE-UP EXAMPLE:

```
ERROR · fixed check · titulo · it says 14 cm and the sheet says 12 cm · corrected
AVISO · (rule id) · titulo · the limit is unconfirmed · goes in confirmar_antes_de_pegar
```

1. **After correcting, repeat the list from step 1.** A corrected text can run too long or bring in a new fact.
2. **If an ERROR can't be fixed without the person,** the fact becomes `FALTA` in the sheet and you ask. If it's a photo that works on other platforms, the sheet doesn't change: it becomes `FALTA` only in this listing.
3. **Set the status.** The program says which one applies, and gives an ERROR if the written one promises more. If two apply, the first one wins:
   - `FRENADA`: something stops it.
   - `FALTA_UN_DATO_TUYO`: a required fact or field is missing, or a photo that meets what the platform requires.
   - `LISTA_PARA_PEGAR`: nothing stops it, nothing is missing, no ERROR is left, and the **(by eye)** items are done. It can have warnings.
4. **(by eye) Fill in the listing's closing sections:** `falta` and `confirmar_antes_de_pegar`, or `motivo_del_freno`. If there's nothing to put, `nada`.
5. **(by eye) Update its row** in the tracking sheet: `estado`, `faltantes`, `avisos`, and `fecha_de_armado`.
6. **Tell the person what couldn't be verified.** Passing this check doesn't mean the platform will accept it or that it will sell more.
