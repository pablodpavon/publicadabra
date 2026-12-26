> EJEMPLO INVENTADO: la persona, el negocio, el producto, el precio y el permiso no existen. Las fotos son dibujos que hacen de foto real en la prueba. En una publicación de verdad van fotos del producto.

<!-- fotos: ../../productos/P02_soporte_auriculares/fotos -->

# publicacion P02 · Soporte para auriculares · Mercado Libre Argentina

| dato | valor |
|---|---|
| producto | P02 |
| pagina | mercadolibre |
| canal | no_tiene |
| pais | argentina |
| estado | LISTA_PARA_PEGAR |
| forma_de_carga | pegar |
| textos_hechos_por | ia |
| largo_contado_por | programa |
| fecha_de_armado | 24-dic-2026 |

### titulo · Título
- accion: pegar
- largo: 56 de 60 caracteres (ML-01, sin_confirmar)
- sale_de: nombre, marca, modelo, colores

```
Soporte para auriculares Impresiones Ejemplo Torre negro
```

### nombre_de_familia · Nombre de familia (si la pantalla lo pide en lugar del título)
- accion: pegar
- largo: 56 de 60 caracteres (ML-13, sin_confirmar)
- sale_de: nombre, marca, modelo, colores

```
Soporte para auriculares Impresiones Ejemplo Torre negro
```

### categoria · Categoría
- accion: elegir
- sale_de: nombre
- valor: La más específica que ofrezca la pantalla para un soporte de auriculares

### catalogo · Ficha de catálogo, si la pantalla ofrece una
- accion: elegir
- sale_de: nombre, marca, modelo
- valor: Ninguna coincide

### foto_1 · Foto principal
- accion: subir
- sale_de: foto_1
- archivo: soporte_01.jpg
- que_muestra: 1 soporte negro con unos auriculares grises apoyados
- origen: real
- medida: 1500x1500, jpg, 0.08 MB
- pedido:

```
Usa la foto adjunta. Es una foto real de un producto que vendo: 1 soporte negro con unos auriculares grises apoyados.
Cambia solo el fondo: blanco puro, parejo, sin objetos, sin degradado y sin sombras marcadas.
No cambies el producto: ni la forma, ni las proporciones, ni el color, ni el brillo, ni la textura, ni la cantidad. Deja a la vista las líneas de capa, las uniones, los grabados y las marcas que tenga.
No agregues texto, logos, sellos, bordes, marcas de agua, personas ni otros objetos.
Si no puedes hacerlo sin tocar el producto, dímelo y no hagas la imagen.
```

### caracteristicas · Características
- accion: elegir
- sale_de: marca, modelo, material, colores, medidas, peso, terminacion

| caracteristica | valor | sale_de |
|---|---|---|
| Marca | Impresiones Ejemplo | marca |
| Modelo | Torre | modelo |
| Material | PETG | material |
| Color | Negro | colores |
| Alto | 24 cm | medidas |
| Ancho | 17 cm | medidas |
| Profundidad | 17 cm | medidas |
| Peso | 210 g | peso |
| Terminación | Mate | terminacion |

### codigo_de_barras · Código universal
- accion: elegir
- sale_de: codigo_de_barras
- valor: no_tiene

### motivo_sin_codigo · Por qué no tiene código, si la pantalla lo pregunta
- accion: elegir
- sale_de: codigo_de_barras, fabricado_o_reventa
- valor: Artesanal

### codigo_propio · SKU
- accion: pegar
- largo: 13 caracteres
- sale_de: codigo_propio

```
SOP-TORRE-NEG
```

### precio · Precio
- accion: pegar
- largo: 5 caracteres
- sale_de: precio

```
18000
```

### condicion · Condición
- accion: elegir
- sale_de: condicion
- valor: Nuevo

### garantia · Garantía
- accion: elegir
- sale_de: garantia
- valor: Garantía legal: 6 meses por fallas

### descripcion · Descripción
- accion: pegar
- largo: 556 de 50000 caracteres (ML-48, sin_confirmar)
- sale_de: nombre, para_que_sirve, fabricacion, material, colores, terminacion, medidas, medidas_detalle, peso, que_incluye, no_incluye, como_se_probo, para_que_no_sirve, cuidados, disponibilidad, dias_de_despacho, garantia

```
Soporte de escritorio para apoyar los auriculares cuando no los usás. Lo imprimo en 3D, en PETG negro. Es mate y se ven las líneas de la impresión.

Medidas: 24 cm de alto. La base es redonda, de 17 cm. Medido sin los auriculares.
Peso sin la caja: 210 g.
Qué recibís: 1 soporte. Los auriculares de la foto no vienen.
Prueba: el mío tiene hace dos meses unos auriculares de 280 g y sigue igual. No cuelgues otras cosas.
Cuidados: se limpia con un paño seco.
Entrega: lo hago cuando me lo comprás y lo despacho en 4 días.
Garantía legal: 6 meses por fallas.
```

## falta
nada

## confirmar_antes_de_pegar
- `LI-01`, `permiso_del_autor`: no vimos el mail del autor. Releelo antes de publicar: tiene que decir que podés vender la pieza impresa. Si puso una fecha o un tope, respetalos.
- `ML-47`, `garantia`: va la de la ley, 6 meses, y no los 30 días que dijiste. En Argentina se puede dar más, no menos: [ley 24.240, artículos 11 y 37](https://www.argentina.gob.ar/normativa/nacional/ley-24240-638/actualizacion), leída el 24-dic-2026. No es asesoría legal.
- `ML-02`, `foto_1`: si tu categoría es de Tecnología, la portada va con fondo blanco y la tuya es gris. Sacala de nuevo o usá el pedido que está en `foto_1`, y compará el resultado con la foto real antes de subirlo.
- `ML-67`, `foto_1`: se ven unos auriculares que no vienen. El texto lo aclara, pero conviene una portada del soporte solo.
- `ML-63`, `foto`: hay una sola foto y conviene llegar a tres, desde distintos ángulos.
- `ML-70`, `foto_1`: si la categoría queda en Hogar y muebles, la portada va en un ambiente de la casa.
- `ML-01` y `ML-13`, `titulo` y `nombre_de_familia`: confirmá si tu pantalla acepta 60 caracteres. Si muestra otro número, vale ese.
- `ML-45`, `stock`: se fabrica a pedido y no sabemos qué pide la pantalla. No pusimos una cantidad: la decidís vos.
- `ML-25`, `caracteristicas`: usá las filas que muestre tu categoría. Si pide otra obligatoria, decímela.
