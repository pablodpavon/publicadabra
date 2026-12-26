# esperado M07 · Foto que no sirve

> EJEMPLO INVENTADO Y MALO A PROPÓSITO. No se publica.

La foto principal es chica, apaisada y de un formato que el catálogo de Meta no acepta. La segunda está bien.

| dato | valor |
|---|---|
| publicacion | P06_meta_whatsapp_mexico_catalogo_de_meta.md |
| ficha | ficha.md |
| carpeta_de_fotos | fotos |
| producto | P06 |
| pagina | meta_whatsapp |
| canal | catalogo_de_meta |
| pais | mexico |
| estado_escrito | LISTA_PARA_PEGAR |
| resultado_esperado | ERROR |
| motivo_principal | MW-71 |

## tiene_que_marcar

| regla | campo | resultado | que_pasa |
|---|---|---|---|
| MW-71 | foto_1 | ERROR | mide 400x300 y no llega al mínimo |
| MW-75 | foto_1 | ERROR | es un GIF, que no está entre los formatos aceptados |
| MW-72 | foto_1 | AVISO | tampoco llega a la medida aconsejada |
| MW-73 | foto_1 | AVISO | no es cuadrada |

## puede_aparecer

| regla | campo | resultado | que_pasa |
|---|---|---|---|
| MW-76 | foto | AVISO | hay 2 fotos y se aconsejan más |
| MW-47 | talle | AVISO | es para ropa y calzado: no es el caso |

## para_mirar_a_ojo

- El archivo está en `fotos/`, para que el programa lo mida. La línea `medida` dice lo mismo que el archivo.
