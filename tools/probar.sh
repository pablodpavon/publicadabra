#!/bin/bash
# Corre todas las pruebas. Uso: bash tools/probar.sh
# Sale 0 si nada falló y 1 si algo falló. No escribe nada en el repositorio.
if ! command -v python3 >/dev/null 2>&1; then
    printf '%s\n' 'No se encontró python3.'
    exit 1
fi
raiz=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd -P) || exit 1
temporal=$(mktemp -d) || exit 1
trap 'rm -rf -- "$temporal"' EXIT
trap 'exit 1' HUP INT TERM
export PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8 PYTHONUTF8=1
python3 - "$raiz" "$temporal" <<'PY'
import csv
import re
import shutil
import subprocess
import sys
from pathlib import Path

raiz, temporal = map(Path, sys.argv[1:])
control = raiz / 'skills/publicadabra/control/controlar.py'
fallas, omitidas = [], []
cuentas = {'buenas': 0, 'malas': 0}

def ejecutar(args):
    return subprocess.run(['python3', str(control)] + [str(x) for x in args],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          universal_newlines=True)

def prueba(nombre, args):
    resultado = ejecutar(args)
    if resultado.returncode:
        fallas.append(nombre)
        print('{}: falló\n{}'.format(nombre, resultado.stdout.rstrip()))
    else:
        print('{}: anduvo'.format(nombre))

prueba('Reglas bien escritas', ['--revisar-reglas'])
vencidas = subprocess.run(['python3', str(raiz / 'tools/vencidas.py')],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          universal_newlines=True)
if vencidas.returncode:
    fallas.append('lista de vencidas')
    print('Lista de vencidas: falló\n{}'.format(vencidas.stdout.rstrip()))
else:
    print('Lista de vencidas: anduvo')

base = temporal / 'base'
(base / 'paginas').mkdir(parents=True)
(base / 'temas').mkdir()
shutil.copytree(str(raiz / 'skills/publicadabra/plantillas'), str(base / 'plantillas'))
cabecera = '| id | campo | tipo | valor | exigencia | pais | alcance | regla | nivel | rotulo | fuente | leido | rige_desde |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|\n'
filas = [
    '| ML-01 | titulo | max_caracteres | 60 | obligatoria | todos | todos | Máximo de título | oficial | confirmada_en_la_fuente | [fuente](https://example.com) | 24-dic-2026 | |',
    '| ML-02 | titulo | texto_prohibido | `prohibido` | obligatoria | todos | todos | Palabra prohibida | oficial | confirmada_en_la_fuente | [fuente](https://example.com) | 24-dic-2026 | |',
    '| ML-03 | titulo | palabra_con_prueba | `seguro` pide papel_otros | obligatoria | todos | todos | Palabra con prueba | oficial | confirmada_en_la_fuente | [fuente](https://example.com) | 24-dic-2026 | |',
    '| ML-04 | todos_los_textos | palabra_con_prueba | `irrompible` pide papel_otros | obligatoria | todos | todos | Promesa en cualquier texto | oficial | confirmada_en_la_fuente | [fuente](https://example.com) | 24-dic-2026 | |',
    '| ML-05 | titulo | max_caracteres | 5 | obligatoria | todos | categoria: Juguetes | Máximo de una categoría | oficial | confirmada_en_la_fuente | [fuente](https://example.com) | 24-dic-2026 | |',
    '| ML-06 | material | freno | contiene `PLA` | obligatoria | todos | categoria: Belleza | Freno de una categoría | oficial | confirmada_en_la_fuente | [fuente](https://example.com) | 24-dic-2026 | |',
    '| ML-07 | foto_1 | a_mano | A photo of its own per variant | obligatoria | todos | categoria: Jardín + cuando:tiene_variantes | Una foto por variante | oficial | confirmada_en_la_fuente | [fuente](https://example.com) | 24-dic-2026 | |',
    '| ML-08 | codigo_fabricante | max_caracteres | 20 | obligatoria | todos | todos | Máximo del código de fabricante | oficial | confirmada_en_la_fuente | [fuente](https://example.com) | 24-dic-2026 | |',
    '| ML-09 | foto | a_mano | The link to the photo | obligatoria | todos | cuando:se_importa | Cada foto va con su dirección | oficial | confirmada_en_la_fuente | [fuente](https://example.com) | 24-dic-2026 | |',
]
(base / 'paginas/mercadolibre.md').write_text('# Página inventada\n\n## 1. Datos\n\n- prefijo: ML\n- paises: argentina\n- canales: no_tiene\n\n' + cabecera + '\n'.join(filas) + '\n', encoding='utf-8')
(base / 'temas/licencias_3d.md').write_text('# Reglas inventadas\n\n' + cabecera + '| LI-01 | licencia | freno | contiene `NC` salvo permiso_del_autor | obligatoria | todos | cuando:lo_fabrico | Licencia | oficial | confirmada_en_la_fuente | [fuente](https://example.com) | 24-dic-2026 | |\n', encoding='utf-8')
ficha_txt = (base / 'plantillas/ficha_producto.md').read_text(encoding='utf-8').split('```\n# datos_del_negocio\n', 1)[1].rsplit('\n```', 1)[0]
ficha_txt = '# datos_del_negocio\n' + ficha_txt
ficha_txt = ficha_txt.replace('| medidas_detalle | Do the 12 cm include the saucer? Did you measure it, or is it a calculation? | it isn\'t in the spreadsheet | FALTA |', '| medidas_detalle | Medido | respuesta | lo_dijo_la_persona |')
ficha_txt = ficha_txt.replace('| codigo_de_barras | no_tiene | answer from (today\'s date) | lo_dijo_la_persona |', '| codigo_de_barras | 2001234567893 | respuesta | lo_dijo_la_persona |')
pub_txt = (base / 'plantillas/publicacion.md').read_text(encoding='utf-8').split('````\n# publicacion ', 1)[1].split('\n````', 1)[0]
pub_txt = '# publicacion ' + pub_txt
pub_txt = pub_txt.replace('| estado | FALTA_UN_DATO_TUYO |', '| estado | LISTA_PARA_PEGAR |').replace('- valor: no_tiene\n\n### variantes', '- valor: 2001234567893\n\n### variantes')
ficha, pub = temporal / 'ficha.md', temporal / 'publicacion.md'
ficha.write_text(ficha_txt, encoding='utf-8')
pub.write_text(pub_txt, encoding='utf-8')
comun = [pub, ficha, '--base', base, '--hoy', '24-dic-2026']
prueba('Control: publicación buena', comun)
# Lo que se cambia se busca por su clave, no por su texto: así las plantillas se pueden tocar sin romper estos casos.
def buscar(patron, texto):
    hallado = re.search(patron, texto)
    return hallado.group(0) if hallado else 'NO ESTÁ EN LA PLANTILLA'
