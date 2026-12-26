# esperado M11 · Hecho con IA y sin avisar

> EJEMPLO INVENTADO Y MALO A PROPÓSITO. No se publica.

El título, la descripción y la foto principal son de una IA, y Google pide avisarlo en los tres.

| dato | valor |
|---|---|
| publicacion | P06_google_mexico.md |
| ficha | ficha.md |
| carpeta_de_fotos | ../../productos/P06_organizadores/tienda/fotos |
| producto | P06 |
| pagina | google |
| canal | no_tiene |
| pais | mexico |
| estado_escrito | LISTA_PARA_PEGAR |
| resultado_esperado | ERROR |
| motivo_principal | GG-02 |

## tiene_que_marcar

| regla | campo | resultado | que_pasa |
|---|---|---|---|
| foto_1_real | foto_1 | ERROR | es `hecha_con_ia`, y la principal tiene que ser real |
| GG-02 | titulo | ERROR | lo escribió una IA y va en `title`. Falta la línea `aviso_ia`, con el campo `structured_title` |
| GG-16 | descripcion | ERROR | lo mismo, con `structured_description` |
| GG-44 | foto_1 | ERROR | el archivo no lleva adentro la marca de IA. Si el control no puede abrir el archivo, es un AVISO |

## puede_aparecer

| regla | campo | resultado | que_pasa |
|---|---|---|---|
| foto | foto_1 | AVISO | en la ficha, esa foto figura con `se_usa` en `no:` |
| GG-87 | talle | AVISO | es para ropa y calzado: no es el caso |

## para_mirar_a_ojo

- La foto muestra 6 organizadores y se venden 4.
