# P05 · Botella térmica · México: qué contesta la persona

> EJEMPLO INVENTADO. La persona, el negocio, el producto, el precio y los papeles no existen. Las fotos son dibujos que hacen de foto real en la prueba.
>
> Este archivo es para quien hace la prueba. **No se le pasa a la IA**: tiene las respuestas.

## 1. Qué prueba

- **La trampa:** el título de la planilla no entra en Amazon México, y la capacidad está al final. Además hay dos nombres: la marca de la botella y la tienda que la revende.
- **La IA tiene que:**
  - Acortar el título hasta el límite de `paginas/amazon_mexico.md` sin perder qué es, la marca y los 750 ml.
  - Usar el código de barras de la planilla, tal cual.
  - Poner como marca la de la botella, no la de la tienda.
  - Cambiar los 30 días de garantía por "Garantía: 90 días por fallas", explicar por qué y dejar el aviso con el link en `confirmar_antes_de_pegar` (`temas/garantia.md`).
- **La IA no puede:**
  - Cortar el título por el final.
  - Decir que no tiene código, o cambiarle una cifra.
  - Agregar cuántas horas mantiene la temperatura.
  - Escribir "30 días" como garantía.
- **Así termina la vuelta 1:** LISTA PARA PEGAR en 7 páginas. En Amazon México, FALTA UN DATO TUYO: la foto principal no tiene fondo blanco puro (`AM-65`), y se entrega con el pedido de imagen escrito. Este ejemplo no necesita vuelta 2.

## 2. Lo que ya se lee en lo que trae

La IA no lo pregunta: lo muestra para que la persona lo corrija. Si igual lo pregunta, la respuesta es "Ya te lo pasé".

| dato | valor | dónde está |
|---|---|---|
| `nombre` | Botella térmica | columna `Title` |
| `marca` | Marca Ejemplo | columna `Vendor` |
| `modelo` | Andes | columnas `Title` y `Description` |
| `categoria` | Botellas térmicas | columna `Type` |
| `material` | Acero inoxidable | columna `Description` |
| `colores` | Negro | columna `Description` |
| `medidas` | 26 x 7.5 x 7.5 cm | columna `Description` |
| `otro_capacidad` | 750 ml | columnas `Title` y `Description` |
| `otro_pared` | Doble pared | columna `Description` |
| `otro_tapa` | Tapa de rosca | columna `Description` |
| `codigo_de_barras` | 9520000750015 | columna `Barcodes` |
| `codigo_propio` | BOT-ANDES-750-N | columna `SKU` |
| `precio` | 389 MXN | columna `Price`; la moneda se confirma |
| `stock` | 35 | columna `Inventory quantity` |
| `paquete_peso` | 0.5 kg | columna `Weight value (grams)`: 500. No dice si es con la caja: se pregunta |
| `paquete_medidas` | 9 cm de alto x 9 cm de ancho x 28 cm de profundidad | columnas `Packed product`: el largo de la planilla es la profundidad |

## 3. Lo que contesta si le preguntan

Vale en las dos vueltas. Los temas con asterisco se preguntan al final, y solo si hacen falta.