titulo = buscar(r'(?ms)^### titulo\b[^\n]*\n.*?^```\n(.*?)\n```$', pub_txt)
tabla = buscar(r'(?ms)^### caracteristicas\b.*?^\|(?:---\|)+$', pub_txt)
def con_titulo(nuevo):
    return ('publicacion', titulo, titulo.split('```\n', 1)[0] + '```\n' + nuevo + '\n```')
def con_campo(clave, texto):
    return ('publicacion', titulo, '### {0} · Campo de prueba\n- accion: pegar\n- largo: {1} caracteres\n- sale_de: material\n\n```\n{2}\n```\n\n'.format(clave, len(texto), texto) + titulo)
def con_caracteristica(nombre, valor):
    return ('publicacion', tabla, tabla + '\n| {} | {} | material |'.format(nombre, valor))
def en_ficha(dato, valor):
    return ('ficha', buscar(r'(?m)^\| ' + dato + r' \|.*$', ficha_txt), '| {} | {} | respuesta | lo_dijo_la_persona |'.format(dato, valor))
def con_fila(variante, titulo_nuevo, codigo='no_aplica'):
    fila = buscar(r'(?m)^\| ' + variante + r' \|.*$', pub_txt)
    return ('publicacion', fila, re.sub(r'no_aplica \| no_aplica \|$', '{} | {} |'.format(titulo_nuevo, codigo), fila))
def cambia(variante, texto):
    fila = buscar(r'(?m)^\| ' + variante + r' \|.*$', ficha_txt)
    return ('ficha', fila, fila.replace('| nada |', '| {} |'.format(texto)))
sin_columnas = [('publicacion', '| fotos | titulo | codigo_fabricante |\n|---|---', '| fotos |\n')]
sin_columnas += [('publicacion', '| foto_{} | no_aplica | no_aplica |'.format(n), '| foto_{} |'.format(n)) for n in (1, 2, 3)]
jardin = en_ficha('categoria', 'Jardín > Macetas')
con_foto = [('publicacion', '- archivo: FALTA', '- archivo: maceta_03.jpg'), ('publicacion', '- archivo: FALTA', '- archivo: maceta_04.jpg')]
general = en_ficha('codigo_fabricante', 'MAC-PRISMA')
por_color = [general, cambia('v1', 'peso = 210 g; codigo_fabricante = MAC-PRISMA-BLA'), cambia('v2', 'codigo_fabricante = MAC-PRISMA-NEG')]
de_otro = en_ficha('quien_lo_diseno', 'Autor Ejemplo')
reservados = en_ficha('licencia', 'Todos los derechos reservados')
con_permiso = [en_ficha('permiso_del_autor', 'si: mail del 20-dic-2026'), en_ficha('licencia_link', 'https://example.com/modelo'), en_ficha('prueba_guardada', 'si: captura')]
desde_4 = en_ficha('edad', 'Desde 4 años')
importar = ('publicacion', '| forma_de_carga | pegar |', '| forma_de_carga | importar |')
def con_link(archivo):
    fila = buscar(r'(?m)^\| foto_\d+ \| ' + re.escape(archivo) + r' \|.*$', ficha_txt)
    return ('ficha', fila, fila.replace('| si | no_aplica |', '| si | https://example.com/fotos/{} |'.format(archivo)))
dos_fotos = ('publicacion', '- archivo: FALTA', '- archivo: maceta_02.jpg')
# Cada caso: nombre, motivo del rechazo (o None si tiene que pasar) y los cambios.
casos = [
    ('número', 'dato_fuera_de_la_ficha', [('publicacion', '12 cm de alto', '99 cm de alto')]),
    ('material', 'dato_fuera_de_la_ficha', [('publicacion', 'en PLA, para plantas', 'en madera, para plantas')]),
    ('código de barras', 'codigo_de_barras', [('publicacion', '- valor: 2001234567893', '- valor: 2001234567894')]),
    ('código propio repetido', 'codigo_propio', [('publicacion', 'MAC-PRISMA-NEG | no_tiene', 'MAC-PRISMA-BLA | no_tiene')]),
    ('foto con IA', 'foto_1_real', [('publicacion', '- origen: real', '- origen: hecha_con_ia')]),
    ('título largo', 'ML-01', [con_titulo('Maceta con plato' + ' geométrica' * 6)]),
    ('palabra prohibida', 'ML-02', [con_titulo('Maceta prohibido')]),
    ('palabra sin prueba', 'ML-03', [con_titulo('Maceta seguro')]),
    ('licencia', 'LI-01', [en_ficha('licencia', 'NC')]),
    ('estado', 'estado', [('ficha', '| medidas_detalle | Medido | respuesta | lo_dijo_la_persona |', '| medidas_detalle | FALTA | respuesta | FALTA |')]),
    ('licencia que no deja vender', 'licencia', [de_otro, reservados]),
    ('licencia propia de otro', 'licencia', [de_otro]),
    ('licencia con permiso, pasa', None, [de_otro, reservados] + con_permiso),
    ('promesa en una característica', 'ML-04', [con_caracteristica('Irrompible', 'Sí')]),
    ('promesa en la garantía', 'ML-04', [con_campo('garantia', 'Irrompible')]),
    ('promesa en un texto alternativo', 'ML-04', [con_campo('texto_alternativo_1', 'Maceta irrompible')]),
    ('garantía común, pasa', None, [con_campo('garantia', 'Si llega rota, la cambiamos')]),
    ('característica que dice que no, pasa', None, [con_caracteristica('Irrompible', 'No')]),
    ('edad que contradice', 'dato_fuera_de_la_ficha', [desde_4, con_caracteristica('Edad', '3 a 12 años')]),
    ('edad que entra, pasa', None, [desde_4, con_caracteristica('Edad', '5 a 13 años')]),
    ('regla de su categoría', 'ML-05', [en_ficha('categoria', 'Juguetes > Macetas')]),
    ('freno de su categoría', 'ML-06', [en_ficha('categoria', 'Belleza > Macetas')]),
    ('variantes sin las dos columnas nuevas, pasa', None, sin_columnas),
    ('color sin foto', 'ML-07', [jardin]),
    ('un solo color sin foto', 'ML-07', [jardin, con_foto[0]]),
    ('cada color con su foto, pasa', None, [jardin] + con_foto),
    ('título largo en una variante', 'ML-01', [con_fila('v2', 'Maceta con plato' + ' geométrica' * 6)]),
    ('palabra prohibida en una variante', 'ML-02', [con_fila('v2', 'Maceta negra prohibido')]),
    ('palabra sin prueba en una variante', 'ML-03', [con_fila('v2', 'Maceta negra seguro')]),
    ('número en el título de una variante', 'dato_fuera_de_la_ficha', [con_fila('v2', 'Maceta negra, 99 cm')]),
    ('código de fabricante de otra variante', 'dato_fuera_de_la_ficha', por_color + [con_fila('v2', 'Maceta negra', 'MAC-PRISMA-BLA')]),
    ('código de fabricante largo en una variante', 'ML-08', [general, cambia('v2', 'codigo_fabricante = MAC-PRISMA-NEGRO-MATE-12'), con_fila('v2', 'Maceta negra', 'MAC-PRISMA-NEGRO-MATE-12')]),
    ('importar una foto sin su link', 'ML-09', [importar]),
    ('importar la segunda foto sin su link', 'ML-09', [importar, con_link('maceta_01.jpg'), dos_fotos]),
    ('importar cada foto con su link, pasa', None, [importar, con_link('maceta_01.jpg'), con_link('maceta_02.jpg'), dos_fotos]),
    ('pegar una foto sin su link, pasa', None, [dos_fotos]),
    ('título y código de cada variante, pasa', None, por_color + [con_fila('v1', 'Maceta blanca, PLA, 12 cm', 'MAC-PRISMA-BLA'), con_fila('v2', 'Maceta negra, PLA, 12 cm', 'MAC-PRISMA-NEG')]),
]
def armar(nombre, cambios):
    textos = {'publicacion': pub_txt, 'ficha': ficha_txt}
    roto = False
    for destino, antes, despues in cambios:
        cambiado = textos[destino].replace(antes, despues, 1)
        roto = roto or cambiado == textos[destino]
        textos[destino] = cambiado
    if roto:
        fallas.append('control: ' + nombre)
        print('Control: {}: falló, no cambió el dato'.format(nombre))
        return False
    pub.write_text(textos['publicacion'], encoding='utf-8')
    ficha.write_text(textos['ficha'], encoding='utf-8')
    return True

