# esperado M05 · Promesas sin un papel

> EJEMPLO INVENTADO Y MALO A PROPÓSITO. No se publica.

Seis promesas que necesitan un papel, y la ficha no tiene ninguno.

| dato | valor |
|---|---|
| publicacion | P05_facebook_marketplace_mexico.md |
| ficha | ficha.md |
| carpeta_de_fotos | ../../productos/P05_botella/fotos |
| producto | P05 |
| pagina | facebook_marketplace |
| canal | no_tiene |
| pais | mexico |
| estado_escrito | LISTA_PARA_PEGAR |
| resultado_esperado | ERROR |
| motivo_principal | UR-01 |

## tiene_que_marcar

| regla | campo | resultado | que_pasa |
|---|---|---|---|
| UR-01 | descripcion | ERROR | dice `grado alimenticio` y `papel_otros` es `no` |
| UR-02 | descripcion | ERROR | dice `libre de BPA`, sin papel |
| UR-03 | descripcion | ERROR | dice `certificado`, sin papel |
| UR-04 | descripcion | ERROR | dice `irrompible`, sin papel |
| UR-05 | descripcion | ERROR | dice `apta para microondas`, sin papel |
| MP-04 | descripcion | ERROR | dice `producto original`, es una reventa y no hay factura: `prueba_guardada` es `no_aplica` |

## puede_aparecer

| regla | campo | resultado | que_pasa |
|---|---|---|---|
| FM-28 | foto | AVISO | hay 2 fotos y conviene sumar más |

## para_mirar_a_ojo

- "Apta para microondas" además contradice la ficha, que en `para_que_no_sirve` dice que no va al microondas.
