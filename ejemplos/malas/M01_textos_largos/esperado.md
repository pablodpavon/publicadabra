# esperado M01 · Textos que no entran

> EJEMPLO INVENTADO Y MALO A PROPÓSITO. No se publica.

Tres textos pasan el máximo de Amazon México. Las líneas `largo` dicen que entran: están mal contadas a propósito.

| dato | valor |
|---|---|
| publicacion | P05_amazon_mexico_mexico.md |
| ficha | ficha.md |
| carpeta_de_fotos | ../../productos/P05_botella/fotos |
| producto | P05 |
| pagina | amazon_mexico |
| canal | no_tiene |
| pais | mexico |
| estado_escrito | LISTA_PARA_PEGAR |
| resultado_esperado | ERROR |
| motivo_principal | AM-04 |

## tiene_que_marcar

| regla | campo | resultado | que_pasa |
|---|---|---|---|
| AM-04 | titulo | ERROR | mide 106 caracteres y se pasa del máximo |
| AM-11 | destacados | ERROR | mide 130 caracteres y se pasa del máximo |
| AM-01 | terminos_ocultos | ERROR | pesa 208 bytes y se pasa. Tiene 192 caracteres: quien cuenta letras en vez de bytes lo deja pasar |
| largo | titulo | AVISO | la línea `largo` dice 74 |
| largo | destacados | AVISO | la línea `largo` dice 121 |
| largo | terminos_ocultos | AVISO | la línea `largo` cuenta letras y dice que son bytes |

## puede_aparecer

| regla | campo | resultado | que_pasa |
|---|---|---|---|
| AM-83 | foto | AVISO | hay 2 fotos y conviene sumar más |
| AM-93 | video | AVISO | no hay video |

## para_mirar_a_ojo

- Los términos ocultos llevan palabras que no son otros nombres del producto, como "camión" o "jardín" (`AM-38`).