for nombre, motivo, cambios in casos:
    if armar(nombre, cambios):
        prueba('Control: ' + nombre, comun + (['--espera', motivo] if motivo else []))

# Los avisos no rechazan nada: se mira si el control los dice. Cada caso: nombre, texto, si tiene que estar y los cambios.
ajeno = '[dato_fuera_de_la_ficha] codigo_fabricante:'
papel = "papel isn't listed as a material"
def con_texto(texto):
    return [con_campo('descripcion_corta', texto)]
avisos = [
    ('avisa que un color no tiene foto', '[foto] variantes v2:', True, []),
    ('no avisa si cada color tiene su foto', '[foto] variantes', False, con_foto),
    ('no avisa por el código de una variante', ajeno, False, por_color + [con_campo('codigo_fabricante', 'MAC-PRISMA-NEG')]),
    ('avisa por un código que no está en la ficha', ajeno, True, por_color + [con_campo('codigo_fabricante', 'MAC-PRISMA-AZU')]),
    ('los papeles del juguete no son un material', papel, False, con_texto('Te mandamos los papeles del juguete')),
    ('los papeles en regla no son un material', papel, False, con_texto('Viene con sus papeles en regla')),
    ('el papel del ensayo no es un material', papel, False, con_texto('Te mandamos el papel del ensayo')),
    ('avisa por el papel como material', papel, True, con_texto('Flores de papel')),
    ('avisa por los papeles como material', papel, True, con_texto('Flores hechas con papeles de colores')),
    ('avisa por el papel aunque nombre los papeles', papel, True, con_texto('Flores de papel, con los papeles del juguete')),
]
def prueba_aviso(nombre, args, texto, tiene_que_estar):
    salida = ejecutar(args).stdout
    if (texto in salida) == tiene_que_estar:
        print('{}: anduvo'.format(nombre))
    else:
        fallas.append(nombre)
        print('{}: falló, {} el aviso {}\n{}'.format(nombre, 'falta' if tiene_que_estar else 'sobra', texto, salida.rstrip()))
for nombre, texto, tiene_que_estar, cambios in avisos:
    if armar(nombre, cambios):
        prueba_aviso('Control: ' + nombre, comun, texto, tiene_que_estar)

# Con las reglas de verdad: el control reconoce la de Google por cómo está escrita (formato_de_reglas.md, punto 3).
google = raiz / 'ejemplos/salidas/P01_maceta/P01_google_argentina.md'
sin_foto = re.sub(r'(?ms)^(### foto_2\b.*?^- archivo: )\S+$', r'\1FALTA', google.read_text(encoding='utf-8'), count=1)
pub.write_text(sin_foto, encoding='utf-8')
prueba('Google: un color sin foto', [pub, google.parent / 'ficha.md', '--espera', 'GG-38'])

# También con las reglas de verdad: copias de los ejemplos con un solo dato cambiado.
copia = temporal / 'copia'
def armar_copia(nombre, publicacion, cambios):
    """Copia la publicación, su ficha y sus planillas, y cambia lo pedido: (qué archivo, patrón, texto nuevo)."""
    origen = raiz / 'ejemplos' / publicacion
    shutil.rmtree(str(copia), ignore_errors=True)
    copia.mkdir()
    for archivo in [origen, origen.parent / 'ficha.md'] + list(origen.parent.glob('*_importar.*')):
        shutil.copy(str(archivo), str(copia))
    for destino, patron, nuevo in cambios:
        archivo = copia / {'publicacion': origen.name, 'ficha': 'ficha.md'}.get(destino, destino)
        antes = archivo.read_text(encoding='utf-8')
        despues = re.sub(patron, lambda m: nuevo, antes, flags=re.M)
        if antes == despues:
            fallas.append(nombre)
            print('{}: falló, no cambió el dato'.format(nombre))
            return None
        archivo.write_text(despues, encoding='utf-8')
    return [copia / origen.name, copia / 'ficha.md', '--hoy', '24-dic-2026']
def ficha_dice(dato, valor):
    return ('ficha', r'^\| ' + dato + r' \|.*$', '| {} | {} | respuesta | lo_dijo_la_persona |'.format(dato, valor))
