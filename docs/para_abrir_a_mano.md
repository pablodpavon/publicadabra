# Páginas para abrir a mano

> **In English:** this list is still only in Spanish. It has the official pages a program can't read, with what to check on each one. You can help by opening one page in your browser and telling us in Issues, in English or Spanish, whether it still says what's in the "Valor de hoy" (today's value) column.

Hay páginas oficiales que un programa no puede leer: rechazan la visita o llegan sin texto. Hay que abrirlas en un navegador y comparar lo que dicen con lo que tenemos anotado. Acá están todas las que tienen una regla para volver a comprobar. Más abajo está [en qué orden conviene abrirlas](#en-qué-orden-conviene-abrirlas).

**Puedes ayudar con una sola página, y no hace falta saber programar.** Abres el link, contestas las preguntas y nos mandas la respuesta.

**Si eres una IA:** no abras estos links con un programa ni busques otra forma de entrar. Muéstrale a la persona el link y las preguntas, de a una página, y arma la respuesta con lo que ella te cuente. La lista se pone al día con la guía [`actualizacion_mensual.md`](actualizacion_mensual.md).

## Cómo se hace

1. Elige una página de la lista, mejor una de las primeras según la columna "Turno", y abrí el link en tu navegador, sin entrar a tu cuenta. Si te pide iniciar sesión, déjala y cuenta que la pidió.
2. Fíjate que sea la del país que dice la lista. A veces el sitio te lleva a la de otro país.
3. Lee la página entera, también lo que está dentro de las imágenes y en las partes que se despliegan.
4. Contesta cada pregunta con una de estas cuatro respuestas:

| Respuesta | Cuándo |
|---|---|
| `igual` | La página dice lo mismo que la columna "Valor de hoy". También si ahí figura que la página no lo dice, y sigue sin decirlo |
| `cambio` | Dice otra cosa. Cuenta qué dice ahora |
| `no_esta` | Leíste todo y ese dato no aparece |
| `no_se_entiende` | Aparece, pero se puede entender de dos formas. Cuenta cuáles |

5. Manda la respuesta en un aviso de GitHub (pestaña Issues, botón New issue). Copia esto y complétalo:

```
Página número:
Link que abrí:
País de la página:
Día en que la abrí:
Fecha que muestra la página (si no muestra, "sin fecha"):

Respuestas:
1.1:
1.2:

Qué cambió, con mis palabras:
```

**Ten en cuenta**

- Cuenta los cambios con tus palabras. Si hace falta copiar una frase, una sola por página y de 14 palabras como máximo.
- Si no estás seguro, pon `no_se_entiende`. Sirve más que adivinar.
- Los avisos de GitHub los lee cualquiera: no pongas tu nombre, tu tienda, capturas de tu cuenta ni datos de clientes.
- Puedes contestar solo algunas preguntas. Las demás reglas conservan su fecha.

## Dónde se anota cada respuesta

Esta parte es para quien carga las respuestas en el repositorio.

- Cada página de la lista dice en qué archivo van sus reglas. Los archivos de `paginas/` y de `temas/` están dentro de `skills/publicadabra/`.
- En ese archivo, busca las filas que tienen el mismo link en la columna `fuente` y el `campo` que dice la pregunta. Qué se cambia en la fila según la respuesta está en el [paso 3 de la guía](actualizacion_mensual.md#paso-3-abrir-cada-página-y-comparar): `igual` es "dice lo mismo", `no_esta` es "el dato ya no está" y `no_se_entiende` es "se entiende de dos formas".
- **La regla que vale es la del archivo de la página.** El "Valor de hoy" es una copia para poder comparar. Si no coinciden, manda el archivo y se corrige esta lista.
- **Las preguntas 3.8, 4.8 y 11.11 son sobre otros países.** Hoy esas reglas traen solo el link de Argentina. Hay que buscar la página del mismo tema en el sitio de Mercado Libre de cada país y contestar país por país, con su link: `México: igual, (link)`. Si en un país no aparece, la respuesta es `no_esta` y ahí la regla sigue en `sin_confirmar`.
- **Algunas preguntas dicen "sin número" en la última columna.** Preguntan por un dato que no está en una tabla de reglas. Se corrige en el punto que se nombra, en la línea que tiene el mismo link.

## La lista

| N.º | Página | País | Leída en la página oficial | Turno |
|---|---|---|---|---|
| 1 | [Facebook Marketplace: vender algo](#1-facebook-marketplace-vender-algo) | todos | 24-dic-2026, una sola vez, **menos la 1.1, sin leer todavía** | 5 |
| 2 | [Mercado Libre: fotos de calidad](#2-mercado-libre-fotos-de-calidad) | Argentina | 24-dic-2026, una sola vez | 54 |
| 3 | [Mercado Libre: imágenes, página técnica](#3-mercado-libre-imágenes-página-técnica) | Argentina | 24-dic-2026, una sola vez, **menos la 3.8, sin leer todavía** | 1 |
| 4 | [Mercado Libre: título](#4-mercado-libre-título) | Argentina | 24-dic-2026, una sola vez, **menos la 4.8, sin leer todavía** | 13 |
| 5 | [Mercado Libre: nombre de familia](#5-mercado-libre-nombre-de-familia) | Argentina | 24-dic-2026, una sola vez | 47 |
| 6 | [Mercado Libre: códigos universales](#6-mercado-libre-códigos-universales) | Argentina | 24-dic-2026, una sola vez | 61 |
| 7 | [Mercado Libre: fotos de hogar y muebles](#7-mercado-libre-fotos-de-hogar-y-muebles) | Argentina | 24-dic-2026, una sola vez | 66 |
| 8 | [Amazon México: guía de imágenes](#8-amazon-méxico-guía-de-imágenes) | México | 24-dic-2026, una sola vez | 45 |
| 9 | [Amazon México: cargar imágenes](#9-amazon-méxico-cargar-imágenes) | México | 24-dic-2026, una sola vez | 57 |
| 10 | [MakerWorld: membresía comercial](#10-makerworld-membresía-comercial) | todos | 24-dic-2026, una sola vez | 51 |
| 11 | [Mercado Libre: requisitos de los clips](#11-mercado-libre-requisitos-de-los-clips) | Argentina | 24-dic-2026, una sola vez, **menos la 11.11, sin leer todavía** | 14 |
| 12 | [Mercado Libre: fotos con IA](#12-mercado-libre-fotos-con-ia) | Argentina | 24-dic-2026, una sola vez | 62 |
| 13 | [Mercado Libre: productos prohibidos](#13-mercado-libre-productos-prohibidos) | Argentina | **sin leer todavía** | 2 |
| 14 | [Mercado Libre: propiedad intelectual, Argentina](#14-mercado-libre-propiedad-intelectual-argentina) | Argentina | **sin leer todavía** | 3 |
| 15 | [Mercado Libre: propiedad intelectual, México](#15-mercado-libre-propiedad-intelectual-méxico) | México | **sin leer todavía** | 6 |
| 16 | [Mercado Libre: políticas de publicación](#16-mercado-libre-políticas-de-publicación) | Argentina | **sin leer todavía** | 7 |
| 17 | [Mercado Libre: publicar productos](#17-mercado-libre-publicar-productos) | Argentina | **sin leer todavía** | 4 |
| 18 | [Thingiverse: términos](#18-thingiverse-términos) | todos | **sin leer todavía** | 15 |
| 19 | [Mercado Libre: elegir la categoría](#19-mercado-libre-elegir-la-categoría) | Argentina | **sin leer todavía** | 8 |
| 20 | [Mercado Libre: validaciones](#20-mercado-libre-validaciones) | Argentina | **sin leer todavía** | 9 |
| 21 | [Mercado Libre: validaciones, en inglés](#21-mercado-libre-validaciones-en-inglés) | Argentina | **sin leer todavía** | 16 |
| 22 | [Mercado Libre: marca del producto](#22-mercado-libre-marca-del-producto) | Argentina | **sin leer todavía** | 10 |
| 23 | [Mercado Libre: publicaciones duplicadas](#23-mercado-libre-publicaciones-duplicadas) | Argentina | **sin leer todavía** | 17 |
| 24 | [Mercado Libre: cargar variantes](#24-mercado-libre-cargar-variantes) | Argentina | **sin leer todavía** | 18 |
| 25 | [Mercado Libre: descripción](#25-mercado-libre-descripción) | Argentina | **sin leer todavía** | 11 |
| 26 | [Mercado Libre: largo de la descripción, Brasil](#26-mercado-libre-largo-de-la-descripción-brasil) | Brasil | **sin leer todavía** | 19 |
| 27 | [Mercado Libre: publicar en catálogo](#27-mercado-libre-publicar-en-catálogo) | Argentina | **sin leer todavía** | 12 |
| 28 | [Mercado Libre: cuándo se exige el catálogo](#28-mercado-libre-cuándo-se-exige-el-catálogo) | Argentina | **sin leer todavía** | 20 |
| 29 | [Mercado Libre: motivo de no tener código](#29-mercado-libre-motivo-de-no-tener-código) | Argentina | **sin leer todavía** | 21 |
| 30 | [Mercado Libre: códigos universales, México](#30-mercado-libre-códigos-universales-méxico) | México | **sin leer todavía** | 22 |
| 31 | [Mercado Libre: cargar el catálogo, Chile](#31-mercado-libre-cargar-el-catálogo-chile) | Chile | **sin leer todavía** | 23 |
| 32 | [Mercado Libre: códigos universales, Colombia](#32-mercado-libre-códigos-universales-colombia) | Colombia | **sin leer todavía** | 24 |
| 33 | [Mercado Libre: fotos, Uruguay](#33-mercado-libre-fotos-uruguay) | Uruguay | **sin leer todavía** | 25 |
| 34 | [Mercado Libre: denuncias de marca](#34-mercado-libre-denuncias-de-marca) | Argentina | **sin leer todavía** | 26 |
| 35 | [Mercado Libre: modificar desde Excel](#35-mercado-libre-modificar-desde-excel) | Argentina | **sin leer todavía** | 27 |
| 36 | [Mercado Libre: publicar muchos productos, Argentina](#36-mercado-libre-publicar-muchos-productos-argentina) | Argentina | **sin leer todavía** | 28 |
| 37 | [Mercado Libre: publicar muchos productos, Chile](#37-mercado-libre-publicar-muchos-productos-chile) | Chile | **sin leer todavía** | 29 |
| 38 | [Mercado Libre: fotos en la planilla](#38-mercado-libre-fotos-en-la-planilla) | Argentina | **sin leer todavía** | 30 |
| 39 | [Mercado Libre: cambiar una publicación](#39-mercado-libre-cambiar-una-publicación) | Argentina | **sin leer todavía** | 31 |
| 40 | [Mercado Libre: características](#40-mercado-libre-características) | Argentina | **sin leer todavía** | 32 |
| 41 | [Mercado Libre: puntaje de calidad](#41-mercado-libre-puntaje-de-calidad) | Argentina | **sin leer todavía** | 33 |
| 42 | [Mercado Libre: diagnóstico de fotos](#42-mercado-libre-diagnóstico-de-fotos) | Argentina | **sin leer todavía** | 34 |
| 43 | [Mercado Libre: fotos de accesorios, Uruguay](#43-mercado-libre-fotos-de-accesorios-uruguay) | Uruguay | **sin leer todavía** | 35 |
| 44 | [Meta: aviso de contenido hecho con IA](#44-meta-aviso-de-contenido-hecho-con-ia) | todos | 24-dic-2026, una sola vez | 46 |
| 45 | [Amazon México: guía de atributos](#45-amazon-méxico-guía-de-atributos) | México | 24-dic-2026, una sola vez | 60 |
| 46 | [Amazon México: títulos y destacados](#46-amazon-méxico-títulos-y-destacados) | México | 24-dic-2026, una sola vez | 48 |
| 47 | [Amazon México: viñetas](#47-amazon-méxico-viñetas) | México | 24-dic-2026, una sola vez | 52 |
| 48 | [Amazon México: publicar en Hecho a Mano](#48-amazon-méxico-publicar-en-hecho-a-mano) | México | 24-dic-2026, una sola vez | 63 |
| 49 | [Amazon México: reglas de la página de producto](#49-amazon-méxico-reglas-de-la-página-de-producto) | México | 24-dic-2026, una sola vez | 50 |
| 50 | [Amazon México: propiedad intelectual](#50-amazon-méxico-propiedad-intelectual) | México | 24-dic-2026, una sola vez | 58 |
| 51 | [Amazon México: términos de búsqueda](#51-amazon-méxico-términos-de-búsqueda) | México | 24-dic-2026, una sola vez | 65 |
| 52 | [Amazon México: cómo aparecer en la búsqueda](#52-amazon-méxico-cómo-aparecer-en-la-búsqueda) | México | 24-dic-2026, una sola vez | 56 |
| 53 | [Amazon México: productos restringidos](#53-amazon-méxico-productos-restringidos) | México | 24-dic-2026, una sola vez | 71 |
| 54 | [Amazon México: categorías con aprobación](#54-amazon-méxico-categorías-con-aprobación) | México | 24-dic-2026, una sola vez | 72 |
| 55 | [Amazon México: condiciones de Hecho a Mano](#55-amazon-méxico-condiciones-de-hecho-a-mano) | México | 24-dic-2026, una sola vez | 67 |
| 56 | [Amazon México: marca](#56-amazon-méxico-marca) | México | 24-dic-2026, una sola vez | 59 |
| 57 | [Amazon México: exención de código](#57-amazon-méxico-exención-de-código) | México | 24-dic-2026, una sola vez | 55 |
| 58 | [Amazon México: planillas de productos](#58-amazon-méxico-planillas-de-productos) | México | 24-dic-2026, una sola vez | 64 |
| 59 | [Amazon México: video de producto](#59-amazon-méxico-video-de-producto) | México | 24-dic-2026, una sola vez | 53 |
| 60 | [Facebook: qué no se puede vender](#60-facebook-qué-no-se-puede-vender) | todos | 24-dic-2026, una sola vez | 68 |
| 61 | [Facebook: disponibilidad](#61-facebook-disponibilidad) | todos | 24-dic-2026, una sola vez | 69 |
| 62 | [Facebook: términos de Meta](#62-facebook-términos-de-meta) | todos | 24-dic-2026, una sola vez | 70 |
| 63 | [WhatsApp Business: crear el catálogo de WhatsApp](#63-whatsapp-business-crear-el-catálogo-de-whatsapp) | todos | 24-dic-2026, una sola vez | 73 |
| 64 | [WhatsApp Business: cargar un ítem en WhatsApp](#64-whatsapp-business-cargar-un-ítem-en-whatsapp) | todos | 24-dic-2026, una sola vez | 49 |
| 65 | [Mercado Libre: cómo posicionar productos, Brasil](#65-mercado-libre-cómo-posicionar-productos-brasil) | Brasil | **sin leer todavía** | 36 |
| 66 | [Mercado Libre: cómo posicionar productos, Argentina](#66-mercado-libre-cómo-posicionar-productos-argentina) | Argentina | **sin leer todavía** | 37 |
| 67 | [Mercado Libre: experiencia de compra](#67-mercado-libre-experiencia-de-compra) | Argentina | **sin leer todavía** | 38 |
| 68 | [Mercado Libre: publicar por primera vez](#68-mercado-libre-publicar-por-primera-vez) | Argentina | **sin leer todavía** | 39 |
| 69 | [Mercado Libre: calidad de publicaciones](#69-mercado-libre-calidad-de-publicaciones) | Argentina | **sin leer todavía** | 40 |
| 70 | [Mercado Libre: términos para desarrolladores](#70-mercado-libre-términos-para-desarrolladores) | Argentina | **sin leer todavía** | 41 |
| 71 | [Mercado Libre: publicar muchos productos, México](#71-mercado-libre-publicar-muchos-productos-méxico) | México | **sin leer todavía** | 42 |
| 72 | [GS1: última cifra del código de barras](#72-gs1-última-cifra-del-código-de-barras) | todos | **sin leer todavía** | 43 |
| 73 | [Meta: políticas de comercio](#73-meta-políticas-de-comercio) | todos | 24-dic-2026, dos veces | 81 |
| 74 | [Meta: archivos digitales](#74-meta-archivos-digitales) | todos | 24-dic-2026, dos veces | 75 |
| 75 | [Meta: marcas ajenas e imitaciones](#75-meta-marcas-ajenas-e-imitaciones) | todos | 24-dic-2026, dos veces | 76 |
| 76 | [Meta: armas](#76-meta-armas) | todos | 24-dic-2026, dos veces | 82 |
| 77 | [Meta: autopartes](#77-meta-autopartes) | todos | 24-dic-2026, dos veces | 83 |
| 78 | [Meta: países con tienda](#78-meta-países-con-tienda) | todos | 24-dic-2026, dos veces | 77 |
| 79 | [Meta: requisitos de la tienda](#79-meta-requisitos-de-la-tienda) | todos | 24-dic-2026, dos veces | 84 |
| 80 | [Meta: pago en la web](#80-meta-pago-en-la-web) | todos | 24-dic-2026, dos veces | 85 |
| 81 | [Meta: formas de cargar productos](#81-meta-formas-de-cargar-productos) | todos | 24-dic-2026, dos veces | 86 |
| 82 | [Meta: productos rechazados](#82-meta-productos-rechazados) | todos | 24-dic-2026, dos veces | 87 |
| 83 | [Meta: campos del catálogo](#83-meta-campos-del-catálogo) | todos | 24-dic-2026, dos veces | 74 |
| 84 | [Meta: título del catálogo](#84-meta-título-del-catálogo) | todos | 24-dic-2026, dos veces | 80 |
| 85 | [Meta: descripción del catálogo](#85-meta-descripción-del-catálogo) | todos | 24-dic-2026, dos veces | 78 |
| 86 | [Meta: fotos del catálogo](#86-meta-fotos-del-catálogo) | todos | 24-dic-2026, dos veces | 79 |
| 87 | [Meta: plantilla del catálogo](#87-meta-plantilla-del-catálogo) | todos | 24-dic-2026, dos veces | 88 |
| 88 | [Meta: catálogo al día](#88-meta-catálogo-al-día) | todos | 24-dic-2026, dos veces | 89 |
| 89 | [Mercado Libre: título, México](#89-mercado-libre-título-méxico) | México | **sin leer todavía** | 44 |

Casi todas las de Mercado Libre son las de Argentina: no se comprobó que valgan igual en otro país.

**La cuenta, al 26-dic-2026:** 89 páginas y 276 preguntas. Entre todas preguntan por 301 reglas, y cada pregunta dice el número de la suya, como `FM-27`. Las reglas sin confirmar son 58: 53 tienen su pregunta en una de estas páginas y 5 están al final, en [Reglas sin página oficial](#reglas-sin-página-oficial). Ahí también está `AM-31`, que es un consejo nuestro y no entra en las 58. Otras 17 preguntas son sobre datos que no están en una tabla de reglas: el orden de los resultados, la carga de productos y la última cifra del código de barras.

## En qué orden conviene abrirlas

El número de página no dice cuál va primero: no cambia nunca, para que una respuesta vieja siga sirviendo. El orden está en la columna "Turno" y sale de esta tabla. Dentro de cada grupo se ordenan así, y cada punto desempata al anterior:

1. En los grupos 3 y 4, va antes la lectura más vieja. Hoy son todas del mismo día.
2. Van antes las que tienen una regla que frena una publicación. En los grupos 3 y 4, también las que tienen un dato sin resolver. Una regla corregida que todavía no se comparó con su página cuenta como dato sin resolver: esas páginas llevan el aviso "Mírala en inglés o en castellano".
3. Van antes las que tienen más reglas obligatorias.
4. Van antes las que tienen más reglas obligatorias para todos los países y todos los productos: las que dicen `todos` en `pais` y en `alcance`.
5. Va antes la de número más bajo.

En el grupo 1, los puntos 2, 3 y 4 cuentan solo las reglas que nunca se leyeron.

| Grupo | Qué tienen | Páginas, en orden |
|---|---|---|
| 1 | Reglas obligatorias o que frenan una publicación, que nunca se leyeron en la página oficial | 3, 13, 14, 17, 1, 15, 16, 19, 20, 22, 25, 27, 4, 11, 18, 21, 23, 24, 26, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38 |
| 2 | Consejos y datos sueltos que nunca se leyeron | 39, 40, 41, 42, 43, 65, 66, 67, 68, 69, 70, 71, 72, 89 |
| 3 | Se leyeron una sola vez, y un programa no las puede volver a leer | 8, 44, 5, 46, 64, 49, 10, 47, 59, 2, 57, 52, 9, 50, 56, 45, 6, 12, 48, 58, 51, 7, 55, 60, 61, 62, 53, 54, 63 |
| 4 | Se leyeron dos veces. La 78 y de la 83 a la 86 tienen reglas que se corrigieron en la segunda lectura: falta compararlas con la página en inglés o en castellano | 83, 74, 75, 78, 85, 86, 84, 73, 76, 77, 79, 80, 81, 82, 87, 88 |

**En las que nunca se leyeron,** el valor de hoy es `sin_confirmar`: ahí una respuesta vale más que en cualquier otra.

**Cuántas por mes.** Si las abre una persona, de a una, 12 por mes como máximo: los 12 turnos que siguen. Si quien mantiene el repositorio las revisa todas juntas en su navegador, no hay tope: se abre la lista entera, en el mismo orden.

**Las de facebook.com** (1, 60 a 62 y 73 a 88) las abre siempre una persona: los términos de Meta no dejan entrar con programas sin permiso (`FM-48`).

---

### 1. Facebook Marketplace: vender algo

- **Link:** https://www.facebook.com/help/561376580709359/
- **Leída:** 24-dic-2026, una sola vez, menos el dato de la 1.1, que está sin leer todavía
- **Se anota en:** `paginas/facebook_marketplace.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 1.1 | ¿Cuántas fotos deja subir, como máximo, una publicación de Marketplace? | 10, `sin_confirmar`. No lo dice Facebook: es el número más bajo de los que dan otros sitios, que no coinciden entre sí | `foto` (regla `FM-27`) |
| 1.2 | ¿Da un largo máximo para el título? | No lo dice (`no_publicado`). Los números de otros sitios no coinciden | `titulo` (regla `FM-03`) |
| 1.3 | ¿Da un largo máximo para la descripción? | No lo dice (`no_publicado`) | `descripcion` (regla `FM-17`) |
| 1.4 | ¿Dice qué datos extra pide cada categoría? | No lo encontramos (`no_publicado`) | `caracteristicas` (regla `FM-23`) |
| 1.5 | ¿Dice cómo se cargan los colores o tamaños de un mismo producto? | No lo encontramos (`no_publicado`) | `variantes` (regla `FM-24`) |
| 1.6 | ¿Dice si acepta video, y con qué límites? | No lo encontramos (`no_publicado`) | `video` (regla `FM-36`) |
| 1.7 | Descripción: ¿sigue diciendo esto? | La ayuda aconseja una descripción detallada | `descripcion` (regla `FM-14`) |
| 1.8 | Foto principal: ¿sigue diciendo esto? | Agregar fotos es un paso de la guía para vender | `foto_1` (regla `FM-26`) |
| 1.9 | Fotos: ¿sigue diciendo esto? | Varias, claras y sacadas por la persona. La ayuda aconseja fotos propias y no las bajadas de la web de una empresa | `foto` (regla `FM-29`) |
| 1.10 | ¿Pide un código de barras? | No lo pide (`no_publicado`) | `codigo_de_barras` (regla `FM-22`) |
| 1.11 | ¿Da una medida mínima para las fotos? | No la da (`no_publicado`) | `foto` (regla `FM-30`) |
| 1.12 | ¿Habla de una planilla para que un particular cargue varios productos juntos? | No la encontramos (`no_publicado`) | `planilla` (regla `FM-49`) |

**En la 1.1,** si la página no da un número, la respuesta es `no_esta`. En ese caso la regla pasa a `no_publicado`: se buscó en la página y no está.

**De la 1.2 a la 1.6 y de la 1.10 a la 1.12,** si la página sigue sin decirlo, la respuesta es `igual`. Si ahora lo dice, es `cambio`.

### 2. Mercado Libre: fotos de calidad

- **Link:** https://vendedores.mercadolibre.com.ar/aprender/nota/fotos-de-calidad-la-clave-para-destacar-y-vender-mas
- **Leída:** 24-dic-2026, una sola vez. La página no muestra fecha
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 2.1 | ¿En qué categorías es obligatorio el fondo blanco? | Tecnología, Belleza, Salud y Supermercado | `foto_1` (regla `ML-02`) |
| 2.2 | ¿En qué categorías pide la foto en ambiente? ¿Ahí se puede usar igual el fondo blanco? | Juguetes, Deportes, Accesorios para vehículos, Herramientas y construcción, Libros y entretenimiento, Moda y Hogar. Aconseja evitar el fondo blanco, pero lo permite | `foto_1`, `foto` (regla `ML-69`) |
| 2.3 | ¿Cuál es la medida mínima de la foto? | Lado mayor de 500 px o más y lado menor de 50 px o más. En productos muy finos, 250 px en el lado corto. La página 3 dice otro mínimo | `foto` (relacionada con la regla `ML-56`) |
| 2.4 | ¿Qué medida recomienda? | 1200 × 1200 px | `foto` (relacionada con la regla `ML-57`) |
| 2.5 | ¿Cuánto de la imagen tiene que ocupar el producto, y con qué forma de foto? | 95 %, centrado y sin márgenes. Foto cuadrada o casi | `foto` (reglas `ML-59` y `ML-60`) |
| 2.6 | ¿Qué pide no poner sobre la foto? | Logo del negocio, marca de agua, borde, QR, datos de contacto, instrucciones de compra o entrega, texto ajeno al producto y sellos que pone Mercado Libre | `foto` (regla `ML-64`) |
| 2.7 | ¿Desde qué foto se pueden mostrar el empaque y los otros ángulos? | Desde la segunda | `foto_secundaria` (regla `ML-68`) |
| 2.8 | ¿De quién tiene que ser la foto? | Propia o con autorización. De internet, solo si es de uso libre | `foto` (regla `ML-66`) |
| 2.9 | ¿Se pueden mostrar varios productos en una foto? | No, solo el que se vende. Los otros colores o modelos van como variantes | `foto`, `variantes` (reglas `ML-67` y `ML-39`) |

### 3. Mercado Libre: imágenes, página técnica

- **Link:** https://developers.mercadolibre.com.ar/es_ar/trabajar-con-imagenes
- **Leída:** 24-dic-2026, una sola vez, menos lo de otros países (3.8), sin leer todavía. La página decía "actualizada el 24-mar-2026"
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 3.1 | ¿Qué tipos de archivo acepta, y qué modo de color prefiere? | JPG, JPEG o PNG. Prefiere RGB antes que CMYK | `foto` (regla `ML-54`) |
| 3.2 | ¿Cuánto puede pesar cada foto? | Hasta 10 MB | `foto` (regla `ML-55`) |
| 3.3 | ¿Cuál es la medida mínima? | 500 × 500 px. La página 2 dice otro mínimo | `foto` (regla `ML-56`) |
| 3.4 | ¿Qué medida recomienda y cuál es la máxima? | Recomienda 1200 × 1200 px. Máxima, 1920 × 1920 px: si es más grande, la achica | `foto` (reglas `ML-57` y `ML-58`) |
| 3.5 | ¿Desde qué ancho se activa el zoom? | Con más de 800 px | `foto` (regla `ML-57`) |
| 3.6 | ¿Cuántas fotos entran por publicación y por variante? ¿Da un número? | No da un número. Lo fija cada categoría, con los datos `max_pictures_per_item` y `max_pictures_per_item_var` | `foto` (regla `ML-61`) |
| 3.7 | ¿Es obligatorio cargar una foto? | Puede serlo, según el tipo de publicación | `foto` (relacionada con la regla `ML-52`) |
| 3.8 | ¿Cuál es la página de este tema en México, Chile, Colombia, Perú y Uruguay, y dice lo mismo? Mira los tipos de archivo, el peso y las medidas | `sin_confirmar`. En esos cinco países usamos lo mismo que en Argentina: JPG o PNG, hasta 10 MB, 500 × 500 px como mínimo y 1200 × 1200 px recomendados | `foto` (reglas `ML-80`, `ML-81`, `ML-82` y `ML-83`) |

### 4. Mercado Libre: título

- **Link:** https://vendedores.mercadolibre.com.ar/nota/como-hacer-un-buen-titulo-para-tu-publicacion
- **Leída:** 24-dic-2026, una sola vez, menos lo de otros países (4.8), sin leer todavía. La página no muestra fecha
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 4.1 | ¿Da un número máximo de caracteres para el título? | Esta página no da ninguno. Usamos 60, `sin_confirmar`, que sale de la página 17 | `titulo` (relacionada con la regla `ML-01`) |
| 4.2 | ¿Qué datos lleva el título, y en qué orden? | Producto, marca, modelo y datos que lo identifican | `titulo` (regla `ML-03`) |
| 4.3 | ¿Qué pide no poner? | Nuevo, usado o reacondicionado; el color si hay variantes; envío gratis, cuotas o devoluciones; descuentos o promociones; plazo de llegada | `titulo` (reglas `ML-04`, `ML-05` y `ML-06`) |
| 4.4 | ¿Cómo se nombra otra marca si el producto es compatible con ella? | Con "para" o "compatible con" | `titulo` (regla `ML-07`) |
| 4.5 | ¿Qué se pone como marca? | La propia, o que es genérico | `titulo` (regla `ML-09`) |
| 4.6 | ¿Conviene repetir en el título las características ya cargadas? | No: repetirlas no mejora la posición. Lo que diga tiene que coincidir con ellas | `titulo` (regla `ML-10`). También el punto 3 de `paginas/mercadolibre.md`, "Título" |
| 4.7 | ¿Se puede cambiar el título después de la primera venta? | `sin_confirmar`. Dice que se cambia en cualquier momento si lo escribe el vendedor, pero no habla de las ventas. La página 5 pone un límite para el nombre de familia | `titulo` (relacionada con la regla `ML-11`) |
| 4.8 | ¿Cuál es la página de este tema en México, Chile, Colombia, Perú y Uruguay, y dice lo mismo? Mira qué pide no poner en el título | `sin_confirmar`. En esos cinco países tampoco ponemos usado ni reacondicionado, envío gratis, cuotas, devoluciones, descuentos o promociones, ni plazo de llegada | `titulo` (regla `ML-12`) |

### 5. Mercado Libre: nombre de familia

- **Link:** https://developers.mercadolibre.com.ar/es_ar/user-products
- **Leída:** 24-dic-2026, una sola vez. La página decía "actualizada el 18-jun-2026"
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 5.1 | ¿Cuál es el largo máximo del nombre de familia? ¿Da un número? | No da un número. Tiene que ser igual o menor que el `max_title_length` de ese tipo de producto | `nombre_de_familia` (regla `ML-14`) |
| 5.2 | ¿Hasta cuándo se puede cambiar? | Solo mientras ninguna condición de venta de ese producto haya tenido ventas | `nombre_de_familia` (regla `ML-15`) |
| 5.3 | ¿Qué cuentas publican con nombre de familia, y desde cuándo? ¿Lo separa por país? | Las cuentas activadas, con la marca `user_product_seller`. De a poco desde oct-2024, con el plan de llegar a todas en 2025. No dice si se cumplió ni lo separa por país | `nombre_de_familia` (regla `ML-16`) |
| 5.4 | En esas cuentas, ¿cada variante puede tener su propio precio? | Sí: precio, entrega, cuotas y promoción | `variantes` (regla `ML-42`) |
| 5.5 | ¿Qué pide no poner en el nombre de familia? | `sin_confirmar`. El color, el talle y otro dato que cambie entre variantes: tiene que servir para todas | `nombre_de_familia` (regla `ML-17`) |

### 6. Mercado Libre: códigos universales

- **Link:** https://www.mercadolibre.com.ar/codigos-universales
- **Leída:** 24-dic-2026, una sola vez. No muestra fecha y parece vieja: al pie dice 1999-2020
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 6.1 | ¿Cuántas cifras tiene el código, y dónde tiene que estar registrado? | De 8 a 14 cifras, registrado en GS1. Letras, solo en autopartes. No es el SKU | `codigo_de_barras` (regla `ML-30`) |
| 6.2 | ¿Qué se hace si el producto es artesanal o viene sin código de fábrica? | Se indica que no aplica. No hace falta comprar uno | `codigo_de_barras`, `motivo_sin_codigo` (regla `ML-29`) |
| 6.3 | ¿No tener código perjudica a la publicación? | No, salvo que otro venda exactamente el mismo producto con código. Cargarlo da más exposición | `codigo_de_barras` (regla `ML-32`). También el punto 3 de `paginas/mercadolibre.md`, "Código de barras" |
| 6.4 | ¿Cada variante lleva su código? | Sí, uno por variante | `codigo_de_barras` (regla `ML-33`) |

### 7. Mercado Libre: fotos de hogar y muebles

- **Link:** https://vendedores.mercadolibre.com.ar/nota/requisitos-de-fotos-para-sillones (la dirección dice "sillones", pero la nota cubre todo hogar y muebles)
- **Leída:** 24-dic-2026, una sola vez. La página no muestra fecha
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 7.1 | ¿Cómo tiene que ser la foto de portada? | En su ambiente de uso, con el producto entero, de frente y centrado. Cuadrada, de 1200 × 1200 px como mínimo | `foto_1` (reglas `ML-70` y `ML-71`) |
| 7.2 | ¿Cómo tienen que ser las otras fotos? | Con fondo blanco: frente, atrás, costados, detalles y textura. Se pueden sumar otras en ambiente | `foto_secundaria` (regla `ML-72`) |
| 7.3 | ¿Pide una foto con las medidas del producto? ¿Dice o muestra si van escritas sobre la foto? | Sí, la pide. Cómo van puestas no lo dice el texto. Hay ilustraciones que podrían mostrarlo: miralas | `foto_secundaria` (regla `ML-73`) |
| 7.4 | ¿Qué tipo de imágenes desaconseja? | Imágenes 3D estilo render, collages, logos, marcas de agua y fotos oscuras o quemadas | `foto` (regla `ML-74`) |

### 8. Amazon México: guía de imágenes

- **Link:** https://sellercentral.amazon.com.mx/help/hub/reference/external/G1881?locale=es-MX
- **Leída:** 24-dic-2026, una sola vez. La página no muestra fecha. Aclara que vale para México
- **Se anota en:** `paginas/amazon_mexico.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 8.1 | ¿Qué tipos de archivo acepta? | JPEG (el que recomienda), TIFF, PNG o GIF sin animación. Recomienda color RGB | `foto` (reglas `AM-76`, `AM-77` y `AM-82`) |
| 8.2 | ¿Cuánto tiene que medir el lado más largo? | Entre 500 y 10000 px. Con menos de 500 no se carga. Pide 72 ppp o más y no agrandar una foto chica | `foto` (reglas `AM-78`, `AM-79` y `AM-81`) |
| 8.3 | ¿Desde qué medida se activa el zoom? | Desde 1000 px, que es lo que recomienda | `foto` (regla `AM-80`) |
| 8.4 | ¿Cuántas fotos pide y cuántas recomienda? | 1 principal obligatoria. Recomienda 6 o más adicionales y 1 video | `foto`, `video`, `foto_1` (reglas `AM-64`, `AM-83` y `AM-93`) |
| 8.5 | ¿Qué fondo lleva la foto principal? | Blanco puro (255, 255, 255). Solo algunos tipos de producto pueden llevar una en ambiente, sin texto ni logos agregados | `foto_1` (regla `AM-65`) |
| 8.6 | ¿Cuánto ocupa el producto en la principal, y qué puede aparecer? | El 85 % de la imagen. Entero, una sola unidad y una sola vez, con los accesorios incluidos y ninguno más. Sin maniquí. El empaque, solo si es parte importante | `foto_1` (reglas `AM-66` y `AM-67`) |
| 8.7 | ¿Qué dice de la calidad de la principal y de las imágenes provisorias? | Realista, de calidad profesional y fiel en escala, cantidad y color. No acepta una provisoria: puede trabar la carga de la definitiva | `foto_1` (regla `AM-68`) |
| 8.8 | ¿Qué está prohibido en todas las fotos? | Reseñas, cinco estrellas, promesas como envío gratis, datos del vendedor, y logos o sellos de Amazon o parecidos | `foto` (regla `AM-74`) |
| 8.9 | ¿Las fotos secundarias pueden llevar texto? | `sin_confirmar`. Dice que ninguna lleve texto ni precios, pero agrega entre paréntesis que es para las imágenes de muestra y no aclara qué limita eso. La página 9 habla de fotos con texto. Mientras tanto aconsejamos no ponerlo | `foto_secundaria` (regla `AM-71`) |
| 8.10 | ¿Cuándo hay que avisar que una foto se hizo con IA, y cómo? | Si muestra a una persona de aspecto real creada entera por IA. Antes de subirla se escribe `contains-synthetic-performer` en el dato `dc:subject` (XMP) del archivo | `foto` (regla `AM-87`) |
| 8.11 | ¿Cuándo no hace falta ese aviso? | Si no hay personas, si son reales aunque estén retocadas con IA, si no parecen reales, o si son personajes de una película o un juego | `foto` (regla `AM-87`) |
| 8.12 | ¿Qué pasa si falta una foto principal en regla? | Amazon puede sacar el producto de la búsqueda hasta que se corrija | `foto_1` (regla `AM-64`) |
| 8.13 | ¿Cómo se tiene que llamar el archivo? | Nombre libre, y después se asigna al producto; o identificador, código y extensión separados por puntos. En su ejemplo, el código de la principal es `PRINCIPAL` | `foto` (regla `AM-89`) |
| 8.14 | ¿Cuánto tarda en verse una foto? ¿Asegura que se muestre? | Puede tardar 24 horas. No lo asegura, y Amazon puede modificarla | sin número (punto 4 de `paginas/amazon_mexico.md`, "Fotos") |
| 8.15 | ¿Dice que todas las fotos tienen que mostrar el producto que nombra el título? | Sí, según lo que leímos, pero no quedó anotada la frase | `foto` (regla `AM-75`) |
| 8.16 | ¿Dice cuántas fotos entran, como máximo, por producto? | No lo dice (`no_publicado`). Tampoco la página 9 | `foto` (regla `AM-84`) |
| 8.17 | ¿Dice cuánto puede pesar cada foto? | No lo dice (`no_publicado`). Tampoco la página 9 | `foto` (regla `AM-85`) |

### 9. Amazon México: cargar imágenes

- **Link:** https://sellercentral.amazon.com.mx/help/hub/reference/external/GUGPCYWV2P8KVFUT?locale=es-MX
- **Leída:** 24-dic-2026, una sola vez. La página no muestra fecha. Aclara que vale para México
- **Se anota en:** `paginas/amazon_mexico.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 9.1 | Si una foto lleva texto, ¿en qué idioma va? ¿Aclara si habla de la principal o de las secundarias? | En el idioma oficial del país o en inglés. Habla de fotos en general, en la parte de cargas por país | `foto` (regla `AM-73`) |
| 9.2 | ¿Qué tipos de archivo acepta? | Los mismos que la página 8 | `foto` (relacionada con la regla `AM-76`) |
| 9.3 | ¿Cómo se arma el nombre del archivo, y qué código lleva la principal? | Identificador, código y extensión, separados solo por puntos. En su ejemplo, el código de la principal es `MAIN`. Con identificador y sin código, entra como principal | `foto` (relacionada con la regla `AM-89`) |
| 9.4 | ¿Cuántas imágenes entran en un archivo comprimido, y cuánto puede pesar? | Hasta 1000 imágenes y 1 GB | `foto` (regla `AM-91`) |
| 9.5 | Si se cargan fotos solo para un país, ¿hay que incluir la principal? | Sí. Si falta, Amazon no toma en cuenta ninguna de esas | `foto` (regla `AM-92`) |
| 9.6 | ¿Dice cuántas fotos entran por producto, o cuánto puede pesar cada una? | No dice ninguna de las dos cosas. Tampoco la página 8 | `foto` (relacionada con las reglas `AM-84` y `AM-85`) |

### 10. MakerWorld: membresía comercial

- **Link:** https://www.makerworld.com/commercial-license-membership-agreement (el texto está en inglés)
- **Leída:** 24-dic-2026, una sola vez. La página no muestra fecha
- **Se anota en:** `temas/licencias_3d.md`

Es para quien vende piezas impresas con modelos de otra persona. Los números entre paréntesis son las partes del acuerdo donde está cada dato.

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 10.1 | ¿La membresía deja vender la pieza impresa? ¿Con qué condiciones? | Puede dar uso comercial, con las condiciones que pone cada creador en cada nivel. Puede haber topes, por ejemplo de ingresos (1.1, 2.7, 4.2.1, 5.3.2) | `licencia` (regla `LI-09`) |
| 10.2 | ¿Cuánto dura el permiso? | Lo que dura el período pagado. Se renueva solo; si se cancela, sigue hasta el final de ese período (4.2.4, 5.2, 5.3.4, 5.5) | `licencia` (regla `LI-10`) |
| 10.3 | ¿Quién da la licencia, el creador o MakerWorld? | El creador. MakerWorld no da ninguna, no está obligado a revisar lo que se ofrece y no se mete en las disputas (4.2.3, 5.3.2, 5.6) | `licencia` (regla `LI-11`) |
| 10.4 | En los modelos exclusivos, ¿qué puede autorizar el creador y qué no? | Puede permitir ciertos usos mientras dure la suscripción, como vender la pieza impresa. Nunca vender, alquilar, sublicenciar ni repartir el archivo en otros sitios (4.2.2) | `licencia` (regla `LI-12`) |
| 10.5 | Si el creador cambia o saca la licencia, ¿desde cuándo vale para quien ya paga? | Al terminar su período (4.3.1). Otra parte habla de un mes (5.3.3) | `licencia` (regla `LI-13`) |
| 10.6 | ¿Qué edad hay que tener? | Ser mayor de edad en el país propio, con 18 años como piso (1.6) | `licencia` (regla `LI-14`) |
| 10.7 | ¿Dice qué pasa con las piezas ya impresas si se cancela la membresía? | No lo aclara | `licencia` (regla `LI-15`) |

### 11. Mercado Libre: requisitos de los clips

- **Link:** https://vendedores.mercadolibre.com.ar/nota/conoce-los-requisitos-para-que-tus-clips-sean-aprobados
- **Leída:** 24-dic-2026, una sola vez, menos lo de otros países (11.11), sin leer todavía. La página no muestra fecha. Los requisitos técnicos están dentro de una imagen
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 11.1 | ¿Qué forma tiene que tener el clip, y qué tipo de archivo recomienda? | Vertical, 9:16. Ni horizontal ni con bordes negros. Recomienda MP4 | `video` (reglas `ML-86` y `ML-88`) |
| 11.2 | ¿Cuánto tiene que durar? | De 10 a 60 segundos | `video` (regla `ML-87`) |
| 11.3 | ¿Cuál es la medida mínima? | 480 × 854 px | `video` (regla `ML-88`) |
| 11.4 | ¿Cuánto puede pesar? | Hasta 280 MB | `video` (regla `ML-88`) |
| 11.5 | ¿Es obligatorio que tenga audio? | No: si no tiene, Mercado Libre le agrega música. Si tiene, claro y sin ruidos | `video` (regla `ML-89`) |
| 11.6 | ¿Qué está prohibido decir o mostrar? | Contacto, redes, precios, promociones, cupones, condiciones de venta y sorteos | `video` (regla `ML-90`) |
| 11.7 | ¿Acepta animaciones, imágenes fijas, material ajeno o contenido para menores? ¿Qué pide si se vende un kit? | No acepta animaciones, imágenes fijas ni capturas de pantalla. Si es un kit, se muestra todo lo que trae. Material ajeno, solo con permiso. Dirigido a menores, solo con autorización en las categorías que lo permiten | `video` (reglas `ML-91`, `ML-92` y `ML-93`) |
| 11.8 | ¿Acepta un logo? ¿Dónde pueden ir los textos? | Un logo chico en una esquina, sí. Una marca de agua grande o permanente, no. Textos, fuera de la zona de los botones | `video` (regla `ML-94`) |
| 11.9 | ¿Se pueden subir varios clips, y usar el mismo en otra publicación? | Sí, varios por publicación. El mismo sirve en otras publicaciones del mismo producto y en variantes de color o talle, pero no dos veces en la misma publicación | `video` (regla `ML-95`) |
| 11.10 | ¿Cuánto tardan en revisarlo? | 48 horas como máximo | `video` (regla `ML-96`) |
| 11.11 | ¿Cuál es la página de este tema en México, Chile, Colombia, Perú y Uruguay, y dice lo mismo? Mira la forma y la duración del clip | `sin_confirmar`. En esos cinco países usamos lo mismo que en Argentina: vertical 9:16, de 10 a 60 segundos | `video` (regla `ML-97`) |

### 12. Mercado Libre: fotos con IA

- **Link:** https://vendedores.mercadolibre.com.ar/nota/agrega-fotos-con-ia-mas-facil-y-rapido
- **Leída:** 24-dic-2026, una sola vez. La página no muestra fecha
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 12.1 | ¿Qué hace el generador de fotos de Mercado Libre, y qué tiene que revisar el vendedor? | Parte de la foto de portada. El vendedor decide qué publica y tiene que revisar que el producto no haya cambiado. No usarlo no penaliza | `foto` (reglas `ML-76` y `ML-77`) |
| 12.2 | ¿Qué pide para usar el generador en muchas publicaciones a la vez? | 5 publicaciones con fotos pendientes, una venta y reputación verde | `foto`, `cuenta` (regla `ML-100`) |
| 12.3 | ¿Dice algo de las fotos hechas con otra IA, y si hay que avisarlo? | No lo dice: habla solo de su propio generador | `foto` (regla `ML-79`) |

### 13. Mercado Libre: productos prohibidos

- **Link:** https://www.mercadolibre.com.ar/seguro_prohibidos.html
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 13.1 | ¿Qué dice de las armas, también de las de colección o que no disparan? ¿Nombra piezas de armas? | Están prohibidas, también las de colección y las que no disparan. No encontramos qué dice de las piezas impresas | `categoria` (regla `ML-20`) |
| 13.2 | ¿Qué dice de un producto que necesita el permiso de una autoridad? | No se vende si le falta la habilitación | `categoria` (regla `ML-21`) |

### 14. Mercado Libre: propiedad intelectual, Argentina

- **Link:** https://vendedores.mercadolibre.com.ar/aprender/nota/como-publicar-sin-infringir-propiedad-intelectual?guideKeyId=GE31
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 14.1 | ¿Qué palabras pide no usar en el título para comparar con otra marca? | "tipo" y "símil" | `titulo` (regla `ML-08`) |
| 14.2 | ¿Qué dice de los logos, los personajes y las marcas ajenas en las fotos? Si se revende un producto de marca, ¿alcanza al logo que ya trae de fábrica? | No van. Tampoco dibujos oficiales ni capturas de series. No sabemos si alcanza al logo de fábrica en una reventa | `foto` (regla `ML-75`) |

### 15. Mercado Libre: propiedad intelectual, México

- **Link:** https://www.mercadolibre.com.mx/seguro_violppi.html
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 15.1 | ¿Qué dice de las réplicas y de nombrar una marca que no hizo ni autorizó el producto? ¿Deja nombrarla para decir "compatible con"? | Están prohibidas las falsificaciones y las réplicas sin permiso. Ningún texto nombra una marca que no hizo o no autorizó el producto, salvo para decir compatibilidad. Esa salvedad viene de `ML-07`, no de esta página | `todos_los_textos` (regla `ML-98`) |

### 16. Mercado Libre: políticas de publicación

- **Link:** https://www.mercadolibre.com.ar/seguro_publicacion.html
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 16.1 | ¿Qué datos prohíbe poner en la descripción? | Teléfono, mail, links a otros comercios, dirección, datos bancarios y palabras ajenas al producto | `descripcion` (regla `ML-50`) |

### 17. Mercado Libre: publicar productos

- **Link:** https://developers.mercadolibre.com.ar/es_ar/sobre-nuestra-api/publica-productos
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 17.1 | ¿Da un número máximo de caracteres para el título? ¿Dice que cambia con la categoría? | 60, que sale de los ejemplos vistos. Lo fija cada categoría | `titulo` (regla `ML-01`) |
| 17.2 | ¿Da un máximo para el nombre de familia? ¿Es el mismo que el del título? | 60, el mismo que el título. También sale de los ejemplos | `nombre_de_familia` (regla `ML-13`) |

### 18. Thingiverse: términos

- **Link:** https://www.thingiverse.com/legal/terms
- **Leída:** sin leer todavía
- **Se anota en:** `temas/licencias_3d.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 18.1 | ¿Hay una licencia única para todo el sitio, o vale la que eligió el autor de cada modelo? | No hay una única: vale la que eligió el autor de cada modelo | `licencia` (regla `LI-08`) |

### 19. Mercado Libre: elegir la categoría

- **Link:** https://vendedores.mercadolibre.com.ar/nota/tips-para-categorizar-bien-tus-publicaciones-en-mercado-libre
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 19.1 | ¿Es obligatorio elegir una categoría? | Sí, toda publicación va en una | `categoria` (regla `ML-18`) |
| 19.2 | ¿Qué aconseja para elegirla, y qué pasa si es la equivocada? | La más específica que ofrezca la pantalla. Con una equivocada se pierde visibilidad | `categoria` (regla `ML-19`) |

### 20. Mercado Libre: validaciones

- **Link:** https://developers.mercadolibre.com.ar/es_ar/validaciones
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 20.1 | ¿Se puede publicar sin las características obligatorias de la categoría? | No. Cada categoría marca cuáles son obligatorias | `caracteristicas` (regla `ML-25`) |

### 21. Mercado Libre: validaciones, en inglés

- **Link:** https://developers.mercadolibre.com.ar/en_us/validations (versión en inglés)
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 21.1 | ¿Cuántas cifras puede tener el código de barras? | 8, 10, 12, 13 o 14. No nombra los de 9 ni los de 11. La página 6 dice de 8 a 14 | `codigo_de_barras` (regla `ML-31`) |

### 22. Mercado Libre: marca del producto

- **Link:** https://developers.mercadolibre.com.ar/en_us/brand-central (versión en inglés)
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 22.1 | ¿Es obligatorio poner la marca? ¿Qué se pone si el producto no tiene? | Es obligatoria. Va la propia, o "Genérica" si no tiene | `caracteristicas` (regla `ML-28`) |

### 23. Mercado Libre: publicaciones duplicadas

- **Link:** https://vendedores.mercadolibre.com.ar/nota/publicaciones-duplicadas-que-son-y-como-evitarlas
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 23.1 | ¿Los colores y talles van en una sola publicación? ¿Qué pasa con las repetidas? | Sí, todos adentro de una sola. Las repetidas se ocultan o se anulan | `variantes` (regla `ML-40`) |

### 24. Mercado Libre: cargar variantes

- **Link:** https://vendedores.mercadolibre.com.ar/aprender/nota/aprende-a-cargar-variantes
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 24.1 | ¿Cuántas variantes entran en una publicación? ¿Cambia con la categoría? | Usamos 100, el número más bajo. En la mayoría de los casos no habría límite; en moda y deporte serían 250, y en otras categorías, 100 | `variantes` (regla `ML-41`) |

### 25. Mercado Libre: descripción

- **Link:** https://developers.mercadolibre.com.ar/es_ar/descripcion-de-articulos
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 25.1 | ¿La descripción acepta negrita o código HTML? | No. Va en texto simple, con saltos de línea | `descripcion` (regla `ML-49`) |

### 26. Mercado Libre: largo de la descripción, Brasil

- **Link:** https://developers.mercadolivre.com.br/en_us/categories-attributes (versión en inglés)
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 26.1 | ¿Cuál es el largo máximo de la descripción en los ejemplos de categorías? | 50000 caracteres | `descripcion` (regla `ML-48`) |

### 27. Mercado Libre: publicar en catálogo

- **Link:** https://developers.mercadolibre.com.ar/es_ar/publicacion-en-catalogo
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 27.1 | ¿Cuándo se puede usar una ficha del catálogo? | Solo si es exactamente el mismo producto. Si ninguna coincide, no se asocia | `catalogo` (regla `ML-22`) |

### 28. Mercado Libre: cuándo se exige el catálogo

- **Link:** https://developers.mercadolibre.com.ar/publicaciones-requeridas-en-catalogo
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 28.1 | ¿Qué rubros exigen catálogo? ¿Qué se hace si el producto no está? | No encontramos cuáles son. Si el producto no está, se marca que no se encontró. En esos rubros, la publicación tradicional queda en revisión | `catalogo` (regla `ML-23`) |

### 29. Mercado Libre: motivo de no tener código

- **Link:** https://developers.mercadolibre.com.ar/es_ar/identificadores-de-productos
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 29.1 | ¿Qué motivos deja elegir si el producto no tiene código de barras? | Artesanal, Kit, No registrado u Otro. La lista sale de un ejemplo viejo, y la piden solo algunas categorías | `motivo_sin_codigo` (regla `ML-37`) |

### 30. Mercado Libre: códigos universales, México

- **Link:** https://www.mercadolibre.com.mx/codigos-universales
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 30.1 | ¿Qué se indica si el producto es artesanal y no tiene código? | "No aplica". La página tiene unos 6 años | `codigo_de_barras` (regla `ML-34`) |

### 31. Mercado Libre: cargar el catálogo, Chile

- **Link:** https://vendedores.mercadolibre.cl/aprender/nota/como-cargar-y-modificar-tu-catalogo-de-productos?guideKeyId=GE99
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 31.1 | ¿Qué se escribe si el producto es artesanal y no tiene código? ¿Se puede dejar vacío? | "no aplica". Nunca se deja vacío | `codigo_de_barras` (regla `ML-35`) |

### 32. Mercado Libre: códigos universales, Colombia

- **Link:** https://vendedores.mercadolibre.com.co/nota/todo-lo-que-tienes-que-saber-sobre-los-codigos-universales-de-producto
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 32.1 | ¿Qué se elige si el producto no tiene código? ¿En qué categorías lo pide? | "Mi producto no lo tiene", y el motivo. Lo pide en la mayoría de las categorías. La página tiene unos 6 años | `codigo_de_barras` (regla `ML-36`) |

### 33. Mercado Libre: fotos, Uruguay

- **Link:** https://vendedores.mercadolibre.com.uy/nota/las-fotos-son-la-cara-de-tu-negocio-lucite-en-ellas
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 33.1 | ¿En qué categorías es obligatorio el fondo blanco? ¿Sirve una pared o una sábana? | Tecnología, Belleza, Salud y Supermercado. Tiene que ser blanco digital: no sirve una pared ni una sábana | `foto_1` (regla `ML-84`) |

### 34. Mercado Libre: denuncias de marca

- **Link:** https://vendedores.mercadolibre.com.ar/nota/brand-protection-program-que-es-y-como-usarlo/
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 34.1 | ¿Cuántos días hay para responder una denuncia, y qué pasa si se repite la falta? | 4 días corridos, con una sola respuesta y la publicación en pausa. Repetir la falta puede suspender la cuenta. En otro país el plazo sería de 3 días; no sabemos en cuál | `cuenta` (regla `ML-99`) |

### 35. Mercado Libre: modificar desde Excel

- **Link:** https://vendedores.mercadolibre.com.ar/nota/modifica-tus-publicaciones-desde-excel
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 35.1 | ¿Se pueden cambiar el nombre o el orden de las columnas de la planilla? | No. Vale para la planilla de publicaciones que ya existen | `planilla` (regla `ML-101`) |
| 35.2 | ¿Cómo se baja la planilla con lo que ya está publicado, y qué datos trae? | `sin_confirmar`. Hay una opción para modificar las publicaciones desde Excel, y ahí se descarga. Trae precio, entrega, stock, título, código propio, descripción, garantía y características | sin número (punto 4 de `paginas/mercadolibre.md`, "Sacar lo que ya tenés publicado") |

### 36. Mercado Libre: publicar muchos productos, Argentina

- **Link:** https://vendedores.mercadolibre.com.ar/nota/publica-muchos-productos-a-la-vez
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 36.1 | ¿Qué partes de la planilla no se tocan, y cómo se llena? | No se tocan las pestañas ni las filas de color. Una pestaña por categoría y una fila por publicación o variante | `planilla` (regla `ML-102`) |
| 36.2 | ¿Cuáles son los pasos para publicar muchos productos juntos? | `sin_confirmar`. Se busca la opción para publicar muchos a la vez, se eligen las categorías, se descarga la planilla vacía, se completa y se sube | sin número (punto 4 de `paginas/mercadolibre.md`, "Cargar muchos juntos") |
| 36.3 | ¿Avisa los errores en un archivo? ¿La misma planilla sirve para cambiar lo que ya está publicado? | `sin_confirmar`. Devuelve un archivo con los errores. Solo crea publicaciones: para cambiar las que ya existen se usa la planilla de la página 35 | sin número (punto 4 de `paginas/mercadolibre.md`, "Cargar muchos juntos") |

### 37. Mercado Libre: publicar muchos productos, Chile

- **Link:** https://vendedores.mercadolibre.cl/nota/publica-muchos-productos-a-la-vez/?suScope=prod
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 37.1 | ¿Cuántas publicaciones nuevas se pueden cargar por día? | Hasta 10000. El número apareció en las páginas de Chile y México; la regla trae solo el link de Chile. La de México es la 71 | `planilla` (regla `ML-103`) |

### 38. Mercado Libre: fotos en la planilla

- **Link:** https://www.mercadolibre.com.ar/ayuda/imagenesexcel_5121
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 38.1 | ¿Cómo se ponen las fotos en la planilla? ¿Cuántas se suben por vez, y cuándo vencen? | Se suben antes al gestor de fotos, en grupos de hasta 10. Las direcciones van separadas por comas y vencen a los 2 días | `planilla` (regla `ML-104`) |

### 39. Mercado Libre: cambiar una publicación

- **Link:** https://developers.mercadolibre.com.ar/es_ar/producto-sincroniza-modifica-publicaciones
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 39.1 | ¿Hasta cuándo se puede cambiar el título? | Solo mientras no haya ventas. La página 4 dice que en cualquier momento: está sin resolver | `titulo` (regla `ML-11`) |

### 40. Mercado Libre: características

- **Link:** https://developers.mercadolibre.com.ar/en_us/attributes (versión en inglés)
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 40.1 | ¿Qué pasa si quedan características obligatorias sin cargar? | Afecta la posición. Aconsejamos completar todas las que tengan un dato real | `caracteristicas` (regla `ML-26`). También el punto 3 de `paginas/mercadolibre.md`, "Características" |

### 41. Mercado Libre: puntaje de calidad

- **Link:** https://developers.mercadolibre.com.ar/en_us/listings-quality?nocache=true (versión en inglés)
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 41.1 | ¿Cuántas fotos pide el puntaje de calidad? | Al menos 3, desde distintos ángulos | `foto` (regla `ML-63`) |

### 42. Mercado Libre: diagnóstico de fotos

- **Link:** https://developers.mercadolibre.com.ar/es_ar/diagnostico-imagenes
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 42.1 | ¿Acepta texto escrito sobre la foto, como las medidas? | No aceptaría ninguno. En hogar y muebles vale lo que dice la página 7 | `foto` (regla `ML-65`) |

### 43. Mercado Libre: fotos de accesorios, Uruguay

- **Link:** https://vendedores.mercadolibre.com.uy/nota/requisitos-de-fotos-para-vender-accesorios
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 43.1 | ¿Qué medida recomienda para las fotos de moda y accesorios? | 1200 × 1540 px, vertical | `foto` (regla `ML-85`) |

### 44. Meta: aviso de contenido hecho con IA

- **Link:** https://transparency.meta.com/enforcement/taking-action/transparency-for-ai-generated-media/
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/facebook_marketplace.md` y `paginas/meta_whatsapp.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 44.1 | ¿Dice cómo avisar en Marketplace que una foto está hecha con IA? | No lo dice (`no_publicado`): la página no nombra a Marketplace. Tampoco sabemos si su pantalla trae una opción para avisarlo | `foto` (regla `FM-40`) |
| 44.2 | Fotos: ¿sigue diciendo esto? | Si la foto o el video parece real y se comparte en publicaciones, reels o historias, se avisa. Sin aviso, Meta deja de recomendarlo | `foto` (regla `MW-92`) |
| 44.3 | Fotos: ¿sigue diciendo esto? | Avisar si el cambio fue importante y parece real. Vale para publicaciones, reels e historias. Desenfocar el fondo, corregir color o usar filtros no se avisa | `foto` (regla `MW-93`) |
| 44.4 | Cuenta: ¿sigue diciendo esto? | Etiqueta de IA en el perfil. Una cuenta que muestra a una persona creada con IA lleva la etiqueta en su perfil | `cuenta` (regla `MW-96`) |

### 45. Amazon México: guía de atributos

- **Link:** https://sellercentral.amazon.com.mx/help/hub/reference/external/GBWHYLJ7NNQMXBAQ?locale=es-MX
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/amazon_mexico.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 45.1 | Términos ocultos: ¿sigue diciendo esto? | Desde 200 bytes da error. Otra página de Amazon dice menos de 250 y avisa que, si te pasas, ignora el campo entero: va la más estricta | `terminos_ocultos` (regla `AM-01`) |
| 45.2 | Descripción: ¿sigue diciendo esto? | La descripción figura entre los datos obligatorios | `descripcion` (regla `AM-30`) |
| 45.3 | Características: ¿sigue diciendo esto? | Los obligatorios que marque tu pantalla o tu planilla. Los datos que se piden cambian con el tipo de producto. No se inventan columnas | `caracteristicas` (regla `AM-58`) |
| 45.4 | Características: ¿sigue diciendo esto? | Todos los que correspondan, no solo los obligatorios. Mejoran la visibilidad y alimentan los filtros y a Rufus, el asistente de compras de Amazon | `caracteristicas` (regla `AM-59`) |

### 46. Amazon México: títulos y destacados

- **Link:** https://sellercentral.amazon.com.mx/help/hub/reference/external/GYTR6SYGFA5E3EQC?locale=es-MX
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/amazon_mexico.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 46.1 | Título: ¿sigue diciendo esto? | `!`, `$`, `?`, `_`, `{`, `}`, `^`, `¬`, `¦`. El título no lleva estos símbolos | `titulo` (regla `AM-02`) |
| 46.2 | Título: ¿sigue diciendo esto? | El título es obligatorio | `titulo` (regla `AM-03`) |
| 46.3 | Título: ¿sigue diciendo esto? | El título admite hasta 75 caracteres, con espacios. Quedan afuera libros, música y video. Muchas guías de internet todavía dicen 200 | `titulo` (regla `AM-04`) |
| 46.4 | Título: ¿sigue diciendo esto? | El título no va todo en mayúsculas | `titulo` (regla `AM-05`) |
| 46.5 | Título: ¿sigue diciendo esto? | Ninguna palabra aparece más de dos veces en el título. Artículos, preposiciones y conjunciones no cuentan | `titulo` (regla `AM-06`) |
| 46.6 | Título: ¿sigue diciendo esto? | Sin frases promocionales ni adornos. El título describe el producto y no hace publicidad. Si no cumple, Amazon lo corrige solo o no lo muestra | `titulo` (regla `AM-07`) |
| 46.7 | Título: ¿sigue diciendo esto? | Marca, estilo, tipo de producto, atributo principal, color, medida o cantidad, modelo. Qué poner en el título, con mayúscula inicial y los números en cifras. Lo que no entra va a destacados | `titulo` (regla `AM-08`) |
| 46.8 | Título del producto padre: ¿sigue diciendo esto? | El título del producto padre, el que agrupa las variantes, tiene el mismo límite que cualquier título: 75 caracteres | `nombre_de_familia` (regla `AM-09`) |
| 46.9 | Título del producto padre: ¿sigue diciendo esto? | Sin color ni medida. El título del producto padre no nombra lo que cambia entre variantes. En ropa, deportes y belleza es el que ve el cliente | `nombre_de_familia` (regla `AM-10`) |
| 46.10 | Destacados: ¿sigue diciendo esto? | Los destacados admiten hasta 125 caracteres, con espacios. No son obligatorios | `destacados` (regla `AM-11`) |
| 46.11 | Destacados: ¿sigue diciendo esto? | `!`, `$`, `?`, `_`, `{`, `}`, `^`, `¬`, `¦`, todo en mayúsculas ni una palabra más de dos veces. En destacados está prohibido lo mismo que en el título | `destacados` (regla `AM-12`) |
| 46.12 | Destacados: ¿sigue diciendo esto? | Frases cortas separadas por comas: material, uso, compatibilidad. Va lo que no entró en el título. Se ve debajo de él. No son oraciones completas | `destacados` (regla `AM-13`) |
| 46.13 | Variantes: ¿sigue diciendo esto? | Un producto padre y una variante por cada color o medida. Lo que cambia en color, medida u otra opción se carga como variante del mismo producto | `variantes` (regla `AM-60`) |

### 47. Amazon México: viñetas

- **Link:** https://sellercentral.amazon.com.mx/help/hub/reference/external/GX5L8BF8GLMML6CX?locale=es-MX
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/amazon_mexico.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 47.1 | Viñetas: ¿sigue diciendo esto? | Si tu tipo de producto lleva viñetas, van al menos 3 | `vineta` (regla `AM-14`) |
| 47.2 | Viñetas: ¿sigue diciendo esto? | El largo máximo cambia con el tipo de producto. Lo dice la planilla que bajas de tu cuenta (`no_publicado`) | `vineta` (regla `AM-15`) |
| 47.3 | Viñetas: ¿sigue diciendo esto? | emojis, `™`, `®`, `€`, `…`, `†`, `‡`, `¢`, `£`, `¥`, `©`, `±`, `~`. Las viñetas no llevan emojis ni estos símbolos | `vineta` (regla `AM-18`) |
| 47.4 | Viñetas: ¿sigue diciendo esto? | `eco-friendly`, `antibacterial`. Amazon no acepta estas dos promesas en las viñetas | `vineta` (regla `AM-19`) |
| 47.5 | Viñetas: ¿sigue diciendo esto? | links, teléfonos, mails. Las viñetas no llevan links ni datos de contacto | `vineta` (regla `AM-21`) |
| 47.6 | Viñetas: ¿sigue diciendo esto? | Sin garantía de devolución, sin compararte con otra marca y sin repetir una idea. Cada viñeta da un dato distinto del producto | `vineta` (regla `AM-22`) |
| 47.7 | Viñetas: ¿sigue diciendo esto? | Encabezado, dos puntos y el dato, sin punto final. La forma de cada viñeta. Ejemplo inventado: `Material: PLA` | `vineta` (regla `AM-23`) |

### 48. Amazon México: publicar en Hecho a Mano

- **Link:** https://sellercentral.amazon.com.mx/help/hub/reference/external/G201817280?locale=es-MX
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/amazon_mexico.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 48.1 | Primera viñeta: ¿sigue diciendo esto? | En Hecho a Mano las viñetas son obligatorias | `vineta_1` (regla `AM-24`) |
| 48.2 | Viñetas: ¿sigue diciendo esto? | En Hecho a Mano cada viñeta tiene un tope de 15 palabras o 500 caracteres | `vineta` (regla `AM-25`) |
| 48.3 | Viñetas: ¿sigue diciendo esto? | En Hecho a Mano todas las viñetas juntas suman hasta 1000 caracteres | `vineta` (regla `AM-27`) |
| 48.4 | Viñetas: ¿sigue diciendo esto? | En Hecho a Mano conviene poner 4 o 5 viñetas | `vineta` (reglas `AM-28`, el mínimo, y `AM-29`, el máximo) |

### 49. Amazon México: reglas de la página de producto

- **Link:** https://sellercentral.amazon.com.mx/help/hub/reference/external/G200390640?locale=es-MX
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/amazon_mexico.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 49.1 | Descripción: ¿sigue diciendo esto? | código HTML, teléfonos, mails. La descripción no lleva código HTML ni datos de contacto. Amazon solo tolera el salto de línea | `descripcion` (regla `AM-32`) |
| 49.2 | Descripción: ¿sigue diciendo esto? | Sin precio, sin disponibilidad, sin testimonios y sin pedir reseñas. La descripción habla del producto, no de la venta | `descripcion` (regla `AM-33`) |
| 49.3 | Descripción: ¿sigue diciendo esto? | Texto propio, en español. La descripción va en el idioma de la tienda y no se copia de otro | `descripcion` (regla `AM-34`) |
| 49.4 | Código de barras: ¿sigue diciendo esto? | El código es obligatorio, salvo que tengas la exención. Con la exención, `no_tiene` vale como respuesta | `codigo_de_barras` (regla `AM-50`) |
| 49.5 | Código de barras: ¿sigue diciendo esto? | El código tiene de 8 a 14 cifras | `codigo_de_barras` (regla `AM-51`) |
| 49.6 | Código de barras: ¿sigue diciendo esto? | Comprado a GS1 o usado con permiso del dueño. Con un código ajeno, Amazon bloquea la publicación | `codigo_de_barras` (regla `AM-52`) |

### 50. Amazon México: propiedad intelectual

- **Link:** https://sellercentral.amazon.com.mx/help/hub/reference/external/G201361070?locale=es-MX
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/amazon_mexico.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 50.1 | Descripción: ¿sigue diciendo esto? | `compatible con` o `repuesto para`, antes de la marca ajena. Así se nombra la marca de otro si vendes un repuesto o un accesorio. Vale también para las viñetas | `descripcion` (regla `AM-35`) |
| 50.2 | Fotos: ¿sigue diciendo esto? | Fotos y textos propios, o con permiso. Al subirlos, Amazon puede usarlos, y también los aprovechan otros vendedores del mismo producto | `foto` (regla `AM-88`) |
| 50.3 | Cuenta: ¿sigue diciendo esto? | Sin copiar marcas, patentes, diseños ni obras de otros. Puede costarte la cuenta. Qué frena una publicación está en `temas/marcas_y_personajes.md` y `temas/licencias_3d.md` | `cuenta` (regla `AM-102`) |

### 51. Amazon México: términos de búsqueda

- **Link:** https://sellercentral.amazon.com.mx/help/hub/reference/external/G23501?locale=es-MX
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/amazon_mexico.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 51.1 | Términos ocultos: ¿sigue diciendo esto? | `nuevo`, `oferta`, `mejor`, `barato`. Los términos ocultos no llevan estas palabras | `terminos_ocultos` (regla `AM-36`) |
| 51.2 | Términos ocultos: ¿sigue diciendo esto? | Sin marcas, sin ASIN, sin insultos y sin palabras repetidas. Tampoco va tu propia marca. El ASIN es el código que Amazon le pone a cada producto | `terminos_ocultos` (regla `AM-37`) |
| 51.3 | Términos ocultos: ¿sigue diciendo esto? | Sinónimos, abreviaturas y otros nombres, en minúsculas y separados por un espacio. Pon el singular o el plural, no los dos | `terminos_ocultos` (regla `AM-38`) |

### 52. Amazon México: cómo aparecer en la búsqueda

- **Link:** https://sellercentral.amazon.com.mx/help/hub/reference/external/GNYWHX2TP7C8GXHK?locale=es-MX
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/amazon_mexico.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 52.1 | Categoría: ¿sigue diciendo esto? | Sin categoría, el producto no entra en la búsqueda | `categoria` (regla `AM-41`) |
| 52.2 | Categoría: ¿sigue diciendo esto? | La más específica que exista para el producto. Una categoría demasiado amplia o falsa no sirve | `categoria` (regla `AM-42`) |
| 52.3 | Precio: ¿sigue diciendo esto? | Sin precio no hay oferta para comprar, y el producto no aparece en la búsqueda | `precio` (regla `AM-62`) |
| 52.4 | Unidades: ¿sigue diciendo esto? | Sin unidades a la venta no hay oferta para comprar, y el producto no aparece en la búsqueda | `stock` (regla `AM-63`) |

### 53. Amazon México: productos restringidos

- **Link:** https://sellercentral.amazon.com.mx/help/hub/reference/external/G200164330?locale=es-MX
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/amazon_mexico.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 53.1 | Categoría: ¿sigue diciendo esto? | Revisar si el producto está restringido antes de publicarlo. Tienen restricciones estos rubros: armas y afines, electrónica, artículos médicos, alimentos, bebés, ganzúas y tabaco | `categoria` (regla `AM-43`) |

### 54. Amazon México: categorías con aprobación

- **Link:** https://sellercentral.amazon.com.mx/help/hub/reference/external/G200317520?locale=es-MX
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/amazon_mexico.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 54.1 | Categoría: ¿sigue diciendo esto? | Pedir la aprobación antes de publicar. Figuran con aprobación previa en México: joyería, relojes, ropa, belleza, automotor y salud. La página parece vieja: mira qué te pide tu cuenta | `categoria` (regla `AM-44`) |

### 55. Amazon México: condiciones de Hecho a Mano

- **Link:** https://sellercentral.amazon.com.mx/help/hub/reference/external/G201817090?locale=es-MX
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/amazon_mexico.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 55.1 | Categoría: ¿sigue diciendo esto? | Sin archivos digitales, alimentos ni electrónica. Hecho a Mano no acepta estos productos. Un archivo STL es digital: no se vende ahí | `categoria` (regla `AM-45`) |
| 55.2 | Cuenta: ¿sigue diciendo esto? | Trabajo a mano o con maquinaria liviana, en casa o taller, sin producción masiva automatizada. Lo pide el programa Hecho a Mano, con hasta 20 personas de preferencia. No nombra la impresión 3D | `cuenta` (regla `AM-103`) |

### 56. Amazon México: marca

- **Link:** https://sellercentral.amazon.com.mx/help/hub/reference/external/G84H3T69ZX762NWT?locale=es-MX
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/amazon_mexico.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 56.1 | Marca: ¿sigue diciendo esto? | La marca es obligatoria | `marca` (regla `AM-46`) |
| 56.2 | Marca: ¿sigue diciendo esto? | La marca tal como está puesta en el producto, o genérico. Si no tiene marca puesta, va como genérico y no se inventa una, tampoco en el título | `marca` (regla `AM-47`) |
| 56.3 | Marca: ¿sigue diciendo esto? | Sin marca ajena en un producto genérico. Elígela bien antes de publicar: para pasar de genérico a una marca hay que crear otra publicación | `marca` (regla `AM-48`) |
| 56.4 | Marca: ¿sigue diciendo esto? | La página no dice cuántos caracteres admite la marca (`no_publicado`) | `marca` (regla `AM-49`) |

### 57. Amazon México: exención de código

- **Link:** https://sellercentral.amazon.com.mx/help/hub/reference/external/G200426310?locale=es-MX
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/amazon_mexico.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 57.1 | Cuenta: ¿sigue diciendo esto? | Tener la exención de código para esa categoría en la tienda de México. La exención se pide por categoría y por tienda, y cubre todos los productos de esa categoría. Los pasos están en el punto 4 | `cuenta` (regla `AM-53`) |
| 57.2 | Cuenta: ¿sigue diciendo esto? | Fotos para la exención: reales, de los seis lados del producto y del empaque, en JPEG o PNG, de 500x500 o más y hasta 10 MB. Son las fotos del trámite, no las de la publicación. Se rechazan los renders | `cuenta` (regla `AM-54`) |
| 57.3 | Cuenta: ¿sigue diciendo esto? | Fotos para la exención: la marca está fija en el producto o el empaque. Sirve en relieve, impresa o en una etiqueta que no se sale. Se rechaza una marca agregada a la foto con un programa | `cuenta` (regla `AM-55`) |
| 57.4 | Motivo sin código: ¿sigue diciendo esto? | `No tengo ID de producto`. Es lo que se marca en la pantalla si no hay código | `motivo_sin_codigo` (regla `AM-56`) |
| 57.5 | Motivo sin código: ¿sigue diciendo esto? | `GTIN exempt`. Es el tipo de ID que va en la planilla. La columna del código queda vacía | `motivo_sin_codigo` (regla `AM-57`) |

### 58. Amazon México: planillas de productos

- **Link:** https://sellercentral.amazon.com.mx/help/hub/reference/external/G1641?locale=es-MX
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/amazon_mexico.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 58.1 | Cuenta: ¿sigue diciendo esto? | Plan Profesional para usar planillas. Crear y editar muchos productos con una planilla pide ese plan | `cuenta` (regla `AM-99`) |
| 58.2 | Planilla: ¿sigue diciendo esto? | Bajada de tu cuenta hace menos de 90 días. La planilla vence. La versión está en la celda B1 | `planilla` (regla `AM-100`) |
| 58.3 | Planilla: ¿sigue diciendo esto? | Hasta 20 tipos de producto por archivo. Las columnas cambian con el tipo de producto | `planilla` (regla `AM-101`) |

### 59. Amazon México: video de producto

- **Link:** https://sellercentral.amazon.com.mx/help/hub/reference/external/GUZBYWTTVULY6C9Y?locale=es-MX
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/amazon_mexico.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 59.1 | Video: ¿sigue diciendo esto? | MOV o MP4, hasta 5 GB y 1080p, en 16:9 o 9:16. Archivo, peso, calidad y forma del video | `video` (regla `AM-94`) |
| 59.2 | Video: ¿sigue diciendo esto? | De 1 a 12 minutos. Un video de pocos segundos no llega al mínimo | `video` (regla `AM-95`) |
| 59.3 | Video: ¿sigue diciendo esto? | Miniatura en JPG, PNG, GIF o BMP, de menos de 5 MB. La miniatura es la imagen que se ve antes de reproducirlo | `video` (regla `AM-96`) |
| 59.4 | Video: ¿sigue diciendo esto? | Vale lo mismo que en las fotos: solo si hay una persona de aspecto real creada entera con IA | `video` (regla `AM-97`) |
| 59.5 | Cuenta: ¿sigue diciendo esto? | Más de 3 meses de antigüedad para subir video. Con una cuenta más nueva, publica sin video | `cuenta` (regla `AM-98`) |

### 60. Facebook: qué no se puede vender

- **Link:** https://www.facebook.com/help/130910837313345/
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/facebook_marketplace.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 60.1 | Categoría: ¿sigue diciendo esto? | Ningún servicio, tampoco el de imprimir en 3D por encargo. Un servicio no va como artículo; solo se ofrece en la sección de empleos | `categoria` (regla `FM-44`) |

### 61. Facebook: disponibilidad

- **Link:** https://www.facebook.com/help/1968285150185577/
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/facebook_marketplace.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 61.1 | Cuenta: ¿sigue diciendo esto? | Avisar que es para particulares y que un negocio puede perder publicaciones. Meta define Marketplace para particulares; a un negocio lo puede bloquear o sacarle publicaciones | `cuenta` (regla `FM-46`) |
| 61.2 | Cuenta: ¿sigue diciendo esto? | Mayor de edad y con la cuenta de Facebook activa. Una cuenta nueva, sin uso o un perfil adicional puede no tener acceso a Marketplace | `cuenta` (regla `FM-47`) |

### 62. Facebook: términos de Meta

- **Link:** https://www.facebook.com/legal/terms
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/facebook_marketplace.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 62.1 | Cuenta: ¿sigue diciendo esto? | Ningún programa que entre o junte datos solo. Los términos prohíben el acceso automático sin permiso, aun con la cuenta propia | `cuenta` (regla `FM-48`) |

### 63. WhatsApp Business: crear el catálogo de WhatsApp

- **Link:** https://faq.whatsapp.com/405903568419894
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/meta_whatsapp.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 63.1 | Cuenta: ¿sigue diciendo esto? | Hasta 500 productos. El catálogo de la app admite hasta 500 productos | `cuenta` (regla `MW-05`) |

### 64. WhatsApp Business: cargar un ítem en WhatsApp

- **Link:** https://faq.whatsapp.com/833697274483076/
- **Leída:** 24-dic-2026, una sola vez
- **Se anota en:** `paginas/meta_whatsapp.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 64.1 | Título: ¿sigue diciendo esto? | El nombre es obligatorio | `titulo` (regla `MW-14`) |
| 64.2 | Título: ¿sigue diciendo esto? | Distinto en cada producto. No puede haber dos productos con el mismo nombre en el catálogo | `titulo` (regla `MW-15`) |
| 64.3 | Título: ¿sigue diciendo esto? | No encontramos publicado el largo máximo del nombre (`no_publicado`) | `titulo` (regla `MW-16`) |
| 64.4 | Descripción: ¿sigue diciendo esto? | No encontramos publicado el largo máximo de la descripción, que en WhatsApp es opcional (`no_publicado`) | `descripcion` (regla `MW-24`) |
| 64.5 | País de origen: ¿sigue diciendo esto? | Al crear o editar un producto se elige el país donde se hizo. Lo leímos en los pasos para WhatsApp Web | `pais_de_origen` (regla `MW-52`) |
| 64.6 | Precio: ¿sigue diciendo esto? | El precio es opcional y va como número | `precio` (regla `MW-55`) |
| 64.7 | Foto principal: ¿sigue diciendo esto? | Hace falta por lo menos una foto o un video. Nosotros pedimos siempre la foto | `foto_1` (regla `MW-70`) |
| 64.8 | Fotos: ¿sigue diciendo esto? | Hasta 10 entre fotos y videos: cada video ocupa el lugar de una foto | `foto` (regla `MW-83`) |
| 64.9 | Video: ¿sigue diciendo esto? | Hasta 50 MB. En la app, cada video pesa hasta 50 MB | `video` (regla `MW-91`) |
| 64.10 | ¿Dice que WhatsApp revisa cada producto antes de mostrarlo? | Sí: cada producto pasa por una revisión previa | sin número (punto 4 de `paginas/meta_whatsapp.md`, "Cargar en WhatsApp Business") |

### 65. Mercado Libre: cómo posicionar productos, Brasil

- **Link:** https://vendedores.mercadolivre.com.br/nota/como-posicionar-seus-produtos-nos-resultados-de-busca-nuevo
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`, punto 3

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 65.1 | ¿Una búsqueda muestra avisos de una categoría distinta a la que se busca? | `sin_confirmar`. No los muestra | sin número (punto 3, "Categoría") |
| 65.2 | ¿Qué pasa con el lugar en los resultados si las fotos no cumplen los requisitos? | `sin_confirmar`. La publicación no queda entre los primeros resultados | sin número (punto 3, "Fotos") |

### 66. Mercado Libre: cómo posicionar productos, Argentina

- **Link:** https://vendedores.mercadolibre.com.ar/nota/como-posicionar-tus-productos-en-los-listados
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`, punto 3

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 66.1 | ¿Las publicaciones de catálogo salen primero? ¿De qué fecha es la nota? | `sin_confirmar`. Salen primero. La nota tiene unos 6 años | sin número (punto 3, "Catálogo") |
| 66.2 | ¿Qué dice de la reputación y la exposición? | `sin_confirmar`. En rojo, menos exposición | sin número (punto 3, "Reputación") |

### 67. Mercado Libre: experiencia de compra

- **Link:** https://vendedores.mercadolibre.com.ar/aprender/nota/como-brindar-buena-experiencia-de-compra
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`, punto 3

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 67.1 | ¿Qué pasa con una publicación que tiene reclamos, demoras o cancelaciones? | `sin_confirmar`. Pierde exposición, y se puede pausar o anular | sin número (punto 3, "Experiencia de compra") |

### 68. Mercado Libre: publicar por primera vez

- **Link:** https://vendedores.mercadolibre.com.ar/nota/como-publicar-en-mercado-libre-por-primera-vez/?suScope=prod
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`, punto 3

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 68.1 | ¿Qué exposición da cada tipo de publicación? | `sin_confirmar`. Clásica, alta; Premium, la máxima | sin número (punto 3, "Tipo de publicación") |

### 69. Mercado Libre: calidad de publicaciones

- **Link:** https://developers.mercadolibre.com.ar/calidad-de-publicaciones
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`, punto 3

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 69.1 | ¿Cómo es el puntaje de calidad, y qué niveles tiene? | `sin_confirmar`. De 0 a 100, con un nivel (Básica, Estándar o Profesional en Argentina) y una lista de objetivos pendientes | sin número (punto 3, "El puntaje de calidad") |
| 69.2 | ¿Cuáles son todos los objetivos del puntaje? ¿Entran los clips, la descripción o las cuotas? | No lo sabemos | sin número (punto 3, "Qué no se sabe") |

### 70. Mercado Libre: términos para desarrolladores

- **Link:** https://developers.mercadolibre.com.ar/es-ar-terminos-y-condiciones
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`, punto 4

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 70.1 | ¿Qué dice de usar robots o programas para sacar contenido del sitio? | `sin_confirmar`. Lo prohibirían | sin número (punto 4, "La IA no entra a Mercado Libre") |

### 71. Mercado Libre: publicar muchos productos, México

- **Link:** https://vendedores.mercadolibre.com.mx/nota/publica-muchos-productos-a-la-vez?moduleKeyId=MO210&guideKeyId=GE29
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`, punto 4 y tabla de reglas

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 71.1 | ¿Se pueden traer los productos desde el Excel de otra página de venta, o desde links de productos propios? | `sin_confirmar`. Sí, las dos formas | sin número (punto 4, "Traerlos de otra página") |
| 71.2 | ¿Cuántas publicaciones nuevas se pueden cargar por día? | `sin_confirmar`. Hasta 10000, igual que en Chile (página 37) | `planilla` (relacionada con la regla `ML-103`) |

### 72. GS1: última cifra del código de barras

- **Link:** https://www.gs1.org/services/how-calculate-check-digit-manually
- **Leída:** sin leer todavía
- **Se anota en:** `control/lista_de_control.md`, "La cuenta de la última cifra"

GS1 es la organización que da los códigos de barras oficiales. La cuenta ya se probó con dos códigos y da bien; falta poder citar la página que la explica.

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 72.1 | ¿Cómo se calcula la última cifra? | Sin contar la última, de derecha a izquierda: la primera por 3, la segunda por 1, la tercera por 3, y así. Se suma todo. La última cifra es lo que falta para llegar a la decena siguiente, o 0 si la suma ya termina en 0 | sin número (`control/lista_de_control.md`) |
| 72.2 | ¿La misma cuenta sirve para códigos de 8, 12, 13 y 14 cifras? | Sí, para los cuatro largos. Es como lo hace nuestro control | sin número (`control/lista_de_control.md`) |

### 73. Meta: políticas de comercio

- **Link:** https://www.facebook.com/policies_center/commerce/
- **Leída:** 24-dic-2026, dos veces. En la segunda, el sitio mostró la versión en alemán
- **Se anota en:** `paginas/facebook_marketplace.md` y `paginas/meta_whatsapp.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 73.1 | ¿Se pueden vender productos médicos o de salud, o accesorios para tabaco o drogas? | No, ninguno de los tres | `categoria` (reglas `FM-45` y `MW-106`) |
| 73.2 | ¿Se puede ofrecer un servicio, como imprimir por encargo? | No en el catálogo de Meta. Va en la app WhatsApp Business o como turnos | `categoria` (regla `MW-109`) |

### 74. Meta: archivos digitales

- **Link:** https://www.facebook.com/policies_center/commerce/subscriptions_and_digital_products
- **Leída:** 24-dic-2026, dos veces. En la segunda, el sitio mostró la versión en alemán
- **Se anota en:** `paginas/facebook_marketplace.md` y `paginas/meta_whatsapp.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 74.1 | ¿Qué productos digitales prohíbe? ¿Nombra los archivos para imprimir en 3D (STL)? | Todo lo que se descarga, como PDF, música o juegos. No nombra los STL: que entren ahí es lectura nuestra | `nombre`, `categoria` (reglas `FM-41` y `MW-103`) |

### 75. Meta: marcas ajenas e imitaciones

- **Link:** https://www.facebook.com/policies_center/commerce/third_party_infringement
- **Leída:** 24-dic-2026, dos veces. En la segunda, el sitio mostró la versión en alemán
- **Se anota en:** `paginas/facebook_marketplace.md` y `paginas/meta_whatsapp.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 75.1 | ¿Qué dice de las falsificaciones, las imitaciones y de sugerir un vínculo con una marca? ¿Nombra a los personajes? | Está prohibido. No nombra a los personajes: que los alcance es lectura nuestra | `marcas_o_personajes`, `marca` (reglas `FM-42` y `MW-108`) |

### 76. Meta: armas

- **Link:** https://www.facebook.com/policies_center/commerce/weapons_ammunition_and_explosives
- **Leída:** 24-dic-2026, dos veces. En la segunda, el sitio mostró la versión en alemán
- **Se anota en:** `paginas/facebook_marketplace.md` y `paginas/meta_whatsapp.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 76.1 | ¿Qué armas, piezas y accesorios prohíbe? | Las armas, sus piezas y accesorios (empuñaduras, cargadores, miras), el airsoft, los cuchillos y las espadas | `categoria` (reglas `FM-43` y `MW-105`) |

### 77. Meta: autopartes

- **Link:** https://www.facebook.com/policies_center/commerce/vehicle_parts
- **Leída:** 24-dic-2026, dos veces. En la segunda, el sitio mostró la versión en alemán
- **Se anota en:** `paginas/meta_whatsapp.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 77.1 | ¿Qué autopartes prohíbe? | Airbags, catalizadores y anuladores de emisiones | `categoria` (regla `MW-107`) |

### 78. Meta: países con tienda

- **Link:** https://www.facebook.com/business/help/549256849084694
- **Leída:** 24-dic-2026, dos veces. En la segunda, el sitio mostró la versión en alemán
- **Se anota en:** `paginas/meta_whatsapp.md`
- **Mírala en inglés o en castellano.** La regla `MW-01` (pregunta 78.1) se corrigió en la segunda lectura, cuando el sitio de Meta mostraba la versión en alemán, y falta compararla.

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 78.1 | ¿Figuran Argentina, Chile, Colombia, Perú o Uruguay entre los países con tienda y etiquetas de producto? | No figura ninguno de los cinco | `cuenta` (regla `MW-01`) |
| 78.2 | ¿Cómo figura México? | Con tienda y etiquetas, en beta abierta | `cuenta` (regla `MW-02`) |

### 79. Meta: requisitos de la tienda

- **Link:** https://www.facebook.com/business/help/2347002662267537
- **Leída:** 24-dic-2026, dos veces. En la segunda, el sitio mostró la versión en alemán
- **Se anota en:** `paginas/meta_whatsapp.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 79.1 | ¿Qué pide para tener la tienda? | Cumplir las políticas, representar a tu negocio y a tu dominio, dar datos verdaderos y tener una cuenta confiable | `cuenta` (regla `MW-03`) |

### 80. Meta: pago en la web

- **Link:** https://www.facebook.com/business/help/1314349509894768
- **Leída:** 24-dic-2026, dos veces. En la segunda, el sitio mostró la versión en alemán
- **Se anota en:** `paginas/meta_whatsapp.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 80.1 | ¿Dónde paga quien compra desde la tienda? | En la web del vendedor, no dentro de la app | `cuenta` (regla `MW-04`) |

### 81. Meta: formas de cargar productos

- **Link:** https://www.facebook.com/business/help/1670875312991238
- **Leída:** 24-dic-2026, dos veces. En la segunda, el sitio mostró la versión en alemán
- **Se anota en:** `paginas/meta_whatsapp.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 81.1 | ¿Hasta cuántos productos aconseja cargar a mano? | Menos de 50. Con más, planilla | `cuenta` (regla `MW-06`) |
| 81.2 | Si el video se carga a mano, ¿qué peso y qué medida pide? | Hasta 100 MB y desde 500 × 500 px | `video` (regla `MW-90`) |

### 82. Meta: productos rechazados

- **Link:** https://www.facebook.com/business/help/2741254916111768
- **Leída:** 24-dic-2026, dos veces. En la segunda, el sitio mostró la versión en alemán
- **Se anota en:** `paginas/meta_whatsapp.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 82.1 | ¿Por cuántos productos rechazados se puede apelar a la vez? | Hasta 100 | `cuenta` (regla `MW-07`) |

### 83. Meta: campos del catálogo

- **Link:** https://www.facebook.com/business/help/120325381656392
- **Leída:** 24-dic-2026, dos veces. En la segunda, el sitio mostró la versión en alemán
- **Se anota en:** `paginas/meta_whatsapp.md`
- **Mírala en inglés o en castellano.** Las reglas `MW-10` y `MW-34` (preguntas 83.2 y 83.6) se corrigieron en la segunda lectura, cuando el sitio de Meta mostraba la versión en alemán, y falta compararlas.

Es la página más larga de la lista: un cuadro con cada columna de la planilla. Los nombres de las columnas van en inglés. Se puede contestar por partes.

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 83.1 | ¿Qué columnas son obligatorias? | Código propio (`id`), título, descripción, disponibilidad, condición, precio, link del producto, link de la foto y marca | `titulo`, `descripcion`, `codigo_propio`, `marca`, `condicion`, `precio`, `disponibilidad`, `link_producto`, `foto_1` (reglas `MW-08`, `MW-18`, `MW-25`, `MW-32`, `MW-39`, `MW-53`, `MW-59`, `MW-65` y `MW-69`) |
| 83.2 | `title`: ¿qué largo admite y cuál aconseja? | Admite hasta 200 caracteres. Aconseja hasta 65 | `titulo` (reglas `MW-09` y `MW-10`) |
| 83.3 | `description`: ¿qué largo admite? | Hasta 9999 caracteres | `descripcion` (regla `MW-20`) |
| 83.4 | `id`: ¿qué largo admite? ¿Distingue mayúsculas de minúsculas? ¿Puede ser igual al código de grupo? | Hasta 100 caracteres. Las distingue: `mac-01` y `MAC-01` son dos códigos. Tiene que ser distinto del código de grupo | `codigo_propio` (reglas `MW-26` y `MW-27`) |
| 83.5 | `item_group_id`: ¿cómo se cargan las variantes? | Una fila por combinación, con su código propio y al menos un dato que cambie. Todas llevan el mismo código de grupo | `grupo_de_variantes`, `variantes` (reglas `MW-28` y `MW-30`) |
| 83.6 | `brand`: ¿qué largo admite y qué va? | Hasta 100 caracteres. Va la marca. Poner el nombre del negocio cuando el producto no tiene marca es criterio nuestro | `marca` (reglas `MW-33` y `MW-34`) |
| 83.7 | Código de barras (`gtin`) y código de fabricante (`mpn`): ¿qué formato y qué largo admiten? | El de barras, solo cifras: 8, 12, 13 o 14. El de fabricante es opcional, hasta 100 caracteres | `codigo_de_barras`, `codigo_fabricante` (reglas `MW-35` y `MW-38`) |
| 83.8 | `condition`, `availability` y el estado del producto: ¿qué valores acepta cada uno? | `new`, `refurbished` o `used`. `in stock` u `out of stock`. El estado es opcional: `active` o `archived` | `condicion`, `disponibilidad`, `visibilidad` (reglas `MW-40`, `MW-60` y `MW-64`) |
| 83.9 | Categoría: ¿es obligatoria, y cuál conviene? | Es opcional. Conviene la más específica de la lista de Google o de Facebook, y no "Otros" | `categoria` (regla `MW-41`) |
| 83.10 | Color, material, estampado y talle: ¿qué largo admite cada uno? | Color, material y talle, hasta 200 caracteres. Estampado, hasta 100 | `color`, `material`, `estampado`, `talle` (reglas `MW-43`, `MW-45`, `MW-46` y `MW-48`) |
| 83.11 | ¿Cómo se escribe el color? ¿Cuándo es obligatorio el talle? | El color, con su nombre y no con un código. El talle, en ropa y calzado, para la tienda | `color`, `talle` (reglas `MW-44` y `MW-47`) |
| 83.12 | Género y edad: ¿admiten texto libre? | No: son opcionales y llevan un valor de la lista de Meta, como `unisex`, `adult` o `kids` | `genero`, `edad` (reglas `MW-50` y `MW-51`) |
| 83.13 | `price` y `sale_price`: ¿cómo se escriben? ¿Qué pasa si la oferta no es más baja? | Número con punto, espacio y moneda en tres letras: `15000.00 ARS`. Sin el signo pesos y sin coma. Si la oferta es igual o mayor que el precio, falla | `precio`, `precio_oferta` (reglas `MW-54`, `MW-56` y `MW-57`) |
| 83.14 | ¿Cómo se escriben las fechas de la oferta? | Son opcionales. Inicio, barra y fin, con hora y huso horario. El inicio va como `2026-12-24T00:00-03:00` | `fechas_de_oferta` (regla `MW-58`) |
| 83.15 | Unidades y peso para el envío: ¿cómo se escriben? | Los dos son opcionales. Las unidades, con un número entero. El peso, con número, espacio y unidad: `0.35 kg` o `350 g` | `stock`, `paquete_peso` (reglas `MW-62` y `MW-63`) |
| 83.16 | `link`: ¿puede llevar a cualquier sitio? | En la tienda, solo a tu propio dominio | `link_producto` (regla `MW-67`) |
| 83.17 | ¿Cuántas fotos entran por producto? Si cambia la foto, ¿hay que cambiar el link? | Una principal y hasta 20 más. Sí: una foto nueva con el link viejo no alcanza | `foto`, `foto_1` (reglas `MW-77` y `MW-78`) |
| 83.18 | ¿Cuántos videos entran en la planilla, y qué link llevan? | Hasta 20 por producto, con un link que baja el archivo. Uno de YouTube no sirve | `video` (reglas `MW-86` y `MW-88`) |
| 83.19 | ¿En qué formatos va la planilla, cuánto puede pesar, y se pueden mezclar monedas? | CSV, TSV, XLSX, Google Sheets o XML. Hasta 100 MB por carga, o 4 GB si es programada. Una sola moneda por archivo | `planilla` (reglas `MW-97`, `MW-98` y `MW-100`) |

### 84. Meta: título del catálogo

- **Link:** https://www.facebook.com/business/help/2104231189874655
- **Leída:** 24-dic-2026, dos veces. En la segunda, el sitio mostró la versión en alemán
- **Se anota en:** `paginas/meta_whatsapp.md`
- **Mírala en inglés o en castellano.** La regla `MW-11` (pregunta 84.1) se corrigió en la segunda lectura, cuando el sitio de Meta mostraba la versión en alemán, y falta compararla. Cuenta también si la página lo **exige** o solo lo **aconseja**.

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 84.1 | ¿Qué dice que no vaya en el título? ¿Lo exige o lo aconseja? | Lo aconseja: sin promociones ni elogios (oferta, envío gratis, más vendido, regalo ideal) ni todo en mayúsculas | `titulo` (regla `MW-11`) |
| 84.2 | ¿Qué aconseja poner? | Qué es el producto y el dato que lo distingue de los otros | `titulo` (regla `MW-13`) |

### 85. Meta: descripción del catálogo

- **Link:** https://www.facebook.com/business/help/2302017289821154
- **Leída:** 24-dic-2026, dos veces. En la segunda, el sitio mostró la versión en alemán
- **Se anota en:** `paginas/meta_whatsapp.md`
- **Mírala en inglés o en castellano.** Las reglas `MW-19`, `MW-21`, `MW-22`, `MW-23` y `MW-110` (preguntas 85.1 a 85.4) se corrigieron en la segunda lectura, cuando el sitio de Meta mostraba la versión en alemán, y falta compararlas. Cuenta también si la página lo **exige** o solo lo **aconseja**.

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 85.1 | ¿Cuál es el largo mínimo? ¿Lo exige o lo aconseja? | Lo exige: 30 caracteres | `descripcion` (regla `MW-19`) |
| 85.2 | ¿Qué dice del código HTML, los links y el texto todo en mayúsculas? ¿Exige o aconseja no ponerlos? | Lo exige: la descripción va como texto simple, sin ninguno de los tres | `descripcion` (regla `MW-21`) |
| 85.3 | ¿Qué dice del teléfono, el mail, los signos repetidos, el envío y los datos del negocio? ¿Exige o aconseja no ponerlos? | Lo aconseja: que no vaya ninguno | `descripcion` (reglas `MW-110` y `MW-22`) |
| 85.4 | ¿Cómo tiene que ser, comparada con el título? ¿Lo exige o lo aconseja? | Lo aconseja: más larga y distinta. Suma material, medidas, uso y cuidados | `descripcion` (regla `MW-23`) |
| 85.5 | ¿Dice algo de los textos hechos con IA, o pide avisarlo? | No aparece nada (`no_publicado`) | `todos_los_textos` (regla `MW-95`) |

### 86. Meta: fotos del catálogo

- **Link:** https://www.facebook.com/business/help/686259348512056
- **Leída:** 24-dic-2026, dos veces. En la segunda, el sitio mostró la versión en alemán
- **Se anota en:** `paginas/meta_whatsapp.md`
- **Mírala en inglés o en castellano.** Las reglas `MW-72`, `MW-73` y `MW-79` (preguntas 86.1 y 86.3) se corrigieron en la segunda lectura, cuando el sitio de Meta mostraba la versión en alemán, y falta compararlas. Cuenta también si la página lo **exige** o solo lo **aconseja**.

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 86.1 | ¿Qué medida pide? ¿La exige o la aconseja? ¿Con qué forma se ven las fotos? | Aconseja 1024 × 1024 px. Las tiendas de Facebook e Instagram las muestran cuadradas | `foto` (reglas `MW-72` y `MW-73`) |
| 86.2 | ¿Cuántas fotos aconseja, y cuáles? | Cuatro o más: el producto entero, otros ángulos, un detalle y en uso | `foto` (reglas `MW-76` y `MW-82`) |
| 86.3 | ¿Qué dice que no vaya sobre la foto? ¿Lo exige o lo aconseja? ¿Habla de cualquier texto o solo del que tapa el producto? | Lo aconseja: sin texto, llamados a comprar, códigos ni marcas de agua que tapen el producto, ni datos que vencen | `foto` (regla `MW-79`) |
| 86.4 | ¿Tiene que mostrar el producto que se entrega? ¿Es obligatorio el fondo blanco? | Tiene que mostrar lo que se entrega. El fondo blanco se aconseja, pero no es obligatorio | `foto` (reglas `MW-80` y `MW-81`) |
| 86.5 | ¿Dice algo de las fotos hechas con IA? | No encontramos ninguna regla para el catálogo (`no_publicado`) | `foto` (regla `MW-94`) |

### 87. Meta: plantilla del catálogo

- **Link:** https://www.facebook.com/business/help/1898524300466211
- **Leída:** 24-dic-2026, dos veces. En la segunda, el sitio mostró la versión en alemán
- **Se anota en:** `paginas/meta_whatsapp.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 87.1 | ¿Se pueden cambiar los nombres de las columnas? | No: los de la fila 1 quedan en inglés, como vienen en la plantilla | `planilla` (regla `MW-99`) |

### 88. Meta: catálogo al día

- **Link:** https://www.facebook.com/business/help/2086567618225367
- **Leída:** 24-dic-2026, dos veces. En la segunda, el sitio mostró la versión en alemán
- **Se anota en:** `paginas/meta_whatsapp.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 88.1 | ¿Cada cuánto aconseja actualizar el precio y las unidades? | Una vez por día o más | `planilla` (regla `MW-102`) |

### 89. Mercado Libre: título, México

- **Link:** https://www.mercadolibre.com.mx/ayuda/hacer-un-buen-titulo_677
- **Leída:** sin leer todavía
- **Se anota en:** `paginas/mercadolibre.md`

| N.º | Pregunta exacta | Valor de hoy | `campo` |
|---|---|---|---|
| 89.1 | ¿Pide que el título vaya sin signos de puntuación ni símbolos? ¿Lo exige o lo aconseja? ¿La página muestra una fecha? | `sin_confirmar`. Lo tomamos como consejo, en todos los países | `titulo` (regla `ML-105`) |

---

## Reglas sin página oficial

Estas no llevan número de página, porque no hay una página oficial que dé el dato. Si encuentras una, mándanos el link en un aviso de GitHub.

**No tienen página oficial.** La más útil es `LI-03`, porque frena publicaciones: si la licencia estándar de MakerWorld deja o no vender la pieza.

| Regla | Se anota en | Valor de hoy | Link que trae | Qué falta mirar |
|---|---|---|---|---|
| `LI-03` | `temas/licencias_3d.md` | La licencia estándar de MakerWorld no deja vender la pieza impresa | [ModelRover](https://modelrover.com/g/makerworld-standard-digital-file-license), que no es la página oficial | Si ese sitio lo sigue diciendo, y el texto de la licencia en MakerWorld. El acuerdo de la página 10 solo la nombra |
| `AM-31` | `paginas/amazon_mexico.md` | No encontramos el largo máximo de la descripción en Amazon México. Usamos 2000 caracteres por prudencia | no tiene | Si alguna página de Amazon da el número |
| `ML-27` | `paginas/mercadolibre.md` | En Mercado Libre, no marcar "No aplica" en una característica si el dato existe | [Atributos de publicación, Base](https://base.com/es-AR/blog/atributos-publicacion-mercado-libre/), que no es la página oficial | Si ese sitio lo sigue diciendo, y si alguna página de Mercado Libre lo dice |
| `WC-81` | `paginas/woocommerce.md` | No encontramos una lista de productos prohibidos para el programa instalado en un sitio propio | no tiene | Si alguna página de WooCommerce la publica |
| Dato sin número | `paginas/mercadolibre.md`, punto 3 | El precio, las ventas y el envío cambian la posición en Mercado Libre | [Algoritmo de posicionamiento, Base](https://base.com/es-AR/blog/algoritmo-posicionamiento-mercado-libre-2026/), que no es la página oficial | Si alguna página de Mercado Libre lo dice |

**Ya tienen el link de la página oficial donde se buscó, y ahí no aparece.** No hace falta abrirlas a mano: las dos de WooCommerce se dejan leer con un programa y se releen en la actualización de cada mes. `MW-95` también estaba acá: ahora tiene su pregunta, la 85.5.

| Regla | Se anota en | Valor de hoy | Link que trae | Qué falta mirar |
|---|---|---|---|---|
| `WC-14` | `paginas/woocommerce.md` | No encontramos una regla que limite los textos hechos con IA en una tienda propia, ni que obligue a avisar | [guía de importación](https://woocommerce.com/document/product-csv-importer-exporter/), la página oficial donde se buscó: no aparece | Si alguna página de WooCommerce lo dice |
| `WC-64` | `paginas/woocommerce.md` | No encontramos una regla que prohíba las fotos hechas con IA en una tienda propia, ni que obligue a avisar | [fotos de producto](https://woocommerce.com/document/adding-product-images-and-galleries/), la página oficial donde se buscó: no aparece | Si alguna página de WooCommerce lo dice |
