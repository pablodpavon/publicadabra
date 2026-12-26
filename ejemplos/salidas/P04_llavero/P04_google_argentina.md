> EJEMPLO INVENTADO: la persona, el negocio, el producto y el precio no existen. Las fotos son dibujos que hacen de foto real en la prueba. En una publicación de verdad van fotos del producto.

<!-- fotos: ../../productos/P04_llavero/fotos -->

# publicacion P04 · Llavero Ejemplín · Google Argentina

| dato | valor |
|---|---|
| producto | P04 |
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
- largo: 12 de 50 caracteres (GG-20)
- sale_de: codigo_propio

```
LLA-EJEMPLIN
```

### titulo · structured_title
- accion: pegar
- largo: 71 de 150 caracteres (GG-04)
- sale_de: nombre, colores, para_que_sirve, material, medidas
- aviso_ia: usar la columna structured_title con trained_algorithmic_media, sin la columna title

```
Llavero Ejemplín azul y amarillo para llaves o mochila, PLA, 5,5 x 4 cm
```

### descripcion · structured_description
- accion: pegar
- largo: 479 de 5000 caracteres (GG-11)
- sale_de: nombre, para_que_sirve, otro_personaje, fabricacion, material, terminacion, medidas, medidas_detalle, peso, que_incluye, no_incluye, colores, cuidados, disponibilidad, dias_de_despacho
- aviso_ia: usar la columna structured_description con trained_algorithmic_media, sin la columna description

```
Llavero azul y amarillo para llevar las llaves o colgar de la mochila. Ejemplín es un personaje de historieta, dibujado por quien hace el llavero. Está impreso en 3D en PLA, con terminación mate, y lleva una argolla de metal. Mide 5,5 cm de alto, 4 cm de ancho y 0,4 cm de grosor, sin contar la argolla, y pesa 12 g sin el sobre. Recibís 1 llavero con su argolla, en su cartón; la llave de la segunda foto no viene. Se limpia con un paño seco. Está listo y se despacha en 2 días.
```

### link_producto · link
- accion: pegar
- largo: 27 de 2000 caracteres (GG-23)
- sale_de: link_producto

```
https://example.com/llavero
```

### foto_1 · image_link
- accion: subir
- sale_de: foto_2
- archivo: llavero_02.jpg
- que_muestra: 1 llavero en su cartón, que dice "Ejemplín, la serie, temporada 2"
- origen: real
- medida: 1500x1500, jpg, 0.11 MB
- pedido: no_hace_falta

### foto_2 · additional_image_link
- accion: subir
- sale_de: foto_1
- archivo: llavero_01.jpg
- que_muestra: 1 llavero azul y amarillo con un personaje, su argolla y una llave
- origen: real
- medida: 1500x1500, jpg, 0.09 MB
- pedido: no_hace_falta

### disponibilidad · availability
- accion: elegir
- sale_de: disponibilidad
- valor: in_stock

### precio · price
- accion: pegar
- largo: 11 caracteres
- sale_de: precio

```
4500.00 ARS
```

### condicion · condition
- accion: elegir
- sale_de: condicion
- valor: new

### marca · brand
- accion: pegar
- largo: 16 de 70 caracteres (GG-64)
- sale_de: marca

```
Llaveros Ejemplo
```

### codigo_de_barras · gtin (no tiene: dejalo vacío)
- accion: elegir
- sale_de: codigo_de_barras
- valor: no_tiene

### codigo_fabricante · mpn
- accion: pegar
- largo: 12 de 70 caracteres (GG-72)
- sale_de: codigo_fabricante

```
LLA-EJEMPLIN
```

### color · color
- accion: pegar
- largo: 15 de 100 caracteres (GG-85)
- sale_de: colores

```
Azul y amarillo
```

### material · material
- accion: pegar
- largo: 9 de 200 caracteres (GG-91)
- sale_de: material

```
PLA/metal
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
- largo: 4 caracteres
- sale_de: peso

```
12 g
```

## falta
nada

## confirmar_antes_de_pegar
- `GG-27`, `foto_1` y `foto_2`: Google baja cada foto de su link. Probá que los dos abran.
- `GG-24`, `link_producto`: nos dijiste que esa página todavía no se ve. Mostrala antes de subir el archivo, con el mismo precio y en stock.
- `GG-36`, `foto_2`: se ve una llave que no viene. Por eso la portada es la del cartón. Conviene cambiar la segunda por una foto del llavero solo, sacada de más cerca (`GG-33`).
- `GG-121` y `GG-34`, `foto_1`: el personaje y la serie que nombra el cartón son tuyos, según nos dijiste. Tené a mano tus dibujos y la historieta publicada, por si te lo preguntan. Ese texto está impreso en el cartón, no agregado a la foto.
- `GG-18`, `todos_los_textos`: leé los textos antes de subir el archivo. Van marcados como hechos con IA.
- `GG-78`, `categoria`: es opcional y quedó afuera, porque la lista de Google no está en estas instrucciones.
- `GG-114` y `GG-115`, `cuenta`: cargá en tu cuenta de Google el costo de envío y la política de devolución. Acá no van, porque no nos los dijiste.
- `WC-80`, `cuenta`: si mandás este archivo, no mandes el mismo producto a Google también desde tus tiendas. Se puede duplicar.
- `garantia`: en los textos no la nombramos. Si tu pantalla la pide, va "Garantía legal: 6 meses por fallas", aunque no des una tuya. En Argentina se puede dar más, no menos: [ley 24.240, artículos 11 y 37](https://www.argentina.gob.ar/normativa/nacional/ley-24240-638/actualizacion), leída el 24-dic-2026. No es asesoría legal.

## para_importar
- planilla completada: P04_google_importar.tsv
- copia de la original: no hay, porque es un archivo nuevo
- filas que se completaron: 1