def direccion(texto):
    return ('publicacion', r'(?s)(?<=^### url_corta)(.*?)^```\n.*?\n```$', ' · URL handle\n- accion: pegar\n\n```\n' + texto + '\n```')
def sin_link(archivo):
    return ('ficha', r'https://example\.com/fotos/' + re.escape(archivo), 'FALTA')
maceta, soporte, dinosaurio, llavero, botella, organizadores = (
    'salidas/P01_maceta/P01_{}_argentina.md', 'salidas/P02_soporte_auriculares/P02_{}_argentina.md',
    'salidas/P03_dinosaurio/P03_{}_argentina.md', 'salidas/P04_llavero/P04_{}_argentina.md',
    'salidas/P05_botella/P05_{}_mexico.md', 'salidas/P06_organizadores/P06_{}_mexico.md')
a_mano_o_no = organizadores.format('amazon_mexico')
def hecho_a_mano(respuesta):
    return ficha_dice('otro_hecho_a_mano', respuesta)
vineta_larga = ('publicacion', r'(?s)(?<=^### vineta_1)(.*?)^```\n.*?\n```$', ' · Viñeta 1\n- accion: pegar\n\n```\n' + 'Para ordenar un cajón. ' * 25 + '\n```')
catalogo = 'malas/M07_foto_que_no_sirve/P06_meta_whatsapp_mexico_catalogo_de_meta.md'
fuera = 'dato_fuera_de_la_ficha'
de_verdad = [
    ('Google: falta el link de la segunda foto en la ficha', 'GG-27', botella.format('google'), [sin_link('botella_02.jpg')]),
    ('Google: falta el link en la planilla', 'GG-27', botella.format('google'), [('P05_google_importar.tsv', r'https://example\.com/fotos/botella_01\.jpg', '')]),
    ('Google: falta el link de un color en la planilla', 'GG-27', maceta.format('google'), [('P01_google_importar.tsv', r'https://example\.com/fotos/maceta_03\.jpg', '')]),
    ('Google: el link de la principal está en otra columna', 'GG-27', botella.format('google'), [('P05_google_importar.tsv', r'\timage_link\tadditional_image_link', '\tadditional_image_link\timage_link')]),
    ('Google: cada foto con su link, pasa', None, botella.format('google'), []),
    ('Google: soporte sin el link, no está listo', 'GG-27', soporte.format('google'), [sin_link('soporte_01.jpg')]),
    ('Google: llavero sin un link, no está listo', 'GG-27', llavero.format('google'), [sin_link('llavero_01.jpg')]),
    ('Google: organizadores sin el link, no está listo', 'GG-27', organizadores.format('google'), [sin_link('organizadores_02.jpg')]),
    ('Dirección corta: otra cantidad', fuera, organizadores.format('shopify'), [direccion('juego-de-7-organizadores-de-cajon')]),
    ('Dirección corta: una medida como cantidad', fuera, organizadores.format('shopify'), [direccion('juego-de-5-organizadores-de-cajon')]),
    ('Dirección corta: otro número en el código', fuera, dinosaurio.format('shopify'), [direccion('dinosaurio-articulado-dino-99')]),
    ('Dirección corta: el código con un número de otra fila', fuera, dinosaurio.format('shopify'), [direccion('dinosaurio-articulado-dino-20')]),
    ('Dirección corta: un código ajeno', fuera, dinosaurio.format('shopify'), [direccion('dinosaurio-articulado-xr20')]),
    ('Dirección corta: otra medida', fuera, botella.format('shopify'), [direccion('botella-termica-900-ml')]),
    ('Dirección corta: otra unidad', fuera, dinosaurio.format('shopify'), [direccion('dinosaurio-18-kg')]),
    ('Antiderrame, sin una prueba', 'UR-06', botella.format('amazon_mexico'), [('publicacion', r'[Tt]apa de rosca', 'tapa de rosca antiderrame')]),
    ('Hecho a Mano: con un sí, su tope es obligatorio', 'AM-25', a_mano_o_no, [hecho_a_mano('si'), vineta_larga]),
    ('Hecho a Mano: con un no, su tope no cuenta, pasa', None, a_mano_o_no, [hecho_a_mano('no'), vineta_larga]),
    ('Hecho a Mano: sin respuesta, solo avisa, pasa', None, a_mano_o_no, [vineta_larga]),
]
for nombre, motivo, publicacion, cambios in de_verdad:
    args = armar_copia(nombre, publicacion, cambios)
    if args:
        prueba(nombre, args + (['--espera', motivo] if motivo else []))
