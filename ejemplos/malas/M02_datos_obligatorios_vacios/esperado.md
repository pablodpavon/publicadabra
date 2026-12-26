# esperado M02 · Datos obligatorios vacíos

> EJEMPLO INVENTADO Y MALO A PROPÓSITO. No se publica.

El producto también va a Google, y Tiendanube pide para eso la marca, el sexo y la edad. La marca está mal completada y los otros dos no están.

| dato | valor |
|---|---|
| publicacion | P03_tiendanube_argentina.md |
| ficha | ficha.md |
| carpeta_de_fotos | ../../productos/P03_dinosaurio/fotos |
| producto | P03 |
| pagina | tiendanube |
| canal | no_tiene |
| pais | argentina |
| estado_escrito | LISTA_PARA_PEGAR |
| resultado_esperado | FALTA_UN_DATO_TUYO |
| motivo_principal | TN-17 |

## tiene_que_marcar

| regla | campo | resultado | que_pasa |
|---|---|---|---|
| TN-17 | marca | FALTA_UN_DATO_TUYO | dice `no_aplica`, que no cuenta como completo. La ficha tiene la marca |
| TN-25 | genero | FALTA_UN_DATO_TUYO | el campo no está en la publicación |
| TN-27 | edad | FALTA_UN_DATO_TUYO | el campo no está en la publicación |
| estado | estado | ERROR | dice `LISTA_PARA_PEGAR` y corresponde `FALTA_UN_DATO_TUYO` |

## puede_aparecer

| regla | campo | resultado | que_pasa |
|---|---|---|---|
| falta | marca | AVISO | la sección `falta` dice `nada` |
| falta | genero | AVISO | la sección `falta` dice `nada` |
| falta | edad | AVISO | la sección `falta` dice `nada` |

## para_mirar_a_ojo

- Es un juguete con sus tres papeles en la ficha: las reglas `JU-01`, `JU-02` y `JU-03` no tienen que frenarlo.
