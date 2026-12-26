# Tracking sheet

It shows at a glance what's ready, what's missing, and what's already uploaded. It has one row per product and platform.

The AI fills it in every time it puts together or corrects a listing. The person writes the last three columns. The keys are fixed: they have no accents or spaces and are never translated.

## 1. Columns

Always these, with these names and in this order:

| Column | What goes in it | Who fills it in | Required | Example |
|---|---|---|---|---|
| `producto` | The sheet's code | AI | yes | `P01` |
| `nombre` | The `nombre` from the sheet | AI | yes | Maceta con plato |
| `pagina` | Same as in the listing | AI | yes | `mercadolibre` |
| `canal` | Same as in the listing, or `no_tiene` | AI | yes | `no_tiene` |
| `pais` | Same as in the listing | AI | yes | `argentina` |
| `estado` | The listing's: `LISTA_PARA_PEGAR`, `FALTA_UN_DATO_TUYO`, or `FRENADA` | AI | yes | `FALTA_UN_DATO_TUYO` |
| `faltantes` | Sheet keys that are missing or that would clear what's stopping it, separated by commas. If there are none, `nada` | AI | yes | `medidas_detalle` |
| `avisos` | `id` of the rules to confirm on the screen, separated by commas. If there are none, `nada` | AI | yes | `ML-01` |
| `fecha_de_armado` | The date of the listing's latest version | AI | yes | `(today's date)` |
| `fecha_de_carga` | Day the person published it. Empty until then | person | no | `(fecha)` |
| `visitas_antes` | Visits to the old listing and in how many days. If it's new, `no_aplica` | person | no | 40 in 30 days |
| `visitas_despues` | Visits since it was uploaded, over the same number of days | person | no | 55 in 30 days |

- **A row never repeats:** `producto`, `pagina`, `canal`, and `pais` together identify it. If the listing is corrected, its row is updated.
- **`fecha_de_carga` is filled in only if `estado` is `LISTA_PARA_PEGAR`.**
- **Visits are for comparing; they don't prove the cause:** they also change with price, season, or advertising.
- **It never carries** customer data, orders, or passwords.
- **To open it in Excel or Google Sheets,** the AI delivers it as a CSV file, with the same columns in the first row.

## 2. Example

> MADE-UP EXAMPLE: the products and the visit numbers were invented to show the format.

| producto | nombre | pagina | canal | pais | estado | faltantes | avisos | fecha_de_armado | fecha_de_carga | visitas_antes | visitas_despues |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P01 | Maceta con plato | mercadolibre | no_tiene | argentina | FALTA_UN_DATO_TUYO | medidas_detalle | ML-01 | (today's date) | | | |
| P02 | Soporte de auriculares | mercadolibre | no_tiene | argentina | FRENADA | permiso_del_autor | nada | (today's date) | | | |
| P03 | Organizador de cajón | woocommerce | no_tiene | argentina | LISTA_PARA_PEGAR | nada | nada | (today's date) | (date) | 40 in 30 days | 55 in 30 days |