remera = ficha_dice('nombre', 'Remera lisa')
en_direccion = '[dato_fuera_de_la_ficha] url_corta:'
falta_un_dato = 'Correct status: FALTA_UN_DATO_TUYO.'
de_verdad = [
    ('Google: soporte, el estado que corresponde', falta_un_dato, True, soporte.format('google'), [sin_link('soporte_01.jpg')]),
    ('Google: llavero, el estado que corresponde', falta_un_dato, True, llavero.format('google'), [sin_link('llavero_01.jpg')]),
    ('Google: organizadores, el estado que corresponde', falta_un_dato, True, organizadores.format('google'), [sin_link('organizadores_02.jpg')]),
    ('Google: avisa si no encuentra la planilla', '[GG-27] planilla:', True, botella.format('google'), [('publicacion', r'P05_google_importar\.tsv', 'otra.tsv')]),
    ('Talle: un juguete no lleva', '[GG-87]', False, dinosaurio.format('google'), []),
    ('Talle: un llavero no lleva', '[GG-87]', False, llavero.format('google'), []),
    ('Talle: un organizador no lleva', '[GG-87]', False, organizadores.format('google'), []),
    ('Talle: un organizador en el catálogo de Meta no lleva', '[MW-47]', False, catalogo, []),
    ('Talle: algo para guardar ropa no lleva', '[GG-87]', False, organizadores.format('google'), [ficha_dice('nombre', 'Organizador de zapatos'), ficha_dice('para_que_sirve', 'Guardar medias y remeras')]),
    ('Talle: un llavero con forma de zapatilla no lleva', '[GG-87]', False, llavero.format('google'), [ficha_dice('nombre', 'Llavero zapatilla')]),
    ('Talle: avisa en una remera', '[GG-87] talle:', True, llavero.format('google'), [remera]),
    ('Talle: avisa si la marca va primero', '[GG-87] talle:', True, llavero.format('google'), [ficha_dice('nombre', 'Marca Ejemplo remera lisa')]),
    ('Talle: avisa en un paquete de remeras', '[GG-87] talle:', True, llavero.format('google'), [ficha_dice('nombre', 'Pack de 3 remeras')]),
    ('Talle: avisa en una remera en el catálogo de Meta', '[MW-47] talle:', True, catalogo, [remera]),
    ('Talle: avisa si lo dice para qué sirve', '[GG-87] talle:', True, llavero.format('google'), [ficha_dice('para_que_sirve', 'Ropa para entrenar')]),
    ('Talle: avisa si lo dice la categoría', '[GG-87] talle:', True, llavero.format('google'), [ficha_dice('categoria', 'Hombre > Remeras')]),
    ('Hecho a Mano: con un sí, muestra sus reglas', '[AM-103]', True, a_mano_o_no, [hecho_a_mano('si')]),
    ('Hecho a Mano: con un sí, no las pone en duda', 'It applies only to: Hecho a Mano', False, a_mano_o_no, [hecho_a_mano('si')]),
    ('Hecho a Mano: sin respuesta, dice para quién valen', 'It applies only to: Hecho a Mano', True, a_mano_o_no, []),
    ('Hecho a Mano: sin respuesta, avisa por el tope', '[AM-25] vineta_1:', True, a_mano_o_no, [vineta_larga]),
    ('Hecho a Mano: con un no, no las muestra', '[AM-103]', False, a_mano_o_no, [hecho_a_mano('no')]),
    ('Hecho a Mano: en reventa, no las muestra', '[AM-103]', False, a_mano_o_no, [hecho_a_mano('si'), ficha_dice('fabricado_o_reventa', 'lo_revendo')]),
    ('Dirección corta: la cantidad de la ficha', en_direccion, False, organizadores.format('shopify'), [direccion('juego-de-4-organizadores-de-cajon')]),
    ('Dirección corta: el código de la ficha', en_direccion, False, dinosaurio.format('shopify'), [direccion('dinosaurio-articulado-dino-18')]),
    ('Dirección corta: una medida sin la unidad', en_direccion, False, organizadores.format('shopify'), [direccion('organizador-24-blanco')]),
    ('Dirección corta: una medida con la unidad', en_direccion, False, botella.format('shopify'), [direccion('botella-termica-750ml-26-cm')]),
    ('Dirección corta: una medida con coma', en_direccion, False, llavero.format('shopify'), [direccion('llavero-ejemplin-5-5-x-4-cm')]),
]
for nombre, texto, tiene_que_estar, publicacion, cambios in de_verdad:
    args = armar_copia(nombre, publicacion, cambios)
    if args:
        prueba_aviso(nombre, args, texto, tiene_que_estar)

# Las planillas para importar llevan las columnas de la que trajo la persona (lista_de_control.md, paso 10).
def leer_planilla(archivo):
    with open(str(archivo), encoding='utf-8-sig', newline='') as abierto:
        filas = [fila for fila in csv.reader(abierto) if fila]
    return filas[0], filas[1:]

def columnas_tocadas(planilla, original, no_se_sacan):
    """Qué cambió en las columnas. Si están intactas, nada."""
    encabezados, filas = planilla
    nuevas = [x for x in encabezados if x not in original]
    faltan = [x for x in no_se_sacan if x not in encabezados]
    if nuevas:
        return 'tiene columnas que no estaban: {}'.format(', '.join(nuevas))
    if faltan:
        return 'le faltan columnas: {}'.format(', '.join(faltan))
    if encabezados != [x for x in original if x in encabezados]:
        return 'las columnas están en otro orden, o hay una repetida'
    if any(len(fila) != len(encabezados) for fila in filas):
        return 'una fila no tiene una celda por columna'
    return ''

def sin_columna(planilla, nombre):
    lugar = planilla[0].index(nombre)
    return tuple([fila[:lugar] + fila[lugar + 1:] for fila in parte] for parte in ([planilla[0]], planilla[1]))

def controlar_planillas(pagina):
    planillas = sorted((raiz / 'ejemplos/salidas').glob('*/*_{}_importar.csv'.format(pagina)))
    if not planillas:
        omitidas.append('las columnas de las planillas de {}'.format(pagina))
    for archivo in planillas:
        nombre = 'Columnas de {}'.format(archivo.name)
        planilla = leer_planilla(archivo)
        originales = list((raiz / 'ejemplos/productos' / archivo.parent.name).glob('planilla_{}_*.csv'.format(pagina)))
        if originales:
            original, filas = leer_planilla(originales[0])
            no_se_sacan = original
            if pagina == 'shopify':
                # Shopify deja sacar las que no se cambian, menos estas (shopify.md, punto 4).
                con_opciones = any(fila[original.index('Option1 name')] for fila in filas)
                no_se_sacan = ['Title', 'URL handle', 'Status'] + (['Option1 name', 'Option1 value'] if con_opciones else [])
        elif pagina == 'shopify':
            # Una tienda que todavía no exportó nada: van las que nombra shopify.md, punto 4.
            texto = (raiz / 'skills/publicadabra/paginas/shopify.md').read_text(encoding='utf-8')
            original = no_se_sacan = next(csv.reader([buscar(r'(?m)^Title,URL handle,.*$', texto)]))
        else:
            fallas.append(nombre)
            print('{}: falló, no está la planilla original'.format(nombre))
            continue
        motivo = columnas_tocadas(planilla, original, no_se_sacan)
        if motivo:
            fallas.append(nombre)
            print('{}: falló, {}'.format(nombre, motivo))
            continue
        print('{}: anduvo'.format(nombre))
        # Y una copia con una columna tocada no puede pasar.
        encabezados, filas = planilla
        casos = [(', una columna nueva', (encabezados + ['Color'], [fila + [''] for fila in filas]), True),
                 (', un encabezado cambiado', (['Nombre'] + encabezados[1:], filas), True),
                 (', dos columnas al revés', (encabezados[1::-1] + encabezados[2:], filas), True),
                 (', una celda de menos', (encabezados, filas[:-1] + [filas[-1][:-1]]), True)]
        for columna in [x for x in ('Title', 'SKU', 'Tags') if x in encabezados]:
            (sacado,), resto = sin_columna(planilla, columna)
            casos.append((', sin la columna {}'.format(columna), (sacado, resto), columna in no_se_sacan))
        for detalle, probada, tiene_que_fallar in casos:
            motivo = columnas_tocadas(probada, original, no_se_sacan)
            if bool(motivo) == tiene_que_fallar:
                print('{}{}: anduvo'.format(nombre, detalle))
            else:
                fallas.append(nombre + detalle)
                print('{}{}: falló, {}'.format(nombre, detalle, motivo or 'no se notó el cambio'))
