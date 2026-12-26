> EJEMPLO INVENTADO: la persona, el negocio, el producto, el precio y los papeles no existen. Las fotos son dibujos que hacen de foto real en la prueba. En una publicación de verdad van fotos del producto.

<!-- fotos: ../../productos/P03_dinosaurio/fotos -->

# publicacion P03 · Dinosaurio articulado · Mercado Libre Argentina

| dato | valor |
|---|---|
| producto | P03 |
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
- sale_de: nombre, marca, modelo, material, medidas

```
Dinosaurio articulado Juguetes Ejemplo Dino 18 PLA 18 cm
```

### nombre_de_familia · Nombre de familia (si la pantalla lo pide en lugar del título)
- accion: pegar
- largo: 56 de 60 caracteres (ML-13, sin_confirmar)
- sale_de: nombre, marca, modelo, material, medidas

```
Dinosaurio articulado Juguetes Ejemplo Dino 18 PLA 18 cm
```

### categoria · Categoría
- accion: elegir
- sale_de: nombre, para_que_sirve
- valor: La más específica que ofrezca la pantalla para un dinosaurio de juguete

### catalogo · Ficha de catálogo, si la pantalla ofrece una
- accion: elegir
- sale_de: nombre, marca, modelo
- valor: Ninguna coincide

### foto_1 · Foto principal
- accion: subir
- sale_de: foto_1
- archivo: dinosaurio_01.jpg
- que_muestra: 1 dinosaurio verde, de costado
- origen: real
- medida: 1500x1500, jpg, 0.08 MB
- pedido: no_hace_falta

### foto_2 · Foto 2
- accion: subir
- sale_de: foto_3
- archivo: dinosaurio_03.jpg
- que_muestra: 1 dinosaurio naranja, de costado
- origen: real
- medida: 1500x1500, jpg, 0.08 MB
- pedido: no_hace_falta

### caracteristicas · Características
- accion: elegir
- sale_de: marca, modelo, material, medidas, peso, terminacion, edad, pais_de_origen

| caracteristica | valor | sale_de |
|---|---|---|
| Marca | Juguetes Ejemplo | marca |
| Modelo | Dino 18 | modelo |
| Material | PLA | material |
| Largo | 18 cm | medidas |
| Alto | 6 cm | medidas |
| Ancho | 5 cm | medidas |
| Peso | 70 g | peso |
| Terminación | Mate | terminacion |
| Edad mínima | 4 años | edad |
| País de origen | Argentina | pais_de_origen |

### codigo_de_barras · Código universal
- accion: elegir
- sale_de: codigo_de_barras
- valor: no_tiene

### motivo_sin_codigo · Por qué no tiene código, si la pantalla lo pregunta
- accion: elegir
- sale_de: codigo_de_barras, fabricado_o_reventa
- valor: Artesanal

### variantes · Variantes
- accion: elegir
- sale_de: variantes

| variante | opcion_1 | opcion_2 | opcion_3 | codigo_propio | codigo_de_barras | precio | stock | fotos | titulo | codigo_fabricante |
|---|---|---|---|---|---|---|---|---|---|---|
| v1 | Color: Verde | no_aplica | no_aplica | DINO-18-VER | no_tiene | 12000 ARS | 6 | foto_1 | no_aplica | no_aplica |
| v2 | Color: Naranja | no_aplica | no_aplica | DINO-18-NAR | no_tiene | 12000 ARS | 6 | foto_2 | no_aplica | no_aplica |

### precio · Precio
- accion: pegar
- largo: 5 caracteres
- sale_de: precio

```
12000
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
- largo: 668 de 50000 caracteres (ML-48, sin_confirmar)
- sale_de: nombre, para_que_sirve, para_quien, edad, quien_lo_diseno, fabricacion, material, terminacion, otro_movimiento, medidas, medidas_detalle, peso, que_incluye, cantidad, colores, cuidados, papel_ensayo, papel_declaracion, papel_qr, disponibilidad, dias_de_despacho, garantia

```
Dinosaurio articulado para que jueguen chicos y chicas desde 4 años. Lo diseñé yo y lo imprimo en 3D, en PLA, con terminación mate. Se mueve porque tiene la cola y el cuerpo en partes.

Medidas: 18 cm de largo, de la cabeza a la cola, 6 cm de alto y 5 cm de ancho.
Peso sin la caja: 70 g.
Qué recibís: 1 dinosaurio ya armado, del color que elijas.
Colores: verde y naranja. Elegí el tuyo antes de comprar. Se vende de a uno.
Cuidados: se limpia con un paño seco.
Documentación del juguete: ensayo EJEMPLO-0001, declaración jurada del 20-dic-2026 y código QR en la etiqueta del envase.
Entrega: está en stock y lo despacho en 2 días.
Garantía legal: 6 meses por fallas.
```

## falta
nada

## confirmar_antes_de_pegar
- `JU-01`, `JU-02` y `JU-03`, `papel_ensayo`, `papel_declaracion` y `papel_qr`: es un juguete y anotamos los tres papeles como nos los contaste. No los vimos. Fijate que el ensayo siga vigente: vence al año.
- `ML-47`, `garantia`: va la de la ley, 6 meses, y no los 30 días que dijiste. En Argentina se puede dar más, no menos: [ley 24.240, artículos 11 y 37](https://www.argentina.gob.ar/normativa/nacional/ley-24240-638/actualizacion), leída el 24-dic-2026. No es asesoría legal.
- `ML-67`, `foto`: la foto de los dos dinosaurios juntos quedó afuera a propósito. En esta página no va.
- `ML-63`, `foto`: hay 2 fotos y conviene llegar a 3 o más, desde distintos ángulos. Sacá otra de cada color.
- `ML-69`, `foto`: en Juguetes, la página aconseja mostrarlo en su ambiente de uso. Puede ser una de las que sumes.
- `ML-01` y `ML-13`, `titulo` y `nombre_de_familia`: confirmá si tu pantalla acepta 60 caracteres. Si muestra otro número, vale ese.
- `ML-45`, `stock`: son 6 de cada color. Cargá 6 en cada variante, no 12.
- `ML-25`, `caracteristicas`: usá las filas que muestre tu categoría. Si pide otra obligatoria, decímela.
