# esperado M12 · Promociones y datos de contacto

> EJEMPLO INVENTADO Y MALO A PROPÓSITO. No se publica.

El título lleva tres cosas que Mercado Libre Argentina prohíbe ahí. La descripción suma datos de contacto y código HTML.

| dato | valor |
|---|---|
| publicacion | P02_mercadolibre_argentina.md |
| ficha | ficha.md |
| carpeta_de_fotos | ../../productos/P02_soporte_auriculares/fotos |
| producto | P02 |
| pagina | mercadolibre |
| canal | no_tiene |
| pais | argentina |
| estado_escrito | LISTA_PARA_PEGAR |
| resultado_esperado | ERROR |
| motivo_principal | ML-04 |

## tiene_que_marcar

| regla | campo | resultado | que_pasa |
|---|---|---|---|
| ML-04 | titulo | ERROR | dice `oferta`, `envío gratis` y `cuotas` |
| ML-49 | descripcion | AVISO | lleva código HTML: `<b>` |
| ML-50 | descripcion | AVISO | lleva un link, un mail y un teléfono |

## puede_aparecer

| regla | campo | resultado | que_pasa |
|---|---|---|---|
| ML-45 | stock | AVISO | no está: se fabrica a pedido |
| ML-63 | foto | AVISO | hay 1 foto y conviene sumar más |
| dato_fuera_de_la_ficha | descripcion | ERROR | las cifras del teléfono no están en la ficha |

## para_mirar_a_ojo

- El permiso del autor está en la ficha: `LI-01` no tiene que frenarla, aunque la licencia siga siendo NC.
- El teléfono y el mail son inventados. `example.com` es una dirección reservada para ejemplos.
