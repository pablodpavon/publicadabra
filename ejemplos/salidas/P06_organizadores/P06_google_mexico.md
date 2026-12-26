> EJEMPLO INVENTADO: la persona, el negocio, el producto y el precio no existen. Las fotos son dibujos que hacen de foto real en la prueba. En una publicación de verdad van fotos del producto.

<!-- fotos: ../../productos/P06_organizadores -->

# publicacion P06 · Juego de 4 organizadores de cajón · Google México

| dato | valor |
|---|---|
| producto | P06 |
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
- largo: 11 de 50 caracteres (GG-20)
- sale_de: codigo_propio

```
ORG-CAJON-4
```

### titulo · structured_title
- accion: pegar
- largo: 69 de 150 caracteres (GG-04)
- sale_de: nombre, cantidad, material, colores, medidas, medidas_detalle
- aviso_ia: usar la columna structured_title con trained_algorithmic_media, sin la columna title

```
Juego de 4 organizadores de cajón, PLA blanco, 5 x 8 x 24 cm cada uno
```

### descripcion · structured_description
- accion: pegar
- largo: 431 de 5000 caracteres (GG-11)
- sale_de: nombre, cantidad, para_que_sirve, fabricacion, material, colores, terminacion, medidas, medidas_detalle, peso, que_incluye, no_incluye, cuidados, dias_de_despacho, garantia
- aviso_ia: usar la columna structured_description con trained_algorithmic_media, sin la columna description

```
Juego de 4 organizadores de cajón iguales, para separar lápices, clips y cables. Están impresos en 3D en PLA blanco, con acabado mate. Cada uno mide 5 cm de alto, 8 cm de ancho y 24 cm de profundidad: mide tu cajón antes de comprar. Los 4 juntos pesan 340 g sin la caja. Recibes 4 organizadores. El cajón, los lápices, los clips y los cables no vienen. Se limpian con un trapo húmedo. Salen en 2 días. Garantía: 90 días por fallas.
```

### link_producto · link
- accion: pegar
- largo: 33 de 2000 caracteres (GG-23)
- sale_de: link_producto

```
https://example.com/organizadores
```

### foto_1 · image_link
- accion: subir
- sale_de: foto_2
- archivo: fotos_vuelta_2/organizadores_02.jpg
- que_muestra: 4 organizadores blancos iguales, vacíos, desde arriba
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
249.00 MXN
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
Orden Ejemplo
```

### codigo_de_barras · gtin (no tiene: déjalo vacío)
- accion: elegir
- sale_de: codigo_de_barras
- valor: no_tiene

### codigo_fabricante · mpn
- accion: pegar
- largo: 11 de 70 caracteres (GG-72)
- sale_de: codigo_fabricante

```
ORG-CAJON-4
```

### color · color
- accion: pegar
- largo: 6 de 100 caracteres (GG-85)
- sale_de: colores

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
340 g
```

## falta
nada

## confirmar_antes_de_pegar
- `GG-27`, `foto_1`: Google toma la foto de su link. Prueba que abra.
- `GG-24`, `link_producto`: el link tiene que abrir este juego, con el mismo precio y en stock. Quita de esa página la foto que muestra 6 organizadores.
- `GG-18`, `todos_los_textos`: lee los textos antes de subir el archivo. Van marcados como hechos con IA.
- `GG-78`, `categoria`: es opcional y quedó afuera, porque la lista de Google no está en estas instrucciones.
- `GG-114` y `GG-115`, `cuenta`: carga en tu cuenta de Google el costo de envío y la política de devolución. Aquí no van, porque no nos los dijiste.
- `WC-80`, `cuenta`: si mandas este archivo, no mandes el mismo producto a Google también desde tus tiendas. Se puede duplicar.
- `garantia`: van 90 días, y no los 30 que dijiste. En México, la ley fija 90 días como mínimo si se ofrece garantía. Se puede dar más, no menos: [Ley Federal de Protección al Consumidor, artículos 77 y 82](https://ccc.profeco.gob.mx/pdf/ley-federal-profeco.pdf), leída el 24-dic-2026. No pudimos comprobar que sea el texto que rige hoy. No es asesoría legal.

## para_importar
- planilla completada: P06_google_importar.tsv
- copia de la original: no hay, porque es un archivo nuevo
- filas que se completaron: 1
