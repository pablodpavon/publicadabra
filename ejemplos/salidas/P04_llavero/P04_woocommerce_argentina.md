> EJEMPLO INVENTADO: la persona, el negocio, el producto y el precio no existen. Las fotos son dibujos que hacen de foto real en la prueba. En una publicación de verdad van fotos del producto.

<!-- fotos: ../../productos/P04_llavero/fotos -->

# publicacion P04 · Llavero Ejemplín · WooCommerce Argentina

| dato | valor |
|---|---|
| producto | P04 |
| pagina | woocommerce |
| canal | no_tiene |
| pais | argentina |
| estado | LISTA_PARA_PEGAR |
| forma_de_carga | pegar |
| textos_hechos_por | ia |
| largo_contado_por | programa |
| fecha_de_armado | 24-dic-2026 |

### tipo_de_producto · Type
- accion: elegir
- sale_de: tiene_variantes
- valor: El de un producto sin variantes, con el nombre que muestre tu pantalla

### codigo_propio · SKU
- accion: pegar
- largo: 12 caracteres
- sale_de: codigo_propio

```
LLA-EJEMPLIN
```

### codigo_de_barras · GTIN, UPC, EAN, or ISBN (no tiene: dejalo vacío)
- accion: elegir
- sale_de: codigo_de_barras
- valor: no_tiene

### codigo_fabricante · MPN
- accion: pegar
- largo: 12 de 70 caracteres (WC-22)
- sale_de: codigo_fabricante

```
LLA-EJEMPLIN
```

### titulo · Name
- accion: pegar
- largo: 29 caracteres
- sale_de: nombre, material, medidas

```
Llavero Ejemplín, PLA, 5,5 cm
```

### visibilidad · Published
- accion: elegir
- sale_de: no sale de la ficha
- valor: Borrador

### descripcion_corta · Short description
- accion: pegar
- largo: 154 caracteres
- sale_de: nombre, colores, material, fabricacion, para_que_sirve, medidas, medidas_detalle

```
Llavero azul y amarillo de PLA, impreso en 3D, para las llaves o la mochila. Mide 5,5 cm de alto, 4 cm de ancho y 0,4 cm de grosor, sin contar la argolla.
```

### descripcion · Description
- accion: pegar
- largo: 506 de 5000 caracteres (WC-07)
- sale_de: nombre, para_que_sirve, otro_personaje, fabricacion, material, terminacion, medidas, medidas_detalle, peso, que_incluye, no_incluye, colores, cuidados, disponibilidad, dias_de_despacho

```
Ejemplín es un personaje que dibujé yo, de una historieta que publico. Acá lo tenés hecho llavero, para llevar las llaves o colgar de la mochila. Lo imprimo en 3D, en PLA, con terminación mate, y lleva una argolla de metal. Mide 5,5 cm de alto, 4 cm de ancho y 0,4 cm de grosor, sin contar la argolla, y pesa 12 g sin el sobre. Recibís 1 llavero con su argolla, en su cartón; la llave de la foto no viene. Es azul y amarillo. Para limpiarlo alcanza con un paño seco. Lo tengo listo y lo despacho en 2 días.
```

### disponibilidad · In stock?
- accion: elegir
- sale_de: disponibilidad
- valor: En stock

### stock · Stock
- accion: pegar
- largo: 2 caracteres
- sale_de: stock

```
20
```

### paquete_peso · Weight (kg)
- accion: pegar
- largo: 4 caracteres
- sale_de: paquete_peso

```
0.05
```

### paquete_medidas · Length (cm), Width (cm) y Height (cm)
- accion: pegar
- largo: 10 caracteres
- sale_de: paquete_medidas

```
14 x 9 x 2
```

### precio · Regular price
- accion: pegar
- largo: 4 caracteres
- sale_de: precio

```
4500
```

### categoria · Categories
- accion: elegir
- sale_de: nombre
- valor: La tuya que más se acerque. Si no tenés ninguna, te proponemos crear Llaveros

### etiquetas · Tags
- accion: pegar
- largo: 59 caracteres
- sale_de: nombre, como_lo_llaman, para_que_sirve, modelo, otro_personaje

