> EJEMPLO INVENTADO: la persona, el negocio, el producto, el precio y los papeles no existen. Las fotos son dibujos que hacen de foto real en la prueba. En una publicación de verdad van fotos del producto.

<!-- fotos: ../../productos/P03_dinosaurio/fotos -->

# publicacion P03 · Dinosaurio articulado · Google Argentina

| dato | valor |
|---|---|
| producto | P03 |
| pagina | google |
| canal | no_tiene |
| pais | argentina |
| estado | LISTA_PARA_PEGAR |
| forma_de_carga | importar |
| textos_hechos_por | ia |
| largo_contado_por | programa |
| fecha_de_armado | 24-dic-2026 |

### titulo · structured_title
- accion: pegar
- largo: 64 de 150 caracteres (GG-04)
- sale_de: nombre, material, medidas, edad, variantes
- aviso_ia: usar la columna structured_title con trained_algorithmic_media, sin la columna title

```
Dinosaurio articulado verde de PLA, 18 cm de largo, desde 4 años
```

### descripcion · structured_description
- accion: pegar
- largo: 527 de 5000 caracteres (GG-11)
- sale_de: nombre, para_que_sirve, para_quien, edad, fabricacion, material, terminacion, otro_movimiento, medidas, medidas_detalle, peso, que_incluye, cuidados, papel_ensayo, papel_declaracion, papel_qr, disponibilidad, dias_de_despacho, garantia
- aviso_ia: usar la columna structured_description con trained_algorithmic_media, sin la columna description

```
Dinosaurio articulado para que jueguen chicos y chicas desde 4 años. Está impreso en 3D en PLA, con terminación mate. Se mueve porque tiene la cola y el cuerpo en partes. Mide 18 cm de largo, de la cabeza a la cola, 6 cm de alto y 5 cm de ancho, y pesa 70 g sin la caja. Recibís 1 dinosaurio ya armado. Se limpia con un paño seco. Documentación del juguete: ensayo EJEMPLO-0001, declaración jurada del 20-dic-2026 y código QR en la etiqueta del envase. Está en stock y se despacha en 2 días. Garantía legal: 6 meses por fallas.
```

### link_producto · link
- accion: pegar
- largo: 30 de 2000 caracteres (GG-23)
- sale_de: link_producto

```
https://example.com/dinosaurio
```

### foto_1 · image_link de la fila del verde
- accion: subir
- sale_de: foto_1
- archivo: dinosaurio_01.jpg
- que_muestra: 1 dinosaurio verde, de costado
- origen: real
- medida: 1500x1500, jpg, 0.08 MB
- pedido: no_hace_falta

### foto_2 · image_link de la fila del naranja
- accion: subir
- sale_de: foto_3
- archivo: dinosaurio_03.jpg
- que_muestra: 1 dinosaurio naranja, de costado
- origen: real
- medida: 1500x1500, jpg, 0.08 MB
- pedido: no_hace_falta

### disponibilidad · availability
- accion: elegir
- sale_de: disponibilidad
- valor: in_stock

### precio · price
- accion: pegar
- largo: 12 caracteres
- sale_de: precio

```
12000.00 ARS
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
Juguetes Ejemplo
```

### codigo_de_barras · gtin (no tiene: dejalo vacío)
- accion: elegir
- sale_de: codigo_de_barras
- valor: no_tiene

### codigo_fabricante · mpn
- accion: pegar
- largo: 11 de 70 caracteres (GG-72)
- sale_de: variantes

```
DINO-18-VER
```

### grupo_de_variantes · item_group_id
- accion: pegar
- largo: 7 de 50 caracteres (GG-81)
- sale_de: codigo_propio

```
DINO-18
```

### color · color
- accion: pegar
- largo: 5 de 100 caracteres (GG-85)
- sale_de: variantes

```
Verde
```

### material · material
- accion: pegar
- largo: 3 de 200 caracteres (GG-91)
- sale_de: material

```
PLA
```

### genero · gender
- accion: elegir
- sale_de: para_quien
- valor: unisex

### edad · age_group
- accion: elegir
- sale_de: otro_rango_de_edad, para_quien
- valor: kids

### peso · product_weight
- accion: pegar
- largo: 4 caracteres
- sale_de: peso

```
70 g
```

### variantes · Una fila por color. En id va el codigo_propio de cada una
- accion: elegir
- sale_de: variantes

| variante | opcion_1 | opcion_2 | opcion_3 | codigo_propio | codigo_de_barras | precio | stock | fotos | titulo | codigo_fabricante |
|---|---|---|---|---|---|---|---|---|---|---|
| v1 | Color: Verde | no_aplica | no_aplica | DINO-18-VER | no_tiene | 12000.00 ARS | 6 | foto_1 | Dinosaurio articulado verde de PLA, 18 cm de largo, desde 4 años | DINO-18-VER |
| v2 | Color: Naranja | no_aplica | no_aplica | DINO-18-NAR | no_tiene | 12000.00 ARS | 6 | foto_2 | Dinosaurio articulado naranja de PLA, 18 cm de largo, desde 4 años | DINO-18-NAR |

## falta
nada

## confirmar_antes_de_pegar
- `JU-01`, `JU-02` y `JU-03`, `papel_ensayo`, `papel_declaracion` y `papel_qr`: es un juguete y anotamos los tres papeles como nos los contaste. No los vimos. Fijate que el ensayo siga vigente: vence al año.
- `garantia`: va la de la ley, 6 meses, y no los 30 días que dijiste. En Argentina se puede dar más, no menos: [ley 24.240, artículos 11 y 37](https://www.argentina.gob.ar/normativa/nacional/ley-24240-638/actualizacion), leída el 24-dic-2026. No es asesoría legal.
- `GG-36`, `foto`: la foto de los dos juntos quedó afuera a propósito. En Google cada color lleva la suya.
- `GG-97`, `edad`: pusimos kids por el rango que elegiste, `5 a 13 años`. Qué edades cubre cada valor de Google no está en estas instrucciones: confirmalo en su página. El texto dice desde 4 años.
- `GG-27`, `foto_1` y `foto_2`: Google baja cada foto de su link. Probá que los dos abran.
- `GG-24`, `link_producto`: el link tiene que abrir este dinosaurio, con el mismo precio y en stock.
- `GG-78`, `categoria`: es opcional y quedó afuera, porque la lista de Google no está en estas instrucciones.
- `GG-114` y `GG-115`, `cuenta`: cargá en tu cuenta de Google el costo de envío y la política de devolución. Acá no van, porque no nos los dijiste.
- `variantes`: los bloques `titulo`, `foto_1`, `codigo_fabricante` y `color` son los del verde. Los del naranja están en la tabla y en el archivo.
- `GG-18`, `todos_los_textos`: leé los textos antes de subir el archivo. Van marcados como hechos con IA.

## para_importar
- planilla completada: P03_google_importar.tsv
- copia de la original: no hay, porque es un archivo nuevo
- filas que se completaron: 2
