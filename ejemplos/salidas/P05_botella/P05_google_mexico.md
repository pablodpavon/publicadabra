> EJEMPLO INVENTADO: la persona, el negocio, el producto y el precio no existen. Las fotos son dibujos que hacen de foto real en la prueba. En una publicación de verdad van fotos del producto.

<!-- fotos: ../../productos/P05_botella/fotos -->

# publicacion P05 · Botella térmica · Google México

| dato | valor |
|---|---|
| producto | P05 |
| pagina | google |
| canal | no_tiene |
| pais | mexico |
| estado | LISTA_PARA_PEGAR |
| forma_de_carga | importar |
| textos_hechos_por | ia |
| largo_contado_por | programa |
| fecha_de_armado | 24-dic-2026 |

### codigo_propio · id
- accion: pegar
- largo: 15 de 50 caracteres (GG-20)
- sale_de: codigo_propio

```
BOT-ANDES-750-N
```

### titulo · structured_title
- accion: pegar
- largo: 86 de 150 caracteres (GG-04)
- sale_de: nombre, marca, modelo, material, otro_pared, colores, otro_capacidad
- aviso_ia: usar la columna structured_title con trained_algorithmic_media, sin la columna title

```
Botella térmica Marca Ejemplo Andes de acero inoxidable con doble pared, negra, 750 ml
```

### descripcion · structured_description
- accion: pegar
- largo: 436 de 5000 caracteres (GG-11)
- sale_de: nombre, marca, modelo, para_que_sirve, material, otro_pared, otro_tapa, terminacion, otro_capacidad, medidas, medidas_detalle, peso, colores, condicion, que_incluye, cuidados, para_que_no_sirve, dias_de_despacho, garantia
- aviso_ia: usar la columna structured_description con trained_algorithmic_media, sin la columna description

```
Botella térmica Marca Ejemplo, modelo Andes, de acero inoxidable con doble pared, para llevar agua o café. Su capacidad es de 750 ml. Mide 26 cm de alto y 7.5 cm de diámetro, con la tapa puesta, y pesa 420 g sin la caja. Tiene tapa de rosca, acabado mate y color negro. El paquete trae 1 botella nueva con su tapa, en su caja. Se lava a mano. No se debe meter al microondas ni al congelador. Sale en 1 día. Garantía: 90 días por fallas.
```

### link_producto · link
- accion: pegar
- largo: 27 de 2000 caracteres (GG-23)
- sale_de: link_producto

```
https://example.com/botella
```

### foto_1 · image_link
- accion: subir
- sale_de: foto_1
- archivo: botella_01.jpg
- que_muestra: 1 botella negra con su tapa, de frente
- origen: real
- medida: 1500x1500, jpg, 0.06 MB
- pedido: no_hace_falta

### foto_2 · additional_image_link
- accion: subir
- sale_de: foto_2
- archivo: botella_02.jpg
- que_muestra: 1 botella negra al lado de su caja
- origen: real
- medida: 1500x1500, jpg, 0.07 MB
- pedido: no_hace_falta

### disponibilidad · availability
- accion: elegir
- sale_de: disponibilidad
- valor: in_stock

### precio · price
- accion: pegar
- largo: 10 caracteres
- sale_de: precio

```
389.00 MXN
```

### condicion · condition
- accion: elegir
- sale_de: condicion
- valor: new

### marca · brand
- accion: pegar
- largo: 13 de 70 caracteres (GG-64)
- sale_de: marca

```
Marca Ejemplo
```

### codigo_de_barras · gtin
- accion: pegar
- largo: 13 de 14 caracteres (GG-68)
- sale_de: codigo_de_barras

```
9520000750015
```

### codigo_fabricante · mpn
- accion: pegar
- largo: 9 de 70 caracteres (GG-72)
- sale_de: codigo_fabricante

```
AND-750-N
```

### categoria_propia · product_type
- accion: pegar
- largo: 17 de 750 caracteres (GG-79)
- sale_de: categoria

```
Botellas térmicas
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
- largo: 16 de 200 caracteres (GG-91)
- sale_de: material

```
Acero inoxidable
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
420 g
```

## falta
nada

## confirmar_antes_de_pegar
- `GG-24`, `link_producto`: el link tiene que abrir esta botella, con el mismo precio y en stock.
- `GG-18`, `todos_los_textos`: lee los textos antes de subir el archivo. Van marcados como hechos con IA.
- `GG-27`, `foto`: Google toma cada foto de su link. Prueba que los dos abran.
- `GG-78`, `categoria`: es opcional y quedó afuera, porque la lista de Google no está en estas instrucciones.
- `GG-114` y `GG-115`, `cuenta`: carga en tu cuenta de Google el costo de envío y la política de devolución. Aquí no van, porque no nos los dijiste.
- `garantia`: van 90 días, y no los 30 que dijiste. En México, la ley fija 90 días como mínimo si se ofrece garantía. Se puede dar más, no menos: [Ley Federal de Protección al Consumidor, artículos 77 y 82](https://ccc.profeco.gob.mx/pdf/ley-federal-profeco.pdf), leída el 24-dic-2026. No pudimos comprobar que sea el texto que rige hoy. No es asesoría legal.
- `usos_con_riesgo`: la botella toca agua y café. No investigamos qué papeles pide México para vender algo así. Averígualo antes de publicar.
- No escribimos cuántas horas mantiene la temperatura, si es libre de BPA, si va al lavavajillas ni si se derrama, porque no lo sabes. Si te preguntan, no lo prometas.

## para_importar
- hoja completada: P05_google_importar.tsv
- copia de la original: no hay, porque es un archivo nuevo
- filas que se completaron: 1
