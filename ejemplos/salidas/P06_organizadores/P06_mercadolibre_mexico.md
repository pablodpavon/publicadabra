> EJEMPLO INVENTADO: la persona, el negocio, el producto y el precio no existen. Las fotos son dibujos que hacen de foto real en la prueba. En una publicación de verdad van fotos del producto.

<!-- fotos: ../../productos/P06_organizadores -->

# publicacion P06 · Juego de 4 organizadores de cajón · Mercado Libre México

| dato | valor |
|---|---|
| producto | P06 |
| pagina | mercadolibre |
| canal | no_tiene |
| pais | mexico |
| estado | LISTA_PARA_PEGAR |
| forma_de_carga | pegar |
| textos_hechos_por | ia |
| largo_contado_por | programa |
| fecha_de_armado | 24-dic-2026 |

### titulo · Título
- accion: pegar
- largo: 58 de 60 caracteres (ML-01, sin_confirmar)
- sale_de: nombre, cantidad, material, colores, medidas

```
Juego de 4 organizadores de cajón PLA blanco 5 x 8 x 24 cm
```

### nombre_de_familia · Nombre de familia (si la pantalla lo pide en lugar del título)
- accion: pegar
- largo: 58 de 60 caracteres (ML-13, sin_confirmar)
- sale_de: nombre, cantidad, material, colores, medidas

```
Juego de 4 organizadores de cajón PLA blanco 5 x 8 x 24 cm
```

### categoria · Categoría
- accion: elegir
- sale_de: nombre
- valor: La más específica que ofrezca la pantalla para organizadores de cajón

### catalogo · Ficha de catálogo, si la pantalla ofrece una
- accion: elegir
- sale_de: nombre, marca, modelo
- valor: Ninguna coincide

### foto_1 · Foto principal
- accion: subir
- sale_de: foto_2
- archivo: fotos_vuelta_2/organizadores_02.jpg
- que_muestra: 4 organizadores blancos iguales, vacíos, desde arriba
- origen: real
- medida: 1500x1500, jpg, 0.07 MB
- pedido: no_hace_falta

### caracteristicas · Características
- accion: elegir
- sale_de: marca, modelo, material, colores, cantidad, medidas, peso, terminacion

| caracteristica | valor | sale_de |
|---|---|---|
| Marca | Orden Ejemplo | marca |
| Modelo | Cajón 4 | modelo |
| Material | PLA | material |
| Color | Blanco | colores |
| Unidades por juego | 4 | cantidad |
| Alto de cada organizador | 5 cm | medidas |
| Ancho de cada organizador | 8 cm | medidas |
| Profundidad de cada organizador | 24 cm | medidas |
| Peso de los 4 juntos | 340 g | peso |
| Acabado | Mate | terminacion |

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
- largo: 11 caracteres
- sale_de: codigo_propio

```
ORG-CAJON-4
```

### precio · Precio
- accion: pegar
- largo: 3 caracteres
- sale_de: precio

```
249
```

### stock · Unidades disponibles
- accion: pegar
- largo: 2 caracteres
- sale_de: stock

```
10
```

### condicion · Condición
- accion: elegir
- sale_de: condicion
- valor: Nuevo

### garantia · Garantía
- accion: elegir
- sale_de: garantia
- valor: Garantía: 90 días por fallas

### descripcion · Descripción
- accion: pegar
- largo: 486 de 50000 caracteres (ML-48, sin_confirmar)
- sale_de: nombre, cantidad, para_que_sirve, quien_lo_diseno, fabricacion, material, colores, terminacion, medidas, medidas_detalle, peso, que_incluye, no_incluye, cuidados, dias_de_despacho, garantia

```
Juego de 4 organizadores de cajón para separar lápices, clips y cables. Los diseñé yo y los imprimo en 3D, en PLA blanco, con acabado mate.

Medidas de cada organizador: 5 cm de alto, 8 cm de ancho y 24 cm de profundidad. Mide tu cajón antes de comprar.
Peso de los 4 juntos, sin la caja: 340 g.
Qué recibes: 4 organizadores iguales. El cajón, los lápices, los clips y los cables no vienen.
Cuidados: se limpian con un trapo húmedo.
Envío: salen en 2 días.
Garantía: 90 días por fallas.
```

## falta
nada

## confirmar_antes_de_pegar
- `ML-01` y `ML-13`, `titulo` y `nombre_de_familia`: confirma si tu pantalla acepta 60 caracteres. Si muestra otro número, vale ese.
- `ML-03`, `titulo`: en las páginas de Argentina aconsejan poner la marca. No lo comprobamos en México. Si la prefieres a las medidas, queda así, en 58 caracteres: Juego de 4 organizadores de cajón Orden Ejemplo PLA blanco
- `ML-63`, `foto`: hay una sola foto. Conviene sumar otras reales: un organizador al lado de una regla, la superficie de cerca y los cuatro dentro de un cajón.
- `ML-34`, `codigo_de_barras`: si la pantalla no te deja dejarlo vacío, busca "No aplica".
- `ML-25`, `caracteristicas`: usa las filas que muestre tu categoría. Si pide otra obligatoria, dímela.
- `ML-47`, `garantia`: van 90 días, y no los 30 que dijiste. En México, la ley fija 90 días como mínimo si se ofrece garantía. Se puede dar más, no menos: [Ley Federal de Protección al Consumidor, artículos 77 y 82](https://ccc.profeco.gob.mx/pdf/ley-federal-profeco.pdf), leída el 24-dic-2026. No pudimos comprobar que sea el texto que rige hoy. No es asesoría legal.
- `stock`: son juegos de 4, no organizadores sueltos.