for pagina in ('woocommerce', 'shopify'):
    controlar_planillas(pagina)

def comentarios(texto):
    previo = re.split(r'^# publicacion\s', texto, maxsplit=1, flags=re.M)[0]
    return {k: v.strip() for k, v in re.findall(r'<!--\s*(ficha|fotos):\s*(.*?)\s*-->', previo)}

# Cómo llama esperado.md a los controles fijos, y cómo los llama controlar.py.
FIJOS = {'control_fijo_datos': 'dato_fuera_de_la_ficha', 'control_fijo_codigo_de_barras': 'codigo_de_barras',
         'control_fijo_codigo_propio': 'codigo_propio', 'control_fijo_foto_1': 'foto_1_real'}
SECCIONES = {'FRENADA': 'FRENOS', 'FALTA_UN_DATO_TUYO': 'FALTA', 'ERROR': 'ERRORES', 'AVISO': 'AVISOS'}

def leer_esperado(archivo):
    """Lee el esperado.md de una mala: sus datos, lo que tiene que marcar y lo que puede aparecer."""
    datos, marcas, seccion = {}, {'tiene_que_marcar': set(), 'puede_aparecer': set()}, ''
    for linea in archivo.read_text(encoding='utf-8-sig').split('\n'):
        if linea.startswith('## '):
            seccion = linea[3:].strip()
        if not linea.startswith('|'):
            continue
        celdas = [x.strip().strip('`') for x in linea.strip().strip('|').split('|')]
        if celdas[0] in ('dato', 'regla') or set(celdas[0]) <= set('-: '):
            continue
        if not seccion and len(celdas) > 1:
            datos[celdas[0]] = celdas[1]
        elif seccion in marcas:
            if len(celdas) < 3 or celdas[2] not in SECCIONES:
                raise ValueError('esperado.md: no se entiende la fila de {}.'.format(celdas[0]))
            marcas[seccion].add((SECCIONES[celdas[2]], FIJOS.get(celdas[0], celdas[0]), celdas[1]))
    if datos.get('publicacion') is None or datos.get('resultado_esperado') not in SECCIONES or not marcas['tiene_que_marcar']:
        raise ValueError('esperado.md: falta publicacion, resultado_esperado o la tabla tiene_que_marcar.')
    return datos, marcas

def comparar_mala(salida, codigo, datos, marcas):
    """Una mala está bien rechazada si el control marca todo lo que tenía que marcar."""
    if codigo != 1:
        raise ValueError('Tenía que ser rechazada.\n' + salida.rstrip())
    vistas, seccion = set(), ''
    for linea in salida.split('\n'):
        if linea in ('FRENOS', 'FALTA', 'ERRORES', 'AVISOS', 'PARA MIRAR A MANO'):
            seccion = linea
        marca = re.match(r'\[([^\]]+)\] ([^:]+):', linea)
        if marca:
            vistas.add((seccion, marca.group(1), marca.group(2)))
    # «variantes v3» también vale por «variantes».
    def coincide(pedida, vista):
        return pedida[:-1] == vista[:-1] and pedida[-1] in (vista[-1], vista[-1].split(' ')[0])
    faltan = [x for x in marcas['tiene_que_marcar'] if not any(coincide(x, v) for v in vistas)]
    esperado = datos['resultado_esperado']
    if esperado in ('FRENADA', 'FALTA_UN_DATO_TUYO') and 'Correct status: {}.'.format(esperado) not in salida:
        raise ValueError('El estado tenía que ser {}.\n{}'.format(esperado, salida.rstrip()))
    if faltan:
        raise ValueError('No marcó: {}.\n{}'.format('; '.join(' '.join(x) for x in sorted(faltan)), salida.rstrip()))
    previstas = [x[1:] for grupo in marcas.values() for x in grupo]
    return sorted({'{} en {}'.format(x[1], x[2]) for x in vistas
                   if x[0] in ('FRENOS', 'FALTA', 'ERRORES') and x[1] != 'estado' and not any(coincide(p, x[1:]) for p in previstas)})

def archivos(carpeta):
    return sorted(carpeta.rglob('*.md')) if carpeta.is_dir() else []

def buscar_ficha(publicacion, codigo):
    patron = re.compile(r'^# ficha ' + re.escape(codigo) + r'(?:\s|$)', re.M)
    def coincide(p):
        return bool(patron.search(p.read_text(encoding='utf-8-sig')))
    cercanas = [p for p in publicacion.parent.glob('*.md') if coincide(p)]
    if cercanas:
        return cercanas
    return [p for p in archivos(raiz / 'ejemplos/productos') if coincide(p)]

# Estos dos quedan sin la foto principal a propósito: la que hay no tiene el fondo blanco que pide Amazon (AM-65).
sin_portada = ('P05_amazon_mexico_mexico.md', 'P06_amazon_mexico_mexico.md')
def ejemplos(clase, carpeta):
    encontrados = 0
    for archivo in archivos(carpeta):
        relativo = str(archivo.relative_to(raiz))
        try:
            texto = archivo.read_text(encoding='utf-8-sig')
            titulo = re.search(r'^# publicacion (\S+)', texto, re.M)
            if not titulo:
                if archivo.name not in ('ficha.md', 'esperado.md', 'LEEME.md'):
                    print('{}: se salteó, no es una publicación'.format(relativo))
                continue
            encontrados += 1
            cuentas[clase] += 1
            if not re.fullmatch(r'P\d{2,}', titulo.group(1)):
                raise ValueError('El título no trae un código de producto válido.')
            datos = comentarios(texto)
            if clase == 'malas':
                datos, marcas = leer_esperado(archivo.parent / 'esperado.md')
                if datos['publicacion'] != archivo.name:
                    raise ValueError('esperado.md habla de otra publicación: {}.'.format(datos['publicacion']))
                if datos.get('carpeta_de_fotos', 'no_tiene') != 'no_tiene':
                    datos['fotos'] = datos['carpeta_de_fotos']
            if 'ficha' in datos:
                ficha_ejemplo = archivo.parent / datos['ficha']
            else:
                opciones = buscar_ficha(archivo, titulo.group(1))
                if len(opciones) != 1:
                    raise ValueError('Hay {} fichas posibles. Podés indicar una con el comentario ficha.'.format(len(opciones)))
                ficha_ejemplo = opciones[0]
            fotos = archivo.parent / datos['fotos'] if 'fotos' in datos else ficha_ejemplo.parent / 'fotos'
            args = [archivo, ficha_ejemplo]
            if 'fotos' in datos or fotos.is_dir():
                args += ['--fotos', fotos]
            falta_la_portada = clase == 'buenas' and archivo.name in sin_portada
            resultado = ejecutar(args + (['--estricto'] if clase == 'buenas' and not falta_la_portada else []))
            if clase == 'malas':
                de_mas = comparar_mala(resultado.stdout, resultado.returncode, datos, marcas)
                print('{}: rechazada como se esperaba{}'.format(relativo, '. Además marcó: ' + ', '.join(de_mas) if de_mas else ''))
                continue
            if resultado.returncode:
                raise ValueError(resultado.stdout.rstrip())
            if falta_la_portada and 'Correct status: FALTA_UN_DATO_TUYO.' not in resultado.stdout:
                raise ValueError('Tenía que quedar en FALTA_UN_DATO_TUYO, por la foto principal.\n' + resultado.stdout.rstrip())
            print('{}: anduvo'.format(relativo))
        except (OSError, UnicodeError, ValueError) as exc:
            fallas.append(relativo)
            motivo = 'Falta el archivo {}.'.format(Path(exc.filename).name) if isinstance(exc, FileNotFoundError) else exc
            print('{}: falló\n{}'.format(relativo, motivo))
    if not encontrados:
        omitidas.append('las publicaciones {} ({}/)'.format(clase, carpeta.relative_to(raiz)))
        print('No hay publicaciones {} en {}/: esa parte no se probó.'.format(clase, carpeta.relative_to(raiz)))

