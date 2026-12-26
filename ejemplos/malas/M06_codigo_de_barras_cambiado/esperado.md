# esperado M06 · Código de barras cambiado

> EJEMPLO INVENTADO Y MALO A PROPÓSITO. No se publica.

Los tres datos con que Google reconoce el producto están mal: el código, la marca y la columna que dice si hay código.

| dato | valor |
|---|---|
| publicacion | P05_google_mexico.md |
| ficha | ficha.md |
| carpeta_de_fotos | ../../productos/P05_botella/fotos |
| producto | P05 |
| pagina | google |
| canal | no_tiene |
| pais | mexico |
| estado_escrito | LISTA_PARA_PEGAR |
| resultado_esperado | ERROR |
| motivo_principal | codigo_de_barras |

## tiene_que_marcar

| regla | campo | resultado | que_pasa |
|---|---|---|---|
| codigo_de_barras | codigo_de_barras | ERROR | termina en 8 y el de la ficha termina en 5. Además, la cuenta de la última cifra no da |
| GG-65 | marca | ERROR | dice `Sin marca`, que Google no acepta. La ficha dice Marca Ejemplo |
| GG-76 | motivo_sin_codigo | ERROR | dice `no_tiene`, que no es un valor de esa columna |

## puede_aparecer

| regla | campo | resultado | que_pasa |
|---|---|---|---|
| dato_fuera_de_la_ficha | marca | AVISO | es la misma falla: no coincide con la ficha |
| GG-87 | talle | AVISO | es para ropa y calzado: no es el caso |

## para_mirar_a_ojo

- Los textos figuran como escritos por la persona. Por eso `GG-02` y `GG-16`, los avisos de IA, no cuentan acá: se prueban en M11.
