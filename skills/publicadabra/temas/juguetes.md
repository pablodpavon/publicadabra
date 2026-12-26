# Toys

For anything sold for kids to play with, 3D printed or not. In Argentina, without the paperwork the rule requires, the listing is stopped. We didn't look into what the other countries require.

This isn't legal advice: it's what we read in each source, with its link and its date.

## 1. Rule table

The format is in `plantillas/formato_de_reglas.md`.

| id | campo | tipo | valor | exigencia | pais | alcance | regla | nivel | rotulo | fuente | leido | rige_desde |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JU-01 | papel_ensayo | freno | falta | obligatoria | argentina | cuando:para_jugar_menor_de_14 | A toy for children under 14 needs a laboratory test report or a certificate. That this covers someone who prints it at home is our reading | oficial | confirmada_en_la_fuente | [Resolución 313/2025](https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-313-2025-416329/texto) | 24-dic-2026 | |
| JU-02 | papel_declaracion | freno | falta | obligatoria | argentina | cuando:para_jugar_menor_de_14 | The manufacturer or importer signs a sworn declaration of conformity, and whoever resells must have a copy | oficial | confirmada_en_la_fuente | [Resolución 313/2025](https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-313-2025-416329/texto) | 24-dic-2026 | |
| JU-03 | papel_qr | freno | falta | obligatoria | argentina | cuando:para_jugar_menor_de_14 | Each toy, or its packaging, carries a seal with a QR code that shows the documentation. Resolution 313/2025 requires it, and this page explains the QR code | oficial | confirmada_en_la_fuente | [marcado de conformidad](https://www.argentina.gob.ar/servicio/marcado-de-conformidad) | 24-dic-2026 | |
| JU-04 | todos_los_textos | palabra_con_prueba | `apto para niños`, `apta para niños`, `aptos para niños`, `aptas para niños`, `apto para chicos`, `apta para chicos`, `aptos para chicos`, `aptas para chicos`, `apto para bebés`, `apta para bebés`, `aptos para bebés`, `aptas para bebés` pide papel_ensayo | recomendada | todos | todos | You only say that something is suitable for kids if a test report or certificate backs it up | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |

- **`seguro` and `certificado` also need a document.** They're in `usos_con_riesgo.md` (UR-03), because they apply to any product.
- **A test report isn't a certificate.** If the person has a test report, the text says they have a test report. If they have a certificate, it's noted in `papel_ensayo` and also in `papel_otros`.
- **Saying who it's for doesn't need a document:** "Dinosaurio articulado para chicos desde 4 años" (articulated dinosaur for kids from 4 years old; made-up example) is a description. The age comes from the sheet.

## 2. When it's stopped

All three things have to be true: it's sold in Argentina, it's for play (`para_jugar` is `si`), and the age starts before 14. Then all three documents are needed. If one of them is `no`, it's `FRENADA`.

The questions are in `preguntas.md`, topic Kids, and they go before writing anything. If the person doesn't say the age, the listing stays at `FALTA_UN_DATO_TUYO`: without the age, you can't tell whether the rule covers it.

**What the rule considers a toy:** something designed for children under 14 to play with ([Resolution 313/2025](https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-313-2025-416329/texto), read on 24-dic-2026). Left out, among others:

- party decorations that only decorate;
- items for kids that aren't offered for play;
- collectibles, if they meet two conditions at once: they aren't for play, and they say in plain sight that they're for collectors aged 14 or over.

**To clear it, the AI never suggests:**

- calling it "decorative" or "collectible";
- raising the age to 14;
- taking out the word "toy" and selling the same thing.

A label doesn't change what the product is for (our reading). If the person asks to change `para_jugar` to `no`, the AI asks: "What does the buyer use it for?" If it's for play, it stays `si`.

## 3. What the rule requires in Argentina

It comes from [Resolution 313/2025](https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-313-2025-416329/texto) and the official pages linked below, read on 24-dic-2026. The part about the test report was read in a copy (section 5).

| Document | What it is | Sheet fact |
|---|---|---|
| Test report or certificate, either one | An accredited external laboratory does the test, and it expires after a year. One test can cover a family: same plant, material, age, function, scale, and type of test | `papel_ensayo`: `si:` and the number |
| Sworn declaration of conformity | Signed by whoever makes or imports it | `papel_declaracion`: `si:` and the date |
| Seal with a QR code | On each toy or its packaging. [It doesn't require prior registration](https://www.argentina.gob.ar/servicio/marcado-de-conformidad) | `papel_qr`: `si:` and where it is |

- **The procedure** requires a CUIT (tax ID), a level 2 clave fiscal (tax agency login), and an account on Trámites a Distancia. The test report or certificate is submitted when the agency asks for it ([procedure page](https://www.argentina.gob.ar/servicio/garantizar-la-calidad-y-seguridad-de-los-productos-de-consumo), read on 24-dic-2026).
- **The rule also covers** small parts, edges, substances, warnings in Spanish, and labeling. The laboratory or the agency reviews that, not the AI.
- **If the test report has expired,** `papel_ensayo` goes back to `no`.
- **If the person resells,** the manufacturer or importer does the paperwork: they ask whoever sold it to them. The rule asks the reseller to have the copy of the sworn declaration; asking for the test report number too is our own advice. If they imported it, the paperwork is up to them.

**What about someone who prints at home?** The rule binds "fabricantes e importadores" (manufacturers and importers), with no minimum number of units. We didn't find an exception for handmade toys. Our reading is that it covers them. The Dirección Nacional de Reglamentos Técnicos confirms that, not us.

## 4. What the AI says

These texts are for the person, in English.

**When it's stopped:**
> If what you sell in Argentina is for children under 14 to play with, Resolution 313/2025 requires a test report or certificate, a sworn declaration, and a mark with a QR code. We didn't find an exception for people who make them at home. Check with the Dirección Nacional de Reglamentos Técnicos before publishing it as a toy.
>
> You're missing: (the ones that are `no`). I'll keep the sheet as it is. When you have them, send me the details and I'll put the listing together. Shall we go on with another product?

**In Mexico, Chile, Colombia, Peru, and Uruguay:**
> We didn't look into what paperwork your country requires to sell toys. Find out before publishing. I'll write the text for you, but I won't say that it's safe or suitable for kids without a document that backs it up.

## 5. What we couldn't verify

- **Whether it covers someone who prints at home:** no text we read mentions 3D printing or people who make things at home.
- **The table that requires the test:** on the official site it's an image. We read it in the [importers' chamber's copy](https://www.cira.org.ar/wp-content/uploads/anexo_7438239_3.pdf).
- **Whether it's still the same:** a [provision from 31-ago-2026](https://www.boletinoficial.gob.ar/detalleAviso/primera/346609/20260831) applies it, and we didn't find that it was repealed. We didn't go through the entire Boletín Oficial (official gazette).
- **How much a test costs and how long it takes:** we didn't look into it.
- **The other five countries:** they weren't looked into. If there's no rule here, that doesn't mean one doesn't exist.
