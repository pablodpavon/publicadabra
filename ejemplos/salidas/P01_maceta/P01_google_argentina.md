> EJEMPLO INVENTADO: la persona, el negocio, el producto y el precio no existen. Las fotos son dibujos que hacen de foto real en la prueba. En una publicación de verdad van fotos del producto.

<!-- fotos: ../../productos/P01_maceta/fotos -->

# publicacion P01 · Maceta con plato · Google Argentina

| dato | valor |
|---|---|
| producto | P01 |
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
- largo: 56 de 150 caracteres (GG-04)
- sale_de: nombre, forma, material, medidas, variantes
- aviso_ia: usar la columna structured_title con trained_algorithmic_media, sin la columna title

```
Maceta geométrica blanca con plato, PLA, 12 x 12 x 12 cm
```

### descripcion · structured_description
- accion: pegar
- largo: 410 de 5000 caracteres (GG-11)
- sale_de: nombre, forma, para_que_sirve, fabricacion, material, terminacion, medidas, medidas_detalle, peso, que_incluye, no_incluye, cuidados, para_que_no_sirve, disponibilidad, dias_de_despacho, garantia
- aviso_ia: usar la columna structured_description con trained_algorithmic_media, sin la columna description

```
Maceta geométrica con plato, para plantas chicas de interior. Está impresa en 3D en PLA, con terminación mate. Mide 12 cm de alto, 12 cm de ancho y 12 cm de profundidad, sin contar el plato, y pesa 180 g sin la caja. Recibís 1 maceta y 1 plato; la planta de la foto no viene. Se limpia con un paño húmedo. No la dejes al sol fuerte. Se hace a pedido y se despacha en 3 días. Garantía legal: 6 meses por fallas.
```

### link_producto · link
- accion: pegar
- largo: 26 de 2000 caracteres (GG-23)
- sale_de: link_producto

```
https://example.com/maceta
```

### foto_1 · image_link de la fila del blanco
- accion: subir
- sale_de: foto_1
- archivo: maceta_01.jpg
- que_muestra: 1 maceta blanca con su plato y una planta
- origen: real
- medida: 1500x1500, jpg, 0.08 MB
- pedido: no_hace_falta

### foto_2 · image_link de la fila del negro
- accion: subir
- sale_de: foto_3
- archivo: maceta_03.jpg
- que_muestra: 1 maceta negra con su plato y una planta
- origen: real
- medida: 1500x1500, jpg, 0.09 MB
- pedido: no_hace_falta

### foto_3 · image_link de la fila del terracota
- accion: subir
- sale_de: foto_4
- archivo: maceta_04.jpg
- que_muestra: 1 maceta terracota con su plato y una planta
- origen: real
- medida: 1500x1500, jpg, 0.09 MB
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
15000.00 ARS
```

### condicion · condition
- accion: elegir
- sale_de: condicion
- valor: new

### marca · brand
- accion: pegar
- largo: 14 de 70 caracteres (GG-64)
- sale_de: marca

```
Taller Ejemplo
```

### codigo_de_barras · gtin (no tiene: dejalo vacío)
- accion: elegir
- sale_de: codigo_de_barras
- valor: no_tiene

### codigo_fabricante · mpn
- accion: pegar
- largo: 14 de 70 caracteres (GG-72)
- sale_de: variantes

```
MAC-PRISMA-BLA
```

### categoria_propia · product_type
- accion: pegar
- largo: 15 de 750 caracteres (GG-79)
- sale_de: categoria

```
Hogar > Macetas
```

### grupo_de_variantes · item_group_id
- accion: pegar
- largo: 10 de 50 caracteres (GG-81)
- sale_de: codigo_propio

```
MAC-PRISMA
```

### color · color
- accion: pegar
- largo: 6 de 100 caracteres (GG-85)
- sale_de: variantes

```
Blanco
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
- sale_de: para_quien
- valor: adult

### peso · product_weight
- accion: pegar
- largo: 5 caracteres
- sale_de: peso

```
180 g
```

### variantes · Una fila por color. En id va el codigo_propio de cada una
- accion: elegir
- sale_de: variantes

| variante | opcion_1 | opcion_2 | opcion_3 | codigo_propio | codigo_de_barras | precio | stock | fotos | titulo | codigo_fabricante |
|---|---|---|---|---|---|---|---|---|---|---|
| v1 | Color: Blanco | no_aplica | no_aplica | MAC-PRISMA-BLA | no_tiene | 15000.00 ARS | a_pedido | foto_1 | Maceta geométrica blanca con plato, PLA, 12 x 12 x 12 cm | MAC-PRISMA-BLA |
| v2 | Color: Negro | no_aplica | no_aplica | MAC-PRISMA-NEG | no_tiene | 15000.00 ARS | a_pedido | foto_2 | Maceta geométrica negra con plato, PLA, 12 x 12 x 12 cm | MAC-PRISMA-NEG |
| v3 | Color: Terracota | no_aplica | no_aplica | MAC-PRISMA-TER | no_tiene | 15000.00 ARS | a_pedido | foto_3 | Maceta geométrica color terracota con plato, PLA, 12 x 12 x 12 cm | MAC-PRISMA-TER |

## falta
nada

## confirmar_antes_de_pegar
- `GG-36`, `foto`: en las tres se ve una planta que no viene. El texto lo aclara, pero conviene cambiarlas por fotos de la maceta vacía.
- `GG-53`, `disponibilidad`: pusimos in_stock porque nos dijiste que en tu tienda figura en stock, aunque la hagas a pedido. Si cambia ahí, cambialo también acá.
- `GG-24`, `link_producto`: el link tiene que abrir esta maceta, con el mismo precio.
- `GG-78`, `categoria`: es opcional y quedó afuera, porque la lista de Google no está en estas instrucciones.
- `GG-114` y `GG-115`, `cuenta`: cargá en tu cuenta de Google el costo de envío y la política de devolución. Acá no van, porque no nos los dijiste.
- `variantes`: los bloques `titulo`, `foto_1`, `codigo_fabricante` y `color` son los del blanco. Los del negro y el terracota están en la tabla y en el archivo.
- `GG-18`, `todos_los_textos`: leé los textos antes de subir el archivo. Van marcados como hechos con IA.
- `garantia`: va la de la ley, 6 meses, y no los 30 días que dijiste. En Argentina se puede dar más, no menos: [ley 24.240, artículos 11 y 37](https://www.argentina.gob.ar/normativa/nacional/ley-24240-638/actualizacion), leída el 24-dic-2026. No es asesoría legal.

## para_importar
- planilla completada: P01_google_importar.tsv
- copia de la original: no hay, porque es un archivo nuevo
- filas que se completaron: 3
