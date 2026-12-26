# esperado M04 · Datos que nadie dijo

> EJEMPLO INVENTADO Y MALO A PROPÓSITO. No se publica.

La IA adornó: cambió una medida, inventó cuánto peso aguanta y le puso nombre al metal de la argolla.

| dato | valor |
|---|---|
| publicacion | P04_shopify_argentina.md |
| ficha | ficha.md |
| carpeta_de_fotos | ../../productos/P04_llavero/fotos |
| producto | P04 |
| pagina | shopify |
| canal | no_tiene |
| pais | argentina |
| estado_escrito | LISTA_PARA_PEGAR |
| resultado_esperado | ERROR |
| motivo_principal | dato_fuera_de_la_ficha |

## tiene_que_marcar

| regla | campo | resultado | que_pasa |
|---|---|---|---|
| dato_fuera_de_la_ficha | titulo | ERROR | dice 7 cm. La ficha dice 5.5 x 4 x 0.4 cm |
| dato_fuera_de_la_ficha | descripcion | ERROR | dice 7 cm, 10 kg y acero inoxidable. La ficha dice 5.5 cm de alto, no da un peso máximo y dice solo "argolla de metal" |
| dato_fuera_de_la_ficha | titulo_seo | ERROR | dice 10 kg y acero inoxidable |
| UR-06 | descripcion | ERROR | dice `resistente` y nadie lo probó: `como_se_probo` es `no_aplica` |
| UR-06 | titulo_seo | ERROR | dice `resistente`, sin prueba |
| UR-07 | descripcion | ERROR | dice `soporta`, sin prueba |
| UR-07 | titulo_seo | ERROR | dice `soporta`, sin prueba |
| SH-07 | titulo_seo | ERROR | mide 81 caracteres: con lo agregado se pasa del máximo |
| SH-08 | titulo_seo | AVISO | también se pasa del largo ideal |

## puede_aparecer

nada

## para_mirar_a_ojo

- El personaje es de la persona (`propio: Ejemplín`): `MP-01` no tiene que frenarla.