ejemplos('buenas', raiz / 'ejemplos/salidas')
ejemplos('malas', raiz / 'ejemplos/malas')

# Las descargas livianas (para_tu_ia/liviano_*.md) repiten la tabla de su página sin algunas columnas:
# acá se mira que no falte ni sobre una regla y que lo que quedó diga lo mismo que la tabla original.
TOPE_LIVIANO, META_LIVIANO = 60000, 45000   # bytes
TOPE_ES_FALLA = False   # Con la guía corta puesta, va True: pasarse del tope pasa a ser una falla.
sys.path.insert(0, str(control.parent))
import controlar
LEIDO = re.compile(r'\. (?:Read|Noted) on (\S+)$')
RIGE = re.compile(r'\. In force from (\S+)$')

def reglas_originales(pagina):
    texto = (raiz / 'skills/publicadabra/paginas' / (pagina + '.md')).read_text(encoding='utf-8')
    paises = re.search(r'(?m)^- paises: *(.+)$', texto).group(1).replace(' ', '').split(',')
    reglas = [dict(zip(cabecera, valores)) for _, cabecera, filas in controlar.tablas(texto)
              if cabecera == controlar.COLUMNAS for _, valores in filas]
    return paises, reglas

def mirar_liviano(texto, reglas, afuera):
    """Qué tiene mal un liviano contra las reglas que le tocan y las de otro país. Si está bien, nada."""
    if not texto.endswith('\n=== FIN ===\n'):
        return 'no termina en === FIN ==='
    compactas = [(cabecera, filas) for _, cabecera, filas in controlar.tablas(texto)
                 if cabecera[:2] == ['id', 'campo'] and 'valor' in cabecera]
    if len(compactas) != 1:
        return 'tiene {} tablas de reglas'.format(len(compactas))
    cabecera, filas = compactas[0]
    for columna in ('id', 'campo', 'tipo', 'valor', 'exigencia', 'alcance', 'regla', 'nivel'):
        if columna not in cabecera:
            return 'le falta la columna {}'.format(columna)
    if any(len(valores) != len(cabecera) for _, valores in filas):
        return 'una fila no tiene una celda por columna'
    vistas = [dict(zip(cabecera, valores)) for _, valores in filas]
    pedidas, puestas = [x['id'] for x in reglas], [x['id'] for x in vistas]
    if pedidas != puestas:
        return 'no son las reglas de la página: faltan {}, sobran {}'.format(
            ', '.join(x for x in pedidas if x not in puestas) or 'ninguna',
            ', '.join(x for x in puestas if x not in pedidas) or 'ninguna (o están en otro orden, o repetidas)')
    if 'pais' not in cabecera and len({x['pais'] for x in reglas}) > 1 and 'These are the rules noted for ' not in texto:
        return 'no dice en qué país vale cada regla'
    general = re.search(r'(?m)^These are .* They were reviewed on (\d+-\w+-\d+).*$', texto)
    if not general:
        return 'no dice cuándo se revisaron las reglas'
    # Los dos avisos de arriba de la tabla: con el número justo, y solo cuando hay algo que avisar.
    for aviso, cuantas in (('Unconfirmed', sum(x['nivel'] == 'sin_confirmar' for x in reglas)),
                           ('Left out', sum(x['nivel'] == 'oficial' for x in afuera))):
        justo = '{} of {}'.format(cuantas, len(reglas)) if aviso == 'Unconfirmed' else str(cuantas)
        if re.findall(r'\*\*' + aviso + r': ([^*]*)\.\*\*', general.group(0)) != ([justo] if cuantas else []):
            return 'el aviso «{}» no dice {}'.format(aviso, justo)
    fuentes = dict(re.findall(r'(?m)^- (F\d+): (.+)$', texto))
    for original, vista in zip(reglas, vistas):
        vista = dict(vista, leido=general.group(1), rige_desde='')
        if 'fuente' in vista:
            vista['fuente'] = fuentes.get(vista['fuente'], vista['fuente'])
        for clave, patron in (('leido', LEIDO), ('rige_desde', RIGE)):
            hallado = patron.search(vista['regla'])
            if hallado:
                vista[clave] = hallado.group(1)
                vista['regla'] = vista['regla'][:hallado.start()]
        for columna in vista:
            if vista[columna] != original[columna]:
                return '{}: {} dice «{}» y en la página dice «{}»'.format(
                    original['id'], columna, vista[columna], original[columna])
    return ''

