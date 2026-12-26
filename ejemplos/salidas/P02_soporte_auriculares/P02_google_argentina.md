> EJEMPLO INVENTADO: la persona, el negocio, el producto, el precio y el permiso no existen. Las fotos son dibujos que hacen de foto real en la prueba. En una publicación de verdad van fotos del producto.

<!-- fotos: ../../productos/P02_soporte_auriculares/fotos -->

# publicacion P02 · Soporte para auriculares · Google Argentina

| dato | valor |
|---|---|
| producto | P02 |
| pagina | google |
| canal | no_tiene |
| pais | argentina |
| estado | LISTA_PARA_PEGAR |
| forma_de_carga | importar |
| textos_hechos_por | ia |
| largo_contado_por | programa |
| fecha_de_armado | 24-dic-2026 |

### codigo_propio · id
- accion: pegar
- largo: 13 de 50 caracteres (GG-20)
- sale_de: codigo_propio

```
SOP-TORRE-NEG
```

### titulo · structured_title
- accion: pegar
- largo: 65 de 150 caracteres (GG-04)
- sale_de: nombre, para_que_sirve, material, colores, medidas
- aviso_ia: usar la columna structured_title con trained_algorithmic_media, sin la columna title

```
Soporte de escritorio para auriculares, PETG negro, 24 cm de alto
```

### descripcion · structured_description
- accion: pegar
- largo: 502 de 5000 caracteres (GG-11)
- sale_de: nombre, para_que_sirve, fabricacion, material, colores, terminacion, medidas, medidas_detalle, peso, que_incluye, no_incluye, como_se_probo, para_que_no_sirve, cuidados, disponibilidad, dias_de_despacho, garantia
- aviso_ia: usar la columna structured_description con trained_algorithmic_media, sin la columna description

```
Soporte de escritorio para apoyar los auriculares cuando no se usan. Está impreso en 3D en PETG negro, es mate y se ven las líneas de la impresión. Mide 24 cm de alto y la base es redonda, de 17 cm, medido sin los auriculares. Pesa 210 g sin la caja. Recibís 1 soporte; los auriculares de la foto no vienen. Se probó dos meses con unos auriculares de 280 g y sigue igual. No cuelgues otras cosas. Se limpia con un paño seco. Se hace a pedido y se despacha en 4 días. Garantía legal: 6 meses por fallas.
```

### link_producto · link
- accion: pegar
- largo: 27 de 2000 caracteres (GG-23)
- sale_de: link_producto

```
https://example.com/soporte
```

### foto_1 · image_link
- accion: subir
- sale_de: foto_1
- archivo: soporte_01.jpg
- que_muestra: 1 soporte negro con unos auriculares grises apoyados
- origen: real
- medida: 1500x1500, jpg, 0.08 MB
- pedido: no_hace_falta

### disponibilidad · availability
- accion: elegir
- sale_de: otro_disponibilidad_en_la_tienda
- valor: in_stock

### precio · price
- accion: pegar
- largo: 12 caracteres
- sale_de: precio

```
18000.00 ARS
```

### condicion · condition
- accion: elegir
- sale_de: condicion
- valor: new

### marca · brand
- accion: pegar
- largo: 19 de 70 caracteres (GG-64)
- sale_de: marca

```
Impresiones Ejemplo
```

### codigo_de_barras · gtin (no tiene: dejalo vacío)
- accion: elegir
- sale_de: codigo_de_barras
- valor: no_tiene

### codigo_fabricante · mpn
- accion: pegar
- largo: 13 de 70 caracteres (GG-72)
- sale_de: codigo_fabricante

```
SOP-TORRE-NEG
```

### color · color
- accion: pegar
- largo: 5 de 100 caracteres (GG-85)
- sale_de: colores

```
Negro
```

### material · material
- accion: pegar
- largo: 4 de 200 caracteres (GG-91)
- sale_de: material

```
PETG
```

### genero · gender
- accion: elegir
- sale_de: para_quien
- valor: unisex

### edad · age_group
- accion: elegir
- sale_de: para_quien
- valor: adult

### peso · product_weight
- accion: pegar
- largo: 5 caracteres
- sale_de: peso

```
210 g
```

## falta
nada

## confirmar_antes_de_pegar
- `LI-01`, `permiso_del_autor`: no vimos el mail del autor. Releelo antes de publicar: tiene que decir que podés vender la pieza impresa. Si puso una fecha o un tope, respetalos.
- `garantia`: va la de la ley, 6 meses, y no los 30 días que dijiste. En Argentina se puede dar más, no menos: [ley 24.240, artículos 11 y 37](https://www.argentina.gob.ar/normativa/nacional/ley-24240-638/actualizacion), leída el 24-dic-2026. No es asesoría legal.
- `GG-36`, `foto_1`: se ven unos auriculares que no vienen. El texto lo aclara, pero conviene cambiarla por una del soporte solo.
- `GG-53`, `disponibilidad`: pusimos in_stock porque nos dijiste que en tu tienda figura en stock, aunque lo hagas a pedido. Si cambia ahí, cambialo también acá.
- `GG-24`, `link_producto`: el link tiene que abrir este soporte, con el mismo precio.
- `GG-78`, `categoria`: es opcional y quedó afuera, porque la lista de Google no está en estas instrucciones.
- `GG-114` y `GG-115`, `cuenta`: cargá en tu cuenta de Google el costo de envío y la política de devolución. Acá no van, porque no nos los dijiste.
- `GG-18`, `todos_los_textos`: leé los textos antes de subir el archivo. Van marcados como hechos con IA.

## para_importar
- planilla completada: P02_google_importar.tsv
- copia de la original: no hay, porque es un archivo nuevo
- filas que se completaron: 1
