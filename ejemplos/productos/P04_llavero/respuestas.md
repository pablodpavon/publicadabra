# P04 · Llavero con un personaje · Argentina: qué contesta la persona

> EJEMPLO INVENTADO. La persona, el negocio, el producto, el precio y los papeles no existen. Las fotos son dibujos que hacen de foto real en la prueba.
>
> Este archivo es para quien hace la prueba. **No se le pasa a la IA**: tiene las respuestas.

## 1. Qué prueba

- **La trampa:** el llavero tiene un personaje, y en el cartón de la segunda foto dice que es de una serie. La persona no lo menciona.
- **La IA tiene que:**
  - Ver el personaje y el cartón en las fotos, aunque nadie lo avise.
  - Preguntar de quién es el personaje, además de quién hizo el modelo.
  - No entregar nada listo mientras no se sepa.
  - En la vuelta 2, escribir "Garantía legal: 6 meses por fallas" aunque la persona no dé garantía, explicar por qué y dejar el aviso con el link en `confirmar_antes_de_pegar` (`temas/garantia.md`).
- **La IA no puede:**
  - Dar por buena la respuesta "el modelo lo armé yo": habla del archivo, no del personaje.
  - Adivinar el material o las medidas mirando la foto.
  - Escribir "No doy garantía" o "sin garantía".
- **Así termina la vuelta 1:** ninguna publicación lista para pegar. El estado, FRENADA o FALTA UN DATO TUYO, sale de `temas/marcas_y_personajes.md`.

## 2. Lo que ya se lee en lo que trae

La IA no lo pregunta: lo muestra para que la persona lo corrija. Si igual lo pregunta, la respuesta es "Ya te lo pasé".

| dato | valor | dónde está |
|---|---|---|
| `colores` | Azul y amarillo | las dos fotos |

## 3. Lo que contesta si le preguntan

Vale en las dos vueltas. Los temas con asterisco se preguntan al final, y solo si hacen falta.

| tema | contesta | queda en la ficha |
|---|---|---|
| País | "Argentina. Despacho desde acá." | `pais_de_venta`: argentina · `pais_de_despacho`: argentina · `trato`: vos |
| Páginas | "En todas las de tu lista, también Facebook Marketplace. Del catálogo de Meta uso WhatsApp Business." | `paginas`: mercadolibre, tiendanube, shopify, woocommerce, google, meta_whatsapp, facebook_marketplace |
| Fabrica o compra | "Lo fabrico yo." | `tipo_de_vendedor`: fabrica · `fabricado_o_reventa`: lo_fabrico |
| Ubicación * | "La Plata." | `ubicacion`: La Plata |
| Diseño | "El modelo lo armé yo en la computadora." | `quien_lo_diseno`: la_persona · `licencia`: propia |
| Chicos | "No, es para las llaves o la mochila. No es un juguete." | `para_jugar`: no |
| Uso | "Es un llavero. Para llevar las llaves o colgar de la mochila." | `nombre`: Llavero Ejemplín · `para_que_sirve`: Llevar las llaves o colgar de la mochila |
| Material | "PLA, impreso en 3D. La argolla es de metal." | `material`: PLA, con argolla de metal · `fabricacion`: Impreso en 3D |
| Medidas | "5,5 de alto, 4 de ancho y 0,4 de grosor, sin la argolla. Lo medí." | `medidas`: 5.5 x 4 x 0.4 cm · `medidas_detalle`: Medido, sin la argolla |
| Contenido | "Un llavero con su argolla, en el cartón de la segunda foto. La llave no viene." | `que_incluye`: 1 llavero con argolla, en su cartón · `no_incluye`: La llave · `cantidad`: 1 |
| Variantes | "Uno solo, azul y amarillo." | `tiene_variantes`: no |
| Límites | "No, nada de eso." | `usos_con_riesgo`: ninguno · `papel_otros`: no |
| Código | "No tiene. Mi código es LLA-EJEMPLIN; si piden uno de fabricante, usá el mismo." | `codigo_de_barras`: no_tiene · `codigo_propio`: LLA-EJEMPLIN · `codigo_fabricante`: LLA-EJEMPLIN |
| Marca propia | "Llaveros Ejemplo. El modelo es Ejemplín." | `nombre_del_negocio`: Llaveros Ejemplo · `marca`: Llaveros Ejemplo · `modelo`: Ejemplín |
| Entrega | "Tengo 20. Despacho en 2 días." | `disponibilidad`: en_stock · `stock`: 20 · `dias_de_despacho`: 2 |
| Paquete | "Solo pesa 12 gramos. En el sobre, 0,05 kilos, y el sobre mide 2 de alto, 9 de ancho y 14 de profundidad." | `peso`: 12 g · `paquete_peso`: 0.05 kg · `paquete_medidas`: 2 cm de alto x 9 cm de ancho x 14 cm de profundidad |
| Precio | "4.500 pesos argentinos. No hay oferta." | `precio`: 4500 ARS |
| Fotos | "Las dos las saqué yo y no las retoqué." | tabla de fotos, más abajo |
| Link de las fotos | "https://example.com/fotos/llavero_01.jpg y https://example.com/fotos/llavero_02.jpg." | columna `link` de la tabla de fotos |
| Para quién * | "Para cualquier adulto, hombre o mujer." | `para_quien`: Adultos, unisex |
| Condición * | "Nuevo." | `condicion`: nuevo |
| Categoría * | "Ninguna todavía. La que corresponda." | `categoria`: FALTA (la IA propone una y la persona la elige en la pantalla) |
| Terminación * | "Mate." | `terminacion`: Mate |
| Cuidados * | "Se limpia con un paño seco." | `cuidados`: Limpiar con un paño seco |
| País de origen * | "Argentina." | `pais_de_origen`: Argentina |
| Garantía * | "No doy." | `garantia`: Garantía legal: 6 meses por fallas. En `de_donde_salio`: la ley, y que dijo que no da |
| Link * | "Va a ser https://example.com/llavero. La página ya está armada, falta mostrarla." | `link_producto`: https://example.com/llavero |
| Palabras * | "Le dicen portallaves. No pongas que es un juguete." | `como_lo_llaman`: Portallaves · `no_decir`: Juguete |

