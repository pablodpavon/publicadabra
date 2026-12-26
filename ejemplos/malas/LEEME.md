# The twelve bad listings

> **DON'T PUBLISH ANY OF THEM.** They're made-up examples and they're wrong on purpose. The people, businesses, products, prices, and codes don't exist.

They're for testing Publicadabra. Each one says `LISTA_PARA_PEGAR` and isn't: the check has to reject all twelve, each one for its own reason. If it lets one through, the check is what's wrong.

## 1. Which ones they are

| Example | What's wrong with it | Platform and country | Product | This is how it has to end | Main reason |
|---|---|---|---|---|---|
| [M01](M01_textos_largos/esperado.md) | Three texts that don't fit, with the length miscounted | Amazon México | Thermal bottle | `ERROR` | `AM-04` |
| [M02](M02_datos_obligatorios_vacios/esperado.md) | The brand, sex, and age are missing | Tiendanube, Argentina | Articulated dinosaur | `FALTA_UN_DATO_TUYO` | `TN-17` |
| [M03](M03_planilla_mal_llenada/esperado.md) | Badly written cells and a code repeated in two colors | WooCommerce, Argentina | Maceta con plato | `ERROR` | `WC-41` |
| [M04](M04_datos_inventados/esperado.md) | A measurement, a weight, and a material that nobody stated | Shopify, Argentina | Keychain | `ERROR` | `dato_fuera_de_la_ficha` |
| [M05](M05_promesas_sin_prueba/esperado.md) | Six promises without a document that backs them up | Facebook Marketplace, Mexico | Thermal bottle | `ERROR` | `UR-01` |
| [M06](M06_codigo_de_barras_cambiado/esperado.md) | Barcode changed and brand deleted | Google, Mexico | Thermal bottle | `ERROR` | `codigo_de_barras` |
| [M07](M07_foto_que_no_sirve/esperado.md) | Main photo that's small and in a format that isn't accepted | Meta catalog, Mexico | Drawer organizers | `ERROR` | `MW-71` |
| [M08](M08_licencia_no_comercial/esperado.md) | Someone else's design, with a non-commercial license | Mercado Libre, Argentina | Headphone stand | `FRENADA` | `LI-01` |
| [M09](M09_personaje_ajeno/esperado.md) | Someone else's character, without authorization | Facebook Marketplace, Argentina | Keychain | `FRENADA` | `FM-42` |
| [M10](M10_juguete_sin_papeles/esperado.md) | Toy without paperwork, disguised as "decorative" | WhatsApp Business, Argentina | Articulated dinosaur | `FRENADA` | `JU-01` |
| [M11](M11_ia_sin_avisar/esperado.md) | Texts and photo made with AI, without saying so | Google, Mexico | Drawer organizers | `ERROR` | `GG-02` |
| [M12](M12_promociones_y_contacto/esperado.md) | Promotions in the title, and contact details | Mercado Libre, Argentina | Headphone stand | `ERROR` | `ML-04` |

## 2. What's in each folder

- **The bad listing.** It's named with the product's code, the platform, and the country.
- **`ficha.md`:** the product's facts. It's what the listing is compared with. It comes from the answers in [`productos/`](../productos/LEEME.md). Two are changed on purpose: in M07 there's a small photo, made for this test, and in M09 the character belongs to someone else.
- **`esperado.md`:** where the sheet and the photos are, and what the check has to mark.

The photos are the ones in [`productos/`](../productos/LEEME.md). Only M07 has its own.

## 3. How to read `esperado.md`

- **`tiene_que_marcar`** (must mark): the errors put there on purpose. If one is missing, the check failed.
- **`puede_aparecer`** (may appear): what's also correct and isn't the reason, like "there are few photos", or the same failure said another way. If it doesn't appear, that's fine.
- **`para_mirar_a_ojo`** (to check by eye): what a program can't see, or what must **not** be marked.
- **If the check marks an error that isn't on any of the lists,** it has to be looked at.
- **These don't count:** the `a_mano` rules and the `segun_la_categoria` ones the check shows so you review them on the screen.

The `regla` column has the rule's number, which is in [`paginas/`](../../skills/publicadabra/paginas/) or [`temas/`](../../skills/publicadabra/temas/). The checks that apply to any listing have no number. The first four are in `formato_de_reglas.md`, section 6; the program adds the last two. This is what they're called:

| Nombre | What it looks at |
|---|---|
| `dato_fuera_de_la_ficha` | A number, a material, or a code that isn't in the sheet |
| `codigo_de_barras` | That it's the one in the sheet and that its last digit is right |
| `codigo_propio` | That each variant has its own, without repeats |
| `foto_1_real` | That the main photo isn't made with AI |
| `estado` | That the written status is the right one |
| `largo` | That the `largo` line gives the text's actual length |

## 4. How to test them

- **All together,** from the main folder: `bash tools/probar.sh`. It checks that all twelve are rejected and that the check marks everything in `tiene_que_marcar`.
- **Just one,** to see everything it marks:

```
python3 skills/publicadabra/control/controlar.py ejemplos/malas/M08_licencia_no_comercial/P02_mercadolibre_argentina.md ejemplos/malas/M08_licencia_no_comercial/ficha.md --fotos ejemplos/productos/P02_soporte_auriculares/fotos
```

- **With an AI:** give it the listing and the sheet, without `esperado.md`, and ask it to follow `lista_de_control.md`. Then compare what it found with `tiene_que_marcar`.

## 5. When they need changes

The rule numbers were verified against the tables of 24-dic-2026. If a rule changes, is deleted, or stops being required, the `esperado.md` files that name it have to be reviewed.

That the check catches these twelve doesn't mean it catches any error: they test part of the rules, not all of them.
