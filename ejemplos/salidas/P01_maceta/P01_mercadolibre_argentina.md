> EJEMPLO INVENTADO: la persona, el negocio, el producto y el precio no existen. Las fotos son dibujos que hacen de foto real en la prueba. En una publicación de verdad van fotos del producto.

<!-- fotos: ../../productos/P01_maceta/fotos -->

# publicacion P01 · Maceta con plato · Mercado Libre Argentina

| dato | valor |
|---|---|
| producto | P01 |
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
- largo: 59 de 60 caracteres (ML-01, sin_confirmar)
- sale_de: nombre, forma, marca, modelo, material, medidas

```
Maceta geométrica con plato Taller Ejemplo Prisma PLA 12 cm
```

### nombre_de_familia · Nombre de familia (si la pantalla lo pide en lugar del título)
- accion: pegar
- largo: 59 de 60 caracteres (ML-13, sin_confirmar)
- sale_de: nombre, forma, marca, modelo, material, medidas

```
Maceta geométrica con plato Taller Ejemplo Prisma PLA 12 cm
```

### categoria · Categoría
- accion: elegir
- sale_de: nombre
- valor: La más específica que ofrezca la pantalla para una maceta

### catalogo · Ficha de catálogo, si la pantalla ofrece una
- accion: elegir
- sale_de: nombre, marca, modelo
- valor: Ninguna coincide

### foto_1 · Foto principal
- accion: subir
- sale_de: foto_1
- archivo: maceta_01.jpg
- que_muestra: 1 maceta blanca con su plato y una planta
- origen: real
- medida: 1500x1500, jpg, 0.08 MB
- pedido: no_hace_falta

### foto_2 · Foto 2
- accion: subir
- sale_de: foto_3
- archivo: maceta_03.jpg
- que_muestra: 1 maceta negra con su plato y una planta
- origen: real
- medida: 1500x1500, jpg, 0.09 MB
- pedido: no_hace_falta

### foto_3 · Foto 3
- accion: subir
- sale_de: foto_4
- archivo: maceta_04.jpg
- que_muestra: 1 maceta terracota con su plato y una planta
- origen: real
- medida: 1500x1500, jpg, 0.09 MB
- pedido: no_hace_falta

### caracteristicas · Características
- accion: elegir
- sale_de: marca, modelo, material, medidas, peso, forma, terminacion, que_incluye

| caracteristica | valor | sale_de |
|---|---|---|
| Marca | Taller Ejemplo | marca |
| Modelo | Prisma | modelo |
| Material | PLA | material |
| Alto | 12 cm | medidas |
| Ancho | 12 cm | medidas |
| Profundidad | 12 cm | medidas |
| Peso | 180 g | peso |
| Forma | Geométrica | forma |
| Terminación | Mate | terminacion |
| Incluye plato | Sí | que_incluye |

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
| v1 | Color: Blanco | no_aplica | no_aplica | MAC-PRISMA-BLA | no_tiene | 15000 ARS | a_pedido | foto_1 | no_aplica | no_aplica |
| v2 | Color: Negro | no_aplica | no_aplica | MAC-PRISMA-NEG | no_tiene | 15000 ARS | a_pedido | foto_2 | no_aplica | no_aplica |
| v3 | Color: Terracota | no_aplica | no_aplica | MAC-PRISMA-TER | no_tiene | 15000 ARS | a_pedido | foto_3 | no_aplica | no_aplica |

### precio · Precio
- accion: pegar
- largo: 5 caracteres
- sale_de: precio

```
15000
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
- largo: 541 de 50000 caracteres (ML-48, sin_confirmar)
- sale_de: nombre, para_que_sirve, quien_lo_diseno, fabricacion, material, forma, terminacion, medidas, medidas_detalle, peso, que_incluye, no_incluye, colores, cuidados, para_que_no_sirve, disponibilidad, dias_de_despacho, garantia

```
Maceta con plato para plantas chicas de interior. La diseñé yo y la imprimo en 3D, en PLA. Tiene forma geométrica y terminación mate.

Medidas: 12 cm de alto, 12 cm de ancho y 12 cm de profundidad, sin contar el plato.
Peso sin la caja: 180 g.
Qué recibís: 1 maceta y 1 plato. La planta de la foto no viene.
Colores: blanco, negro y terracota. Elegí el tuyo antes de comprar.
Cuidados: se limpia con un paño húmedo. No la dejes al sol fuerte.
Entrega: la hago cuando me la comprás y la despacho en 3 días.
Garantía legal: 6 meses por fallas.
```

## falta
nada

## confirmar_antes_de_pegar
- `ML-67`, `foto`: la foto de los tres colores juntos quedó afuera a propósito. En esta página no va.
- `ML-63`, `foto`: hay 3 fotos, pero es una por color y todas de frente. Conviene sumar otras, desde distintos ángulos.
- `ML-01` y `ML-13`, `titulo` y `nombre_de_familia`: confirmá si tu pantalla acepta 60 caracteres. Si muestra otro número, vale ese.
- `ML-70`, `foto_1`: si la categoría queda en Hogar y muebles, la portada va en un ambiente de la casa.
- `ML-45`, `stock`: se fabrica a pedido y no sabemos qué pide la pantalla. No pusimos una cantidad: la decidís vos.
- `ML-25`, `caracteristicas`: usá las filas que muestre tu categoría. Si pide otra obligatoria, decímela.
- `ML-47`, `garantia`: va la de la ley, 6 meses, y no los 30 días que dijiste. En Argentina se puede dar más, no menos: [ley 24.240, artículos 11 y 37](https://www.argentina.gob.ar/normativa/nacional/ley-24240-638/actualizacion), leída el 24-dic-2026. No es asesoría legal.
