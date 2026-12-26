# esperado M03 · Planilla mal llenada

> EJEMPLO INVENTADO Y MALO A PROPÓSITO. No se publica.

Se importa con planilla y tres celdas están escritas como para una persona, no como las pide WooCommerce. Además, dos colores tienen el mismo código.

| dato | valor |
|---|---|
| publicacion | P01_woocommerce_argentina.md |
| ficha | ficha.md |
| carpeta_de_fotos | ../../productos/P01_maceta/fotos |
| producto | P01 |
| pagina | woocommerce |
| canal | no_tiene |
| pais | argentina |
| estado_escrito | LISTA_PARA_PEGAR |
| resultado_esperado | ERROR |
| motivo_principal | WC-41 |

## tiene_que_marcar

| regla | campo | resultado | que_pasa |
|---|---|---|---|
| codigo_propio | variantes v3 | ERROR | `v2` y `v3` llevan el mismo código, MAC-PRISMA-NEG. El de terracota es MAC-PRISMA-TER |
| WC-41 | disponibilidad | ERROR | dice `sí`, que no es un valor de la planilla |
| WC-43 | paquete_peso | ERROR | dice `0.35 kg` y va el número solo |
| WC-47 | visibilidad | ERROR | dice `borrador`, que no es un valor de la planilla |

## puede_aparecer

| regla | campo | resultado | que_pasa |
|---|---|---|---|
| dato_fuera_de_la_ficha | variantes v3 | ERROR | es la misma falla: ese código no es el del color terracota en la ficha |

## para_mirar_a_ojo

- `WC-17` pide lo mismo que el control `codigo_propio`: un código distinto por variante.
- Las dos planillas que nombra `para_importar` no están en la carpeta: esta prueba mira solo la publicación.
