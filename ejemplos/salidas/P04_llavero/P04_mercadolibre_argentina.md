> EJEMPLO INVENTADO: la persona, el negocio, el producto y el precio no existen. Las fotos son dibujos que hacen de foto real en la prueba. En una publicación de verdad van fotos del producto.

<!-- fotos: ../../productos/P04_llavero/fotos -->

# publicacion P04 · Llavero Ejemplín · Mercado Libre Argentina

| dato | valor |
|---|---|
| producto | P04 |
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
- largo: 50 de 60 caracteres (ML-01, sin_confirmar)
- sale_de: nombre, para_que_sirve, modelo, marca, material

```
Llavero para mochila Ejemplín Llaveros Ejemplo PLA
```

### nombre_de_familia · Nombre de familia (si la pantalla lo pide en lugar del título)
- accion: pegar
- largo: 50 de 60 caracteres (ML-13, sin_confirmar)
- sale_de: nombre, para_que_sirve, modelo, marca, material

```
Llavero para mochila Ejemplín Llaveros Ejemplo PLA
```

### categoria · Categoría
- accion: elegir
- sale_de: nombre
- valor: La más específica que ofrezca la pantalla para un llavero

### catalogo · Ficha de catálogo, si la pantalla ofrece una
- accion: elegir
- sale_de: nombre, marca, modelo
- valor: Ninguna coincide

### foto_1 · Foto principal
- accion: subir
- sale_de: foto_1
- archivo: llavero_01.jpg
- que_muestra: 1 llavero azul y amarillo con un personaje, su argolla y una llave
- origen: real
- medida: 1500x1500, jpg, 0.09 MB
- pedido: no_hace_falta

### foto_2 · Foto 2
- accion: subir
- sale_de: foto_2
- archivo: llavero_02.jpg
- que_muestra: 1 llavero en su cartón, que dice "Ejemplín, la serie, temporada 2"
- origen: real
- medida: 1500x1500, jpg, 0.11 MB
- pedido: no_hace_falta

### caracteristicas · Características
- accion: elegir
- sale_de: marca, modelo, material, medidas, peso, colores, terminacion

| caracteristica | valor | sale_de |
|---|---|---|
| Marca | Llaveros Ejemplo | marca |
| Modelo | Ejemplín | modelo |
| Material | PLA, con argolla de metal | material |
| Alto | 5,5 cm | medidas |
| Ancho | 4 cm | medidas |
| Grosor | 0,4 cm | medidas |
| Peso | 12 g | peso |
| Color | Azul y amarillo | colores |
| Terminación | Mate | terminacion |

### codigo_de_barras · Código universal
- accion: elegir
- sale_de: codigo_de_barras
- valor: no_tiene

### motivo_sin_codigo · Por qué no tiene código, si la pantalla lo pregunta
- accion: elegir
- sale_de: codigo_de_barras, fabricado_o_reventa
- valor: Artesanal

### codigo_propio · Código propio (SKU)
- accion: pegar
- largo: 12 caracteres
- sale_de: codigo_propio

```
LLA-EJEMPLIN
```

### precio · Precio
- accion: pegar
- largo: 4 caracteres
- sale_de: precio

```
4500
```

### stock · Stock
- accion: pegar
- largo: 2 caracteres
- sale_de: stock

```
20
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
- largo: 507 de 50000 caracteres (ML-48, sin_confirmar)
- sale_de: nombre, para_que_sirve, otro_personaje, fabricacion, material, terminacion, medidas, medidas_detalle, peso, que_incluye, no_incluye, colores, cuidados, disponibilidad, dias_de_despacho

```
Llavero para llevar las llaves o colgar de la mochila. Ejemplín es un personaje que dibujé yo, de una historieta que publico. Lo imprimo en 3D, en PLA, con terminación mate, y lleva una argolla de metal.

Medidas: 5,5 cm de alto, 4 cm de ancho y 0,4 cm de grosor, sin contar la argolla.
Peso sin el sobre: 12 g.
Qué recibís: 1 llavero con su argolla, en su cartón. La llave de la foto no viene.
Colores: azul y amarillo.
Cuidados: se limpia con un paño seco.
Entrega: lo tengo listo y lo despacho en 2 días.
```

## falta
nada

## confirmar_antes_de_pegar
- `ML-67`, `foto_1`: se ve una llave que no viene. El texto lo aclara, pero conviene cambiarla por una foto del llavero solo.
- `ML-60`, `foto_1`: el llavero ocupa unas dos terceras partes del alto y esta página aconseja que llene casi toda la foto. Si la sacás de nuevo, acercate.
- `ML-63` y `ML-68`, `foto`: esta página aconseja al menos 3 y hay 2. La del cartón va segunda. Conviene sumar el llavero al lado de una regla y colgado de una mochila.
- `ML-75` y `ML-65`, `foto_2`: el personaje y la serie que nombra el cartón son tuyos, según nos dijiste. Tené a mano tus dibujos y la historieta publicada, por si te lo preguntan. Ese texto está impreso en el cartón, no agregado a la foto.
- `ML-01` y `ML-13`, `titulo` y `nombre_de_familia`: confirmá si tu pantalla acepta 60 caracteres. Si muestra otro número, vale ese.
- `ML-25`, `caracteristicas`: usá las filas que muestre tu categoría. Si pide otra obligatoria, decímela.
- `ML-47`, `garantia`: va la de la ley, 6 meses, aunque no des una tuya. En Argentina se puede dar más, no menos: [ley 24.240, artículos 11 y 37](https://www.argentina.gob.ar/normativa/nacional/ley-24240-638/actualizacion), leída el 24-dic-2026. No es asesoría legal.