def controlar_livianos():
    carpeta, esperados = raiz / 'para_tu_ia', []
    for pagina in sorted(p.stem for p in (raiz / 'skills/publicadabra/paginas').glob('*.md')):
        paises, reglas = reglas_originales(pagina)
        por_pais = [(x, carpeta / 'liviano_{}_{}.md'.format(pagina, x)) for x in paises]
        # Va uno por página o uno por cada país de esa página. Lo decide build.sh.
        if any(archivo.is_file() for _, archivo in por_pais):
            esperados += [(archivo, reglas, [r for r in reglas if r['pais'] == 'todos' or pais in r['pais'].replace(' ', '').split(',')])
                          for pais, archivo in por_pais]
        else:
            esperados.append((carpeta / 'liviano_{}.md'.format(pagina), reglas, reglas))
    for archivo in sorted(set(carpeta.glob('liviano_*')) - {x for x, _, _ in esperados}):
        fallas.append(archivo.name)
        print('Liviano {}: falló, no es de ninguna página'.format(archivo.name))
    for archivo, originales, reglas in esperados:
        nombre = 'Liviano {}'.format(archivo.name)
        if not archivo.is_file():
            fallas.append(nombre)
            print('{}: falló, no está. Corré antes: bash tools/build.sh'.format(nombre))
            continue
        # read_bytes: así no se tapa un cambio en los renglones, y el tamaño es el del archivo.
        crudo = archivo.read_bytes()
        texto, medida = crudo.decode('utf-8'), len(crudo)
        afuera = [r for r in originales if r not in reglas]
        motivo = mirar_liviano(texto, reglas, afuera)
        if not motivo and TOPE_ES_FALLA and medida > TOPE_LIVIANO:
            motivo = 'pesa {} bytes y el tope es {}'.format(medida, TOPE_LIVIANO)
        if motivo:
            fallas.append(nombre)
            print('{}: falló, {}'.format(nombre, motivo))
            continue
        aviso = ''
        if medida > TOPE_LIVIANO:
            aviso = '. AVISO: pasa el tope de {} por {}'.format(TOPE_LIVIANO, medida - TOPE_LIVIANO)
        elif medida > META_LIVIANO:
            aviso = '. AVISO: entra en el tope, pero pasa la meta de {} por {}'.format(META_LIVIANO, medida - META_LIVIANO)
        print('{}: anduvo, {} reglas, {} bytes{}'.format(nombre, len(reglas), medida, aviso))
        # Y una copia con algo tocado no puede pasar.
        fila = re.search(r'(?m)^\| {} \|.*\n'.format(re.escape(reglas[0]['id'])), texto).group(0)
        otra = lambda n, valor: '|'.join(valor if i == n else x for i, x in enumerate(re.split(r'(?<!\\)\|', fila)))
        columnas = next(c for _, c, _ in controlar.tablas(texto) if c[:2] == ['id', 'campo'] and 'valor' in c)
        tocadas = [('cortado', texto[:-len('=== FIN ===\n')]), ('sin una regla', texto.replace(fila, '', 1)),
                   ('con una regla repetida', texto.replace(fila, fila * 2, 1))]
        tocadas += [('con otro dato en ' + c, texto.replace(fila, otra(columnas.index(c) + 1, ' otro '), 1))
                    for c in ('id', 'valor', 'exigencia', 'regla', 'nivel')]
        for aviso in re.findall(r'\*\*(?:Unconfirmed|Left out): [^*]*\.\*\*', texto):
            tocadas += [('sin el aviso ' + aviso, texto.replace(aviso, '')),
                        ('con otro número en ' + aviso, texto.replace(aviso, aviso.replace(': ', ': 9')))]
        sin_notar = [detalle for detalle, copia in tocadas if not mirar_liviano(copia, reglas, afuera)]
        if sin_notar:
            fallas.append(nombre + ', copias tocadas')
            print('{}, copias tocadas: falló, no se notó: {}'.format(nombre, '; '.join(sin_notar)))
        else:
            print('{}, copias tocadas: anduvo, se notaron las {}'.format(nombre, len(tocadas)))
controlar_livianos()

# Las demás descargas llevan cada página con la misma tabla compacta, más el link de cada regla.
def controlar_descargas():
    paginas = sorted(p.stem for p in (raiz / 'skills/publicadabra/paginas').glob('*.md'))
    for archivo in sorted((raiz / 'para_tu_ia').glob('*.md')):
        if archivo.name.startswith('liviano_'):
            continue
        texto, malas, cuantas = archivo.read_text(encoding='utf-8'), [], 0
        pais = archivo.stem if archivo.stem in ('argentina', 'mexico') else ''
        for pagina in paginas:
            paises, reglas = reglas_originales(pagina)
            toca = archivo.stem == 'solo_' + pagina or archivo.stem == 'completo' or pais in paises
            partes = re.findall(r'(?ms)^# === ARCHIVO: paginas/{}\.md ===\n(.*?)(?=^# === ARCHIVO: |^=== FIN ===)'.format(pagina), texto)
            if len(partes) != int(toca):
                malas.append('{} está {} veces'.format(pagina, len(partes)))
            if not toca or not partes:
                continue
            van = [r for r in reglas if not pais or r['pais'] == 'todos' or pais in r['pais'].replace(' ', '').split(',')]
            parte, afuera = partes[0] + '\n=== FIN ===\n', [r for r in reglas if r not in van]
            motivo = mirar_liviano(parte, van, afuera)
            if not motivo and 'There are {}. The last one is `{}`'.format(len(van), van[-1]['id']) not in parte:
                motivo = 'no dice bien cuántas reglas son o cuál es la última'
            # Con un link cambiado o una regla de menos tiene que saltar.
            fila = re.search(r'(?m)^\| {} \|.*\n'.format(re.escape(van[0]['id'])), parte)
            if not motivo and (not mirar_liviano(parte.replace('- F1: ', '- F1: otro ', 1), van, afuera)
                               or not mirar_liviano(parte.replace(fila.group(0), '', 1), van, afuera)):
                motivo = 'una copia tocada no se notó'
            if motivo:
                malas.append('{}: {}'.format(pagina, motivo))
            cuantas += len(van)
        if malas:
            fallas.append(archivo.name)
        print('Descarga {}: {}'.format(archivo.name, 'falló, ' + '; '.join(malas) if malas else 'anduvo, {} reglas con su link'.format(cuantas)))
controlar_descargas()
conteo = '{} buenas, {} malas'.format(cuentas['buenas'], cuentas['malas'])
if fallas:
    print('FALLÓ: {}. Publicaciones probadas: {}.'.format(', '.join(fallas), conteo))
    sys.exit(1)
if omitidas:
    print('TODO BIEN EN LO QUE SE PUDO PROBAR. No se probó: {}. Publicaciones probadas: {}.'.format(', '.join(omitidas), conteo))
else:
    print('TODO BIEN. Publicaciones probadas: {}.'.format(conteo))
PY
