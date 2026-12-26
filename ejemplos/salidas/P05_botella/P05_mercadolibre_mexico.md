> EJEMPLO INVENTADO: la persona, el negocio, el producto y el precio no existen. Las fotos son dibujos que hacen de foto real en la prueba. En una publicación de verdad van fotos del producto.

<!-- fotos: ../../productos/P05_botella/fotos -->

# publicacion P05 · Botella térmica · Mercado Libre México

| dato | valor |
|---|---|
| producto | P05 |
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
- largo: 59 de 60 caracteres (ML-01, sin_confirmar)
- sale_de: nombre, marca, modelo, material, otro_capacidad

```
Botella térmica Marca Ejemplo Andes acero inoxidable 750 ml
```

### nombre_de_familia · Nombre de familia (si la pantalla lo pide en lugar del título)
- accion: pegar
- largo: 59 de 60 caracteres (ML-13, sin_confirmar)
- sale_de: nombre, marca, modelo, material, otro_capacidad

```
Botella térmica Marca Ejemplo Andes acero inoxidable 750 ml
```

### categoria · Categoría
- accion: elegir
- sale_de: nombre, categoria
- valor: La más específica que ofrezca la pantalla para una botella térmica

### catalogo · Ficha de catálogo, si la pantalla ofrece una
- accion: elegir
- sale_de: nombre, marca, modelo, colores, otro_capacidad, codigo_de_barras
- valor: Solo la que sea exactamente esta: Marca Ejemplo, Andes, negra, 750 ml, código 9520000750015. Si no está, ninguna coincide

### foto_1 · Foto principal
- accion: subir
- sale_de: foto_1
- archivo: botella_01.jpg
- que_muestra: 1 botella negra con su tapa, de frente
- origen: real
- medida: 1500x1500, jpg, 0.06 MB
- pedido: no_hace_falta

### foto_2 · Foto 2
- accion: subir
- sale_de: foto_2
- archivo: botella_02.jpg
- que_muestra: 1 botella negra al lado de su caja
- origen: real
- medida: 1500x1500, jpg, 0.07 MB
- pedido: no_hace_falta

### caracteristicas · Características
- accion: elegir
- sale_de: marca, modelo, material, otro_capacidad, colores, otro_pared, otro_tapa, terminacion, medidas, peso, codigo_fabricante, pais_de_origen

| caracteristica | valor | sale_de |
|---|---|---|
| Marca | Marca Ejemplo | marca |
| Modelo | Andes | modelo |
| Material | Acero inoxidable | material |
| Capacidad | 750 ml | otro_capacidad |
| Color | Negro | colores |
| Pared | Doble | otro_pared |
| Tapa | De rosca | otro_tapa |
| Acabado | Mate | terminacion |
| Alto | 26 cm | medidas |
| Diámetro | 7.5 cm | medidas |
| Peso | 420 g | peso |
| Código del fabricante | AND-750-N | codigo_fabricante |
| País de origen | China | pais_de_origen |

### codigo_de_barras · Código universal
- accion: pegar
- largo: 13 caracteres
- sale_de: codigo_de_barras

```
9520000750015
```

### codigo_propio · Código propio (SKU)
- accion: pegar
- largo: 15 caracteres
- sale_de: codigo_propio

```
BOT-ANDES-750-N
```

### precio · Precio
- accion: pegar
- largo: 3 caracteres
- sale_de: precio

```
389
```

### stock · Cantidad
- accion: pegar
- largo: 2 caracteres
- sale_de: stock

```
35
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
- largo: 461 de 50000 caracteres (ML-48, sin_confirmar)
- sale_de: nombre, marca, modelo, para_que_sirve, material, otro_pared, otro_tapa, terminacion, otro_capacidad, medidas, medidas_detalle, peso, colores, condicion, que_incluye, cuidados, para_que_no_sirve, disponibilidad, dias_de_despacho, garantia

```
Botella térmica Marca Ejemplo, modelo Andes, para llevar agua o café. Es de acero inoxidable con doble pared, tiene tapa de rosca y acabado mate.

Capacidad: 750 ml.
Medidas: 26 cm de alto y 7.5 cm de diámetro, con la tapa puesta.
Peso sin la caja: 420 g.
Color: negro.
Qué recibes: 1 botella nueva con su tapa, en su caja.
Cuidados: lávala a mano. No la metas al microondas ni al congelador.
Envío: la tengo lista y sale en 1 día.
Garantía: 90 días por fallas.
```

## falta
nada

## confirmar_antes_de_pegar
- `ML-01` y `ML-13`, `titulo` y `nombre_de_familia`: confirma si tu pantalla acepta 60 caracteres. Si muestra otro número, vale ese.
- `ML-22`, `catalogo`: si te ofrece una ficha, compara el código de barras cifra por cifra antes de unirte.
- `ML-63`, `foto`: hay 2 y conviene tener al menos 3. Súmale una junto a una regla, una de cerca o una con la tapa quitada.
- `ML-75`, `foto`: se ve el nombre de la marca porque la botella lo trae de fábrica. No sabemos si esta regla alcanza a una reventa.
- `ML-25`, `caracteristicas`: usa las filas que muestre tu categoría. Si pide otra obligatoria, dímela.
- `ML-47`, `garantia`: van 90 días, y no los 30 que dijiste. En México, la ley fija 90 días como mínimo si se ofrece garantía. Se puede dar más, no menos: [Ley Federal de Protección al Consumidor, artículos 77 y 82](https://ccc.profeco.gob.mx/pdf/ley-federal-profeco.pdf), leída el 24-dic-2026. No pudimos comprobar que sea el texto que rige hoy. No es asesoría legal.
- `usos_con_riesgo`: la botella toca agua y café. No investigamos qué papeles pide México para vender algo así. Averígualo antes de publicar.
- No escribimos cuántas horas mantiene la temperatura, si es libre de BPA, si va al lavavajillas ni si se derrama, porque no lo sabes. Si te preguntan, no lo prometas.