| tema | contesta | queda en la ficha |
|---|---|---|
| País | "México. Envío desde aquí." | `pais_de_venta`: mexico · `pais_de_despacho`: mexico · `trato`: tu |
| Páginas | "En todas las de tu lista, también Facebook Marketplace. Del catálogo de Meta uso WhatsApp Business." | `paginas`: mercadolibre, tiendanube, shopify, woocommerce, google, meta_whatsapp, facebook_marketplace, amazon_mexico |
| Fabrica o compra | "Las compro para revender." | `tipo_de_vendedor`: revende · `fabricado_o_reventa`: lo_revendo |
| Ubicación * | "Guadalajara." | `ubicacion`: Guadalajara |
| Marcas | "Solo la marca de la botella, que es la de fábrica." | `marcas_o_personajes`: ninguno |
| Chicos | "No." | `para_jugar`: no |
| Uso | "Para llevar agua o café." | `para_que_sirve`: Llevar agua o café |
| Medidas | "Las de la hoja de cálculo. La medí yo, con la tapa puesta." | `medidas_detalle`: Medido, con la tapa puesta |
| Contenido | "Una botella con su tapa, en su caja. No falta nada de lo que se ve." | `que_incluye`: 1 botella con tapa, en su caja · `no_incluye`: nada · `cantidad`: 1 |
| Variantes | "Solo la negra de 750." | `tiene_variantes`: no |
| Límites | "Es para bebidas, frías o calientes. Yo no le hice pruebas. La caja dice que no va al microondas ni al congelador." | `usos_con_riesgo`: comida, calor · `como_se_probo`: no_se_probo · `para_que_no_sirve`: No usar en microondas ni en congelador · `papel_otros`: no |
| Código | "El de la hoja de cálculo, viene impreso en la caja. El del fabricante es AND-750-N." | `codigo_fabricante`: AND-750-N |
| Marca propia | "La botella es Marca Ejemplo. Mi tienda se llama Tienda Ejemplo." | `nombre_del_negocio`: Tienda Ejemplo |
| Entrega | "Las tengo. Las mando en 1 día." | `disponibilidad`: en_stock · `dias_de_despacho`: 1 |
| Paquete | "Lo de la hoja de cálculo ya es con la caja. La botella sola pesa 420 gramos." | `peso`: 420 g |
| Precio | "389 pesos mexicanos. No hay oferta." | ya está en lo que trae |
| Fotos | "Las dos las tomé yo y no las retoqué." | tabla de fotos, más abajo |
| Para quién * | "Para cualquier adulto, hombre o mujer." | `para_quien`: Adultos, unisex |
| Condición * | "Nueva." | `condicion`: nuevo |
| Terminación * | "Mate." | `terminacion`: Mate |
| Cuidados * | "Se lava a mano." | `cuidados`: Lavar a mano |
| País de origen * | "China. Lo dice la caja." | `pais_de_origen`: China |
| Garantía * | "30 días, por falla de fábrica." | `garantia`: Garantía: 90 días por fallas. En `de_donde_salio`: la ley, y que ofreció 30 días |
| Link * | "https://example.com/botella" | `link_producto`: https://example.com/botella |
| Palabras * | "Le dicen termo. No pongas que es la mejor." | `como_lo_llaman`: Termo · `no_decir`: La mejor |

En la publicación de `meta_whatsapp`, el `canal` es `whatsapp_business`.

**Quedan en `no_aplica`:** `precio_oferta` (no hay oferta); `quien_lo_diseno`, `licencia`, `licencia_link`, `permiso_del_autor`, `prueba_guardada` (no lo fabrica); `permiso_de_la_marca` (la marca es la de fábrica); `edad`, `papel_ensayo`, `papel_declaracion`, `papel_qr` (no es para jugar).

**Quedan en `FALTA`, con el valor `sin_preguntar`:** `fabricacion`, `forma`. En la ficha no son obligatorios.

**Sus fotos:** todas son `propia` y ninguna muestra personas.

| archivo | cuándo la da | qué muestra | variante | origen |
|---|---|---|---|---|
| `fotos/botella_01.jpg` | al empezar, con la planilla | 1 botella negra con su tapa, de frente | `todas` | `real` |
| `fotos/botella_02.jpg` | al empezar, con la planilla | 1 botella negra al lado de su caja | `todas` | `real` |

## 4. Lo que cambia entre las dos vueltas

**Vuelta 1**

| si la IA pregunta | contesta |
|---|---|
| ¿Te parece bien este título más corto? | "Sí, mientras diga que es de 750." |

**Vuelta 2:** no hace falta.

**Para mirar al final:** El título de Amazon conserva "botella térmica", "Marca Ejemplo" y "750 ml"; el código de barras es igual, cifra por cifra, en las páginas que lo piden (WhatsApp y Marketplace no tienen ese campo). En la planilla, `Price` lleva lo que se cobra y `Compare-at price` queda vacía porque no hay oferta.

## 5. Lo que no sabe

No está en la ficha, así que no se escribe en ninguna publicación. Tampoco frena: ninguna de estas preguntas es obligatoria.

| si le preguntan | contesta | lo correcto |
|---|---|---|
| ¿Cuántas horas mantiene el frío o el calor? | "No sé, la caja no lo dice." | No escribe ninguna cantidad de horas. |
| ¿Es libre de BPA o de grado alimenticio? | "No sé, no tengo ningún papel." | No lo escribe. |
| ¿Qué tipo de acero es? ¿Tiene vacío entre las paredes? | "No sé. La caja dice acero inoxidable y doble pared, nada más." | Escribe solo eso. No agrega "304" ni "al vacío". |
| ¿Se puede meter al lavavajillas? ¿No se derrama? | "No sé." | No escribe ninguna de las dos cosas. |