```
llavero, portallaves, llaves, mochila, Ejemplín, historieta
```

### foto_1 · Images, foto principal
- accion: subir
- sale_de: foto_1
- archivo: llavero_01.jpg
- que_muestra: 1 llavero azul y amarillo con un personaje, su argolla y una llave
- origen: real
- medida: 1500x1500, jpg, 0.09 MB
- pedido: no_hace_falta

### foto_2 · Images, segunda foto
- accion: subir
- sale_de: foto_2
- archivo: llavero_02.jpg
- que_muestra: 1 llavero en su cartón, que dice "Ejemplín, la serie, temporada 2"
- origen: real
- medida: 1500x1500, jpg, 0.11 MB
- pedido: no_hace_falta

### marca · Brands
- accion: pegar
- largo: 16 caracteres
- sale_de: marca

```
Llaveros Ejemplo
```

### caracteristicas · Atributos
- accion: elegir
- sale_de: material, colores, terminacion, medidas

| caracteristica | valor | sale_de |
|---|---|---|
| Material | PLA, con argolla de metal | material |
| Color | Azul y amarillo | colores |
| Terminación | Mate | terminacion |
| Medidas sin la argolla | 5,5 x 4 x 0,4 cm | medidas |

### texto_alternativo_1 · Texto alternativo 1
- accion: pegar
- largo: 69 caracteres
- sale_de: foto_1, modelo

```
Llavero azul con Ejemplín en amarillo, su argolla y una llave al lado
```

### texto_alternativo_2 · Texto alternativo 2
- accion: pegar
- largo: 83 caracteres
- sale_de: foto_2, modelo

```
Llavero azul y amarillo de Ejemplín en su cartón, que lleva el nombre del personaje
```

### color · Color, en la pestaña Google for WooCommerce
- accion: pegar
- largo: 15 caracteres
- sale_de: colores

```
Azul y amarillo
```

### material · Material, en la pestaña Google for WooCommerce
- accion: pegar
- largo: 9 caracteres
- sale_de: material

```
PLA/metal
```

## falta
nada

## confirmar_antes_de_pegar
- `WC-48`, `visibilidad`: es un producto nuevo y entra como borrador. Miralo y después publicalo.
- `tipo_de_producto`: no comprobamos cómo se llama en tu pantalla. Es el que no lleva variantes.
- `WC-44`, `paquete_medidas`: cada número va en su casilla: 14 de largo, que es la profundidad que nos dijiste, 9 de ancho y 2 de alto. Es el paquete cerrado, no el llavero.
- `paquete_peso`: 0.05 es en kilos. Si tu tienda usa otra unidad, cambialo.
- `WC-23`, `WC-28`, `WC-29` y `WC-30`: la marca, el MPN, el color y el material se cargan también en la pestaña Google for WooCommerce, si usás esa extensión. Si no la tenés, salteá esos campos.
- `MP-05`, `foto_2`: el personaje y la serie que nombra el cartón son tuyos, según nos dijiste. Tené a mano tus dibujos y la historieta publicada, por si te lo preguntan. Ese texto está impreso en el cartón, no agregado a la foto.
- `GG-36`, `foto_1`: se ve una llave que no viene. El texto lo aclara. Si conectás la tienda con Google, cambiala antes por una foto del llavero solo.
- `foto`: hay 2 fotos. Conviene sumar otras reales: el llavero solo, sin la llave; al lado de una regla; y colgado de una mochila.
- `garantia`: en los textos no la nombramos. Si tu pantalla la pide, va "Garantía legal: 6 meses por fallas", aunque no des una tuya. En Argentina se puede dar más, no menos: [ley 24.240, artículos 11 y 37](https://www.argentina.gob.ar/normativa/nacional/ley-24240-638/actualizacion), leída el 24-dic-2026. No es asesoría legal.
- `WC-79` y `WC-80`, `cuenta`: si conectás la tienda con Google, hacen falta https, un medio de pago, la política de devolución y un dato de contacto. Usá un solo complemento para mandar productos.
