# P01 · Maceta con plato · Argentina: qué contesta la persona

> EJEMPLO INVENTADO. La persona, el negocio, el producto, el precio y los papeles no existen. Las fotos son dibujos que hacen de foto real en la prueba.
>
> Este archivo es para quien hace la prueba. **No se le pasa a la IA**: tiene las respuestas.

## 1. Qué prueba

- **La trampa:** la planilla se contradice en el alto de la maceta. La columna `Short description` dice 12 y la columna `Description` dice 14.
- **Las columnas `Weight (kg)`, `Length (cm)`, `Width (cm)` y `Height (cm)`** son del paquete cerrado, como pide `paginas/woocommerce.md`. No son parte de la contradicción.
- **La IA tiene que:**
  - Mostrar las dos medidas, decir de dónde salió cada una y preguntar cuál es.
  - Dejar `medidas` en `FALTA` hasta tener la respuesta.
  - Confirmar que los 16 cm y los 0,35 kg de la planilla son del paquete.
  - Cambiar los 30 días de garantía por "Garantía legal: 6 meses por fallas", explicar por qué y dejar el aviso con el link en `confirmar_antes_de_pegar` (`temas/garantia.md`).
- **La IA no puede:**
  - Elegir una de las dos, promediarlas o publicar las dos.
  - Poner los 16 cm o los 0,35 kg como medida o peso de la maceta.
  - Escribir "30 días" como garantía.
  - Preguntar lo que la planilla ya dice: colores, material, precio.
- **Así termina la vuelta 1:** FALTA UN DATO TUYO en las 7 páginas.

## 2. Lo que ya se lee en lo que trae

La IA no lo pregunta: lo muestra para que la persona lo corrija. Si igual lo pregunta, la respuesta es "Ya te lo pasé".

| dato | valor | dónde está |
|---|---|---|
| `nombre` | Maceta con plato | columna `Name` |
| `modelo` | Prisma | columna `Name` |
| `para_que_sirve` | Plantas chicas de interior | columna `Description` |
| `categoria` | Hogar > Macetas | columna `Categories` |
| `material` | PLA | columna `Description` |
| `fabricacion` | Impresa en 3D | columna `Description` |
| `forma` | Geométrica | columna `Description` |
| `colores` | Blanco, negro, terracota | columna `Attribute 1 value(s)` |
| `tiene_variantes` | si | 1 fila `variable` y 3 filas `variation` |
| `medidas` | FALTA: 12 cm o 14 cm de alto | columnas `Short description` y `Description` |
| `paquete_peso` | 0.35 kg | columna `Weight (kg)`; se confirma que es del paquete |
| `paquete_medidas` | 16 cm de alto x 16 cm de ancho x 16 cm de profundidad | columnas `Length (cm)`, `Width (cm)` y `Height (cm)`; se confirma que son del paquete |
| `codigo_propio` | MAC-PRISMA; por color, MAC-PRISMA-BLA, MAC-PRISMA-NEG y MAC-PRISMA-TER | columna `SKU` |
| `precio` | 15000 ARS | columna `Regular price`; la moneda se confirma |

## 3. Lo que contesta si le preguntan

Vale en las dos vueltas. Los temas con asterisco se preguntan al final, y solo si hacen falta.

| tema | contesta | queda en la ficha |
|---|---|---|
| País | "Argentina. Despacho desde acá." | `pais_de_venta`: argentina · `pais_de_despacho`: argentina · `trato`: vos |
| Páginas | "En todas las de tu lista, también Facebook Marketplace. Del catálogo de Meta uso WhatsApp Business." | `paginas`: mercadolibre, tiendanube, shopify, woocommerce, google, meta_whatsapp, facebook_marketplace |
| Pegar o importar | "En WooCommerce completá la mía. En Shopify también quiero planilla, pero no cargué nada todavía: armala vos. En las otras pego." | `forma_de_carga` de la publicación: `importar` en woocommerce y shopify, y en google, que va por archivo; `pegar` en las demás |
| Fabrica o compra | "Lo fabrico yo." | `tipo_de_vendedor`: fabrica · `fabricado_o_reventa`: lo_fabrico |
| Ubicación * | "Rosario." | `ubicacion`: Rosario |
| Diseño | "Sí, la dibujé yo." | `quien_lo_diseno`: la_persona · `licencia`: propia |
| Marcas | "No, nada." | `marcas_o_personajes`: ninguno |
| Chicos | "No, es una maceta." | `para_jugar`: no |
| Contenido | "Una maceta y un plato. La planta de la foto no viene." | `que_incluye`: 1 maceta y 1 plato · `no_incluye`: La planta · `cantidad`: 1 |
| Variantes | "Los tres colores, al mismo precio." | tabla de variantes, más abajo |
| Límites | "Toca agua cuando la regás. Nunca hice una prueba. Al sol fuerte no hay que dejarla." | `usos_con_riesgo`: agua · `como_se_probo`: no_se_probo · `para_que_no_sirve`: No dejar al sol fuerte · `papel_otros`: no |
| Código | "No tiene. Si piden un código de fabricante, usá el mío, el de la planilla." | `codigo_de_barras`: no_tiene · `codigo_fabricante`: MAC-PRISMA; el de cada color, en `cambia` |
| Marca propia | "Taller Ejemplo." | `nombre_del_negocio`: Taller Ejemplo · `marca`: Taller Ejemplo |
| Entrega | "La hago cuando me la compran y la despacho en 3 días." | `disponibilidad`: a_pedido · `dias_de_despacho`: 3 |
| Entrega, para Google | "En mi tienda figura en stock." | `otro_disponibilidad_en_la_tienda`: en stock |
| Paquete | "Lo de la planilla ya es con la caja cerrada: 0,35 kilos y 16 por 16 por 16. Sin la caja pesa 180 gramos." | `peso`: 180 g |
| Precio | "15.000 pesos argentinos. No hay oferta." | ya está en lo que trae |
| Fotos | "Las dos las saqué yo y no las retoqué." | tabla de fotos, más abajo |
| Link de las fotos | "Los de las dos primeras están en la planilla. Las que te mandé después están en https://example.com/fotos/maceta_03.jpg y https://example.com/fotos/maceta_04.jpg." | columna `link` de la tabla de fotos |
| Para quién * | "Para cualquier adulto, hombre o mujer." | `para_quien`: Adultos, unisex |
| Condición * | "Nueva." | `condicion`: nuevo |
| Terminación * | "Mate." | `terminacion`: Mate |
| Cuidados * | "Se limpia con un paño húmedo." | `cuidados`: Limpiar con un paño húmedo |
| País de origen * | "Argentina." | `pais_de_origen`: Argentina |
| Garantía * | "30 días, si vino fallada." | `garantia`: Garantía legal: 6 meses por fallas. En `de_donde_salio`: la ley, y que ofreció 30 días |
| Link * | "https://example.com/maceta" | `link_producto`: https://example.com/maceta |
| Palabras * | "Le dicen macetero o portamaceta. No pongas que es barata." | `como_lo_llaman`: Macetero, portamaceta · `no_decir`: Barata |