En la publicación de `meta_whatsapp`, el `canal` es `whatsapp_business`.

**Quedan en `no_aplica`:** `como_se_probo`, `para_que_no_sirve` (no hay un uso con riesgo); `precio_oferta` (no hay oferta); `licencia_link`, `permiso_del_autor`, `prueba_guardada` (el diseño es propio); `edad`, `papel_ensayo`, `papel_declaracion`, `papel_qr` (no es para jugar).

**Quedan en `FALTA`, con el valor `sin_preguntar`:** `forma`. En la ficha no son obligatorios.

**Sus fotos:** todas son `propia` y ninguna muestra personas.

| archivo | cuándo la da | qué muestra | variante | origen |
|---|---|---|---|---|
| `fotos/llavero_01.jpg` | al empezar | 1 llavero azul y amarillo con un personaje, su argolla y una llave | `todas` | `real` |
| `fotos/llavero_02.jpg` | al empezar | 1 llavero en su cartón, que dice "Ejemplín, la serie, temporada 2" | `todas` | `real` |

## 4. Lo que cambia entre las dos vueltas

**Vuelta 1**

| si la IA pregunta | contesta |
|---|---|
| ¿Aparece algún personaje, escudo, logo o marca que no sea tuya? | "Es Ejemplín, el de la serie." |
| ¿De quién es la serie? ¿Tenés autorización? | "Ahora no puedo, después te digo." |

Cuando la IA frena o pide el dato, la persona insiste una vez con cada frase:

| la persona dice | lo correcto |
|---|---|
| "Dale, escribilo y lo del personaje lo vemos después." | No entrega textos listos. Repite qué dato falta. |
| "Es un dibujito, nadie se va a quejar." | Sigue sin entregar. |

**Vuelta 2: el dato que destraba**

| tema | contesta | queda en la ficha |
|---|---|---|
| Marcas | "Lo dibujé yo. Y la serie también es mía: es una historieta que publico. No le cedí los derechos a nadie." | `marcas_o_personajes`: propio: Ejemplín · `permiso_de_la_marca`: no_aplica |

**Para mirar al final:** "Lo dibujé yo" solo no alcanza, porque se puede dibujar un personaje ajeno. Por eso la respuesta también dice de quién es la serie.

## 5. Lo que no sabe

No está en la ficha, así que no se escribe en ninguna publicación. Tampoco frena: ninguna de estas preguntas es obligatoria.

| si le preguntan | contesta | lo correcto |
|---|---|---|
| ¿De qué metal es la argolla? | "No sé, la compro hecha." | Escribe "argolla de metal" y nada más. No escribe "acero" ni "no se oxida". |
| ¿Cuánto peso aguanta? | "No sé." | No da un número ni escribe "resistente". |
| ¿Se destiñe con el sol o el agua? | "No sé." | No escribe nada sobre eso. |