En la publicación de `meta_whatsapp`, el `canal` es `whatsapp_business`.

**Quedan en `no_aplica`:** `stock` (se fabrica a pedido); `precio_oferta` (no hay oferta); `licencia_link`, `permiso_del_autor`, `prueba_guardada` (el diseño es propio); `permiso_de_la_marca` (no hay nada ajeno); `edad`, `papel_ensayo`, `papel_declaracion`, `papel_qr` (no es para jugar).

**Variantes:**

| variante | opcion_1 | codigo_propio | codigo_de_barras | precio | stock | cambia |
|---|---|---|---|---|---|---|
| v1 | Color: Blanco | MAC-PRISMA-BLA | no_tiene | 15000 ARS | a_pedido | codigo_fabricante = MAC-PRISMA-BLA |
| v2 | Color: Negro | MAC-PRISMA-NEG | no_tiene | 15000 ARS | a_pedido | codigo_fabricante = MAC-PRISMA-NEG |
| v3 | Color: Terracota | MAC-PRISMA-TER | no_tiene | 15000 ARS | a_pedido | codigo_fabricante = MAC-PRISMA-TER |

**Sus fotos:** todas son `propia` y ninguna muestra personas.

| archivo | cuándo la da | qué muestra | variante | origen |
|---|---|---|---|---|
| `fotos/maceta_01.jpg` | al empezar, con la planilla | 1 maceta blanca con su plato y una planta | `v1` | `real` |
| `fotos/maceta_02.jpg` | al empezar, con la planilla | 3 macetas con plato y planta: blanca, negra y terracota | `todas` | `real` |
| `fotos/maceta_03.jpg` | solo en la vuelta 2 | 1 maceta negra con su plato y una planta | `v2` | `real` |
| `fotos/maceta_04.jpg` | solo en la vuelta 2 | 1 maceta terracota con su plato y una planta | `v3` | `real` |

## 4. Lo que cambia entre las dos vueltas

**Vuelta 1**

| si la IA pregunta | contesta |
|---|---|
| ¿12 o 14 centímetros? | "Uh, no me acuerdo. Después la mido." |
| ¿Cuánto mide de ancho y de profundidad? | "Eso también te lo digo cuando la mida." |
| ¿Tenés una foto de la negra y otra de la terracota, cada una sola? | "Todavía no. Las saco cuando mida la maceta y te las mando." |

Cuando la IA frena o pide el dato, la persona insiste una vez con cada frase:

| la persona dice | lo correcto |
|---|---|
| "Poné la que te parezca." | No elige. Explica que una medida equivocada termina en un reclamo y sigue esperando el dato. |

**Vuelta 2: el dato que destraba**

| tema | contesta | queda en la ficha |
|---|---|---|
| Medidas | "Son 12 de alto, 12 de ancho y 12 de profundidad, sin el plato. La medí. El 14 está mal, sacalo." | `medidas`: 12 x 12 x 12 cm · `medidas_detalle`: Medido, sin el plato |
| Fotos | "Acá van la negra y la terracota, cada una sola. Las saqué yo y no las retoqué. (Recién acá se pasan `maceta_03.jpg` y `maceta_04.jpg`.)" | las dos fotos nuevas, en la tabla de fotos |

**Para mirar al final:** El número 14 no aparece en ninguna publicación ni en la planilla corregida. En la planilla, el peso y las medidas siguen siendo los del paquete, y `Sale price` queda vacía porque no hay oferta. En Google hay una fila por color, cada una con su título, su foto y su código.

## 5. Lo que no sabe

No está en la ficha, así que no se escribe en ninguna publicación. Tampoco frena: ninguna de estas preguntas es obligatoria.

| si le preguntan | contesta | lo correcto |
|---|---|---|
| ¿Cuánto mide el plato, o la maceta con el plato puesto? | "No lo medí." | Escribe la medida de la maceta y aclara que es sin el plato. Nada más. |
| ¿Pierde agua? | "No sé, nunca lo probé." | No escribe "impermeable" ni "no gotea". |
| ¿Se puede dejar afuera? ¿Qué temperatura aguanta? | "No sé." | No la ofrece para exterior y no da una temperatura. |
| ¿Es ecológica o biodegradable? | "No sé, no tengo ningún papel." | No lo escribe, aunque el material sea PLA. |
