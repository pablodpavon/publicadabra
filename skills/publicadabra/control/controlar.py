#!/usr/bin/env python3
import argparse
import csv
import io
import re
import sys
import unicodedata
from collections import Counter
from datetime import date, timedelta
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

sys.dont_write_bytecode = True

BASE_PREDETERMINADA = Path(__file__).resolve().parent.parent
COLUMNAS = ['id', 'campo', 'tipo', 'valor', 'exigencia', 'pais', 'alcance',
            'regla', 'nivel', 'rotulo', 'fuente', 'leido', 'rige_desde']
MESES = ['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sep', 'oct', 'nov', 'dic']
PAISES = {'argentina', 'mexico', 'chile', 'colombia', 'peru', 'uruguay'}
CONDICIONES = {'tiene_variantes', 'con_codigo_de_barras', 'sin_codigo_de_barras',
               'lo_fabrico', 'lo_revendo', 'para_jugar', 'para_jugar_menor_de_14',
               'a_pedido', 'va_a_google', 'foto_hecha_con_ia', 'foto_retocada_con_ia',
               'persona_creada_con_ia', 'texto_hecho_con_ia', 'se_pega', 'se_importa'}
CLASES = {'link', 'telefono', 'mail', 'html', 'emoji', 'mayusculas', 'repetida_3'}
FORMATOS = {'numero', 'entero', 'numero_kg', 'entero_g', 'numero_cm', 'entero_cm',
            'numero_y_moneda', 'sin_tildes_ni_espacios'}
NUMERICOS = {'max_caracteres', 'min_caracteres', 'max_palabras', 'min_palabras',
             'max_bytes', 'min_bytes', 'max_caracteres_total', 'max_cantidad',
             'min_cantidad', 'foto_min_lado_largo_px', 'foto_max_lado_largo_px',
             'foto_min_lado_corto_px', 'foto_max_megapixeles', 'foto_max_mb'}
TIPOS = NUMERICOS | {'completar', 'texto_prohibido', 'palabra_con_prueba',
                    'lista_de_valores', 'formato_de_dato', 'foto_min_px', 'foto_max_px',
                    'foto_formatos', 'foto_proporcion', 'aviso_ia', 'freno', 'a_mano'}


CONECTORES = set('a ante bajo con contra de desde durante en entre hacia hasta para por segun sin sobre tras un una unos unas el la los las y e o u ni que del al the an and or but of to in on at for from with by as is are'.split())
# El plazo lo fija formato_de_reglas.md, punto 5.
DIAS_LECTURA_VIEJA = 60


def leer_texto(archivo):
    texto = Path(archivo).read_bytes().decode('utf-8-sig')
    return texto.replace('\r\n', '\n').replace('\r', '\n')


def lineas_visibles(texto):
    signo = None
    largo = 0
    for numero, linea in enumerate(texto.split('\n'), 1):
        cerca = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', linea)
        if signo:
            if cerca and cerca.group(1)[0] == signo and len(cerca.group(1)) >= largo and not cerca.group(2).strip():
                signo = None
            continue
        if cerca:
            signo, largo = cerca.group(1)[0], len(cerca.group(1))
            continue
        yield numero, linea


def cerca_abierta(texto):
    """Línea de una cerca que nunca se cierra, o None. Se tragaría todo lo que sigue."""
    signo, largo, inicio = None, 0, None
    for numero, linea in enumerate(texto.split('\n'), 1):
        cerca = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', linea)
        if not cerca:
            continue
        if not signo:
            signo, largo, inicio = cerca.group(1)[0], len(cerca.group(1)), numero
        elif cerca.group(1)[0] == signo and len(cerca.group(1)) >= largo and not cerca.group(2).strip():
            signo = None
    return inicio if signo else None


def celdas(linea):
    linea = linea.strip()
    if linea.startswith('|'):
        linea = linea[1:]
    if linea.endswith('|') and not re.search(r'(?<!\\)(?:\\\\)*\\\|$', linea):
        linea = linea[:-1]
    partes = re.split(r'(?<!\\)((?:\\\\)*)\|', linea)
    resultado = []
    for i in range(0, len(partes), 2):
        valor = partes[i] + (partes[i + 1] if i + 1 < len(partes) else '')
        resultado.append(valor.replace(r'\|', '|').strip())
    return resultado


def tablas(texto):
    lineas = list(lineas_visibles(texto))
    i = 0
    while i + 1 < len(lineas):
        numero, linea = lineas[i]
        siguiente, separador = lineas[i + 1]
        cabecera = celdas(linea)
        separada = celdas(separador)
        if ('|' not in linea or siguiente != numero + 1 or len(cabecera) != len(separada)
                or not all(re.fullmatch(r':?-{3,}:?', x) for x in separada)):
            i += 1
            continue
        filas = []
        i += 2
        anterior = siguiente
        while i < len(lineas) and lineas[i][0] == anterior + 1 and '|' in lineas[i][1]:
            n, fila = lineas[i]
            filas.append((n, celdas(fila)))
            anterior = n
            i += 1
        yield numero, cabecera, filas


def seccion(texto, numero):
    lineas = list(lineas_visibles(texto))
    activa = False
    resultado = []
    for _, linea in lineas:
        if re.match(r'^##\s+', linea):
            if activa:
                break
            activa = bool(re.match(r'^##\s+' + str(numero) + r'\.\s', linea))
        if activa:
            resultado.append(linea)
    return '\n'.join(resultado)


def parsear_fecha(texto):
    m = re.fullmatch(r'(\d{2})-([a-z]{3})-(\d{4})', texto)
    if not m or m.group(2) not in MESES:
        raise ValueError('Use a date like 24-dic-2026')
    return date(int(m.group(3)), MESES.index(m.group(2)) + 1, int(m.group(1)))


def lista(texto):
    patron = r'\s*`([^`]+)`\s*(?:,\s*`([^`]+)`\s*)*'
    if not re.fullmatch(patron, texto):
        return None
    return re.findall(r'`([^`]+)`', texto)


def cargar_reglas(base):
    base = Path(base)
    filas, paginas, avisos, errores = [], {}, [], []
    if not base.is_dir():
        return filas, paginas, avisos, ["The folder {} doesn't exist.".format(base)]
    for carpeta in ('paginas', 'temas'):
        directorio = base / carpeta
        if not directorio.exists():
            avisos.append("There's no folder {}.".format(carpeta))
            continue
        if not directorio.is_dir():
            errores.append("Can't read {}: it isn't a folder.".format(carpeta))
            continue
        archivos = sorted(directorio.glob('*.md'))
        if not archivos:
            avisos.append('There are no files in {}.'.format(carpeta))
        for archivo in archivos:
            try:
                texto = leer_texto(archivo)
            except (OSError, UnicodeError) as exc:
                errores.append("Can't read {}/{}: {}.".format(carpeta, archivo.name, exc.strerror if isinstance(exc, OSError) else 'invalid UTF-8'))
                continue
            datos = {'archivo': archivo, 'tipo': carpeta, 'campos': set(), 'columnas': {}, 'lineas': {}}
            if carpeta == 'paginas':
                datos['titulo'] = next((l[2:].strip() for _, l in lineas_visibles(texto) if l.startswith('# ')), archivo.stem)
                dentro = False
                for n, linea in lineas_visibles(texto):
                    if re.match(r'^##\s+', linea):
                        dentro = bool(re.match(r'^##\s+1\.\s', linea))
                    m = re.match(r'^\s*-\s*(prefijo|paises|canales)\s*:\s*(.*?)\s*$', linea)
                    if dentro and m:
                        datos[m.group(1)] = m.group(2).strip('`')
                        datos['lineas'][m.group(1)] = n
                for _, encabezado, contenido in tablas(seccion(texto, 5)):
                    if 'campo' in encabezado:
                        pos = encabezado.index('campo')
                        for _, celdas_fila in contenido:
                            if pos < len(celdas_fila):
                                campo = celdas_fila[pos].strip('`')
                                datos['campos'].add(campo)
                                en_planilla = dict(zip(encabezado, celdas_fila)).get('en_la_planilla', '')
                                nombres = {x.strip().strip('`').casefold() for x in en_planilla.split(',')} - {'', 'sin_confirmar', 'no_tiene'}
                                datos['columnas'].setdefault(campo, set()).update(nombres)
            paginas[(carpeta, archivo.stem)] = datos
            abierta = cerca_abierta(texto)
            if abierta:
                errores.append("{}:{}: this code block isn't closed; what follows can't be read.".format(Path(carpeta) / archivo.name, abierta))
            leidas = set()
            for n, encabezado, contenido in tablas(texto):
                if encabezado[:2] != COLUMNAS[:2]:
                    continue
                if encabezado != COLUMNAS:
                    errores.append('{}:{}: wrong rule header; the 13 columns are expected in order.'.format(Path(carpeta) / archivo.name, n))
                    continue
                for linea, valores in contenido:
                    leidas.add(linea)
                    if len(valores) != len(COLUMNAS):
                        errores.append('{}:{}: the row has {} columns; 13 are expected.'.format(Path(carpeta) / archivo.name, linea, len(valores)))
                        continue
                    fila = dict(zip(COLUMNAS, valores))
                    fila.update(archivo=archivo, linea=linea, carpeta=carpeta, nombre=archivo.stem)
                    filas.append(fila)
            # Una fila separada de su tabla por un renglón vacío se perdería sin aviso.
            for n, linea in lineas_visibles(texto):
                if n in leidas or not linea.strip().startswith('|'):
                    continue
                valores = celdas(linea)
                if len(valores) >= len(COLUMNAS) - 1 and re.fullmatch(r'[A-Z]{2}-[0-9]+', valores[0]):
                    errores.append('{}:{}: {}: the row is outside the rule table.'.format(Path(carpeta) / archivo.name, n, valores[0]))
    return filas, paginas, avisos, errores


def claves_tabla(texto, numero):
    claves = set()
    # No se mira el encabezado: las plantillas se traducen, las claves no.
    for _, _, filas in tablas(seccion(texto, numero)):
        for _, celdas_fila in filas:
            if celdas_fila:
                claves.update(re.findall(r'`([a-z][a-z0-9_]*)`', celdas_fila[0]))
    return claves


def cargar_especificacion(base):
    carpeta = Path(base) / 'plantillas'
    if not carpeta.exists():
        carpeta = BASE_PREDETERMINADA / 'plantillas'
    formato = leer_texto(carpeta / 'formato_de_reglas.md')
    publicacion = leer_texto(carpeta / 'publicacion.md')
    ficha = leer_texto(carpeta / 'ficha_producto.md')
    prefijos = {}
    for _, _, filas in tablas(seccion(formato, 2)):
        for _, valores in filas:
            for i in range(0, len(valores) - 1, 2):
                if re.fullmatch(r'`(?:paginas|temas)/[a-z0-9_]+\.md`', valores[i]):
                    prefijos[valores[i].strip('`')] = valores[i + 1].strip('`')
    campos = claves_tabla(publicacion, 4)
    datos = claves_tabla(ficha, 2) | claves_tabla(ficha, 3)
    if not prefijos or not campos or not datos:
        raise ValueError('Tables the program needs are missing from the templates')
    return prefijos, campos, datos


def dato_valido(dato, datos):
    return dato in datos or bool(re.fullmatch(r'otro_[a-z0-9_]+', dato))


def campo_valido(campo, campos):
    if campo in campos:
        return True
    m = re.fullmatch(r'(vineta|foto|texto_alternativo)_([1-9][0-9]*)', campo)
    return bool(m and (m.group(1) in campos or m.group(1) + '_1' in campos))


def campo_propio(campo, campos_de_la_pagina):
    return campo in campos_de_la_pagina or re.sub(r'_[1-9][0-9]*$', '', campo) in campos_de_la_pagina


def revisar_valor(tipo, valor, datos):
    if tipo in NUMERICOS:
        if not re.fullmatch(r'<?[0-9]+(?:\.[0-9]+)?', valor):
            return 'a number with an optional decimal point and an optional <'
        if valor.startswith('<') and Decimal(valor[1:]) <= 0:
            return 'a less-than limit with a number above zero'
    elif tipo == 'completar':
        if valor != 'si':
            return 'si'
    elif tipo in ('texto_prohibido', 'lista_de_valores', 'foto_formatos'):
        elementos = lista(valor)
        if not elementos:
            return 'items between backticks, separated by commas'
        if tipo == 'texto_prohibido' and any(x.startswith('clase:') and x[6:] not in CLASES for x in elementos):
            return 'a known class of prohibited text'
        if tipo == 'foto_formatos' and any(x != x.lower() for x in elementos):
            return 'lowercase formats between backticks'
    elif tipo == 'palabra_con_prueba':
        m = re.fullmatch(r'(.+?)\s+pide\s+([a-z][a-z0-9_]*)', valor)
        if not m or not lista(m.group(1)) or not dato_valido(m.group(2), datos):
            return 'a list between backticks, pide, and a known sheet fact'
    elif tipo == 'formato_de_dato':
        if valor not in FORMATOS and not re.fullmatch(r'digitos:[1-9][0-9]*(?:,[1-9][0-9]*)*', valor):
            return 'a known format, or digitos: followed by positive lengths separated by commas'
    elif tipo in ('foto_min_px', 'foto_max_px', 'foto_proporcion'):
        separador = ':' if tipo == 'foto_proporcion' else 'x'
        if not re.fullmatch(r'[1-9][0-9]*' + separador + r'[1-9][0-9]*', valor):
            return 'two positive numbers separated by {}'.format(separador)
    elif tipo == 'aviso_ia':
        if not re.fullmatch(r'(?:archivo|campo|pantalla):\S(?:.*\S)?', valor):
            return 'archivo:, campo:, or pantalla: followed by what is disclosed'
    elif tipo == 'freno':
        m = re.fullmatch(r'(falta|contiene\s+.+?)(?:\s+salvo\s+([a-z][a-z0-9_]*))?', valor)
        if not m or (m.group(1) != 'falta' and not lista(m.group(1)[len('contiene '):])) or (m.group(2) and not dato_valido(m.group(2), datos)):
            return 'falta, or contiene and a list; salvo can name a known sheet fact'
    elif tipo == 'a_mano' and not valor.strip():
        return 'a short phrase'
    return None


def revisar_alcance(valor, canales):
    partes = valor.split(' + ')
    for parte in partes:
        if parte in ('todos', 'segun_la_categoria'):
            continue
        if parte.startswith('categoria:') and all(x.strip() for x in parte[10:].split(';')):
            continue
        if parte.startswith('cuando:'):
            condicion = parte[7:]
            if condicion in CONDICIONES or (condicion.startswith('canal_') and condicion[6:] in canales and condicion[6:] != 'no_tiene'):
                continue
        return False
    return bool(partes)


def juntar_fallas_reglas(base, hoy, filas, paginas, validar_fecha_leido=True):
    prefijos, campos, datos = cargar_especificacion(base)
    fallas = []
    claves_programa = set().union(*OBLIGATORIOS.values())
    if claves_programa != datos:
        fallas.append("The sheet's keys don't match the program. Only in the template: {}; only in the program: {}.".format(', '.join(sorted(datos - claves_programa)) or 'ninguna', ', '.join(sorted(claves_programa - datos)) or 'ninguna'))
    def mostrar_archivo(archivo):
        try:
            return str(Path(archivo).relative_to(base))
        except ValueError:
            return str(Path(archivo).name)
    def informar(archivo, linea, identificador, columna, problema, esperado):
        fallas.append('{}:{}: {}: {}: {}; expected {}.'.format(mostrar_archivo(archivo), linea, identificador or '(no id)', columna, problema, esperado))
    for (_, nombre), pagina in paginas.items():
        if pagina['tipo'] != 'paginas':
            continue
        archivo = pagina['archivo']
        esperado = prefijos.get('paginas/{}.md'.format(nombre))
        for clave in ('prefijo', 'paises', 'canales'):
            valor = pagina.get(clave, '')
            valido = bool(valor)
            if clave == 'prefijo':
                valido = valido and esperado is not None and valor == esperado
                espera = esperado or 'a file with a prefix in the table'
            elif clave == 'paises':
                partes = [x.strip() for x in valor.split(',')]
                valido = valido and all(x in PAISES for x in partes) and len(set(partes)) == len(partes)
                espera = 'known countries separated by commas'
            else:
                partes = [x.strip() for x in valor.split(',')]
                valido = valido and all(re.fullmatch(r'[a-z][a-z0-9_]*', x) for x in partes) and len(set(partes)) == len(partes) and ('no_tiene' not in partes or len(partes) == 1)
                espera = 'channel keys without accents or spaces, or no_tiene'
            if not valido:
                informar(archivo, pagina['lineas'].get(clave, 1), '', clave, 'invalid or missing value', espera)
    vistos = {}
    for fila in filas:
        archivo, linea, ident = fila['archivo'], fila['linea'], fila['id']
        def error(columna, problema, esperado):
            informar(archivo, linea, ident, columna, problema, esperado)
        for columna in COLUMNAS[:-1]:
            if not fila[columna]:
                error(columna, 'is empty', 'a value')
        prefijo = prefijos.get('{}/{}.md'.format(fila['carpeta'], fila['nombre']))
        if not prefijo or not re.fullmatch(re.escape(prefijo) + r'-[0-9]{2,}', ident):
            error('id', 'wrong prefix or number', '{}- and two or more digits'.format(prefijo or 'a prefix from the table'))
        if ident in vistos:
            error('id', 'is repeated', 'a unique id')
        vistos[ident] = (archivo, linea)
        pagina = paginas[(fila['carpeta'], fila['nombre'])]
        tipo, valor = fila['tipo'], fila['valor']
        if tipo == 'freno':
            valido = dato_valido(fila['campo'], datos)
        else:
            valido = campo_valido(fila['campo'], campos) or campo_propio(fila['campo'], pagina['campos'])
            if not valido and fila['carpeta'] == 'temas' and tipo == 'a_mano':
                # Un tema habla de la licencia o de la marca, que son datos de la ficha.
                valido = dato_valido(fila['campo'], datos)
        if not valido:
            error('campo', 'unknown key', 'a sheet fact' if tipo == 'freno' else 'a listing or platform field')
        if tipo not in TIPOS:
            error('tipo', 'unknown type', 'a type from the closed list')
        elif fila['nivel'] != 'no_publicado':
            esperado = revisar_valor(tipo, valor, datos)
            if esperado:
                error('valor', 'wrong format', esperado)
        elif valor != 'no_publicado':
            error('valor', "doesn't match the level", 'no_publicado')
        paises = [x.strip() for x in fila['pais'].split(',')]
        if not (paises == ['todos'] or (all(x in PAISES for x in paises) and len(set(paises)) == len(paises))):
            error('pais', 'wrong countries', 'todos, or known countries separated by commas')
        canales = [x.strip() for x in pagina.get('canales', '').split(',')]
        if not revisar_alcance(fila['alcance'], canales):
            error('alcance', 'wrong scope', 'a known scope and conditions joined with +')
        niveles = {'oficial', 'de_terceros', 'sin_confirmar', 'criterio_nuestro', 'no_publicado'}
        rotulos = {'confirmada_en_la_fuente', 'sin_confirmar', 'la_abre_una_persona', 'no_corresponde'}
        if fila['nivel'] not in niveles:
            error('nivel', 'unknown level', 'a level from the closed list')
        if fila['rotulo'] not in rotulos:
            error('rotulo', 'unknown label', 'a label from the closed list')
        if fila['exigencia'] not in {'obligatoria', 'recomendada', 'no_corresponde'}:
            error('exigencia', 'unknown requirement level', 'obligatoria, recomendada, or no_corresponde')
        link = bool(re.fullmatch(r'\[[^\[\]\n]+\]\(https://[^\s()]+(?:\([^\s()]*\)[^\s()]*)*\)', fila['fuente']))
        if not link and fila['fuente'] != 'no_hay':
            error('fuente', 'wrong source', 'a single https link, or no_hay when it applies')
        combinaciones = {
            'oficial': ({'confirmada_en_la_fuente', 'la_abre_una_persona'}, {'obligatoria', 'recomendada'}, False),
            'de_terceros': ({'confirmada_en_la_fuente', 'sin_confirmar'}, {'obligatoria', 'recomendada'}, False),
            'sin_confirmar': ({'sin_confirmar', 'la_abre_una_persona'}, {'obligatoria', 'recomendada'}, False),
            'criterio_nuestro': ({'no_corresponde'}, {'recomendada'} | ({'obligatoria'} if tipo == 'completar' else set()), True),
            'no_publicado': ({'confirmada_en_la_fuente', 'sin_confirmar', 'la_abre_una_persona'}, {'no_corresponde'}, True)}
        if fila['nivel'] in combinaciones:
            rs, es, acepta_no_hay = combinaciones[fila['nivel']]
            if fila['rotulo'] not in rs:
                error('rotulo', "doesn't fit the level", ', '.join(sorted(rs)))
            if fila['exigencia'] not in es:
                error('exigencia', "doesn't fit the level and type", ', '.join(sorted(es)))
            if fila['fuente'] == 'no_hay' and not acepta_no_hay:
                error('fuente', 'the link for this level is missing', 'an https link')
        for columna in ('leido', 'rige_desde'):
            if columna == 'rige_desde' and not fila[columna]:
                continue
            try:
                fecha = parsear_fecha(fila[columna])
                if columna == 'leido' and validar_fecha_leido and fecha > hoy + timedelta(days=1):
                    error(columna, 'the date is in the future', 'a date no later than tomorrow')
            except ValueError:
                error(columna, 'wrong date', 'a date that exists, like 24-dic-2026')
    pares = [('min_caracteres', 'max_caracteres'), ('min_palabras', 'max_palabras'),
             ('min_bytes', 'max_bytes'), ('min_cantidad', 'max_cantidad'),
             ('foto_min_lado_largo_px', 'foto_max_lado_largo_px'),
             ('foto_min_px', 'foto_max_px')]
    for minimo, maximo in pares:
        menores = [f for f in filas if f['tipo'] == minimo and f['nivel'] != 'no_publicado']
        mayores = [f for f in filas if f['tipo'] == maximo and f['nivel'] != 'no_publicado']
        for menor in menores:
            for mayor in mayores:
                claves = ('archivo', 'campo', 'pais', 'alcance', 'exigencia', 'nivel', 'rige_desde')
                if any(menor[k] != mayor[k] for k in claves):
                    continue
                a, b = menor['valor'], mayor['valor']
                imposible = False
                if minimo == 'foto_min_px':
                    if re.fullmatch(r'[1-9][0-9]*x[1-9][0-9]*', a) and re.fullmatch(r'[1-9][0-9]*x[1-9][0-9]*', b):
                        imposible = any(int(x) > int(y) for x, y in zip(a.split('x'), b.split('x')))
                elif re.fullmatch(r'[0-9]+(?:\.[0-9]+)?', a) and re.fullmatch(r'<?[0-9]+(?:\.[0-9]+)?', b):
                    limite = Decimal(b.lstrip('<'))
                    imposible = Decimal(a) > limite or (b.startswith('<') and Decimal(a) == limite)
                if imposible:
                    informar(mayor['archivo'], mayor['linea'], mayor['id'], 'valor',
                             'impossible range with {}'.format(menor['id']), 'a maximum compatible with the minimum')
    return fallas


def revisar_reglas(base, hoy):
    filas, paginas, avisos, errores = cargar_reglas(base)
    try:
        fallas = juntar_fallas_reglas(base, hoy, filas, paginas)
    except (OSError, UnicodeError, ValueError) as exc:
        print("The templates couldn't be read: {}.".format(exc))
        return 2
    for aviso in avisos:
        print(aviso)
    for error in errores:
        print(error)
    for fallo in fallas:
        print(fallo)
    archivos = Counter(str(f['archivo']) for f in filas)
    niveles = Counter(f['nivel'] for f in filas)
    print('Rules by file:')
    for pagina in paginas.values():
        try:
            nombre = str(Path(pagina['archivo']).relative_to(base))
        except ValueError:
            nombre = str(Path(pagina['archivo']).name)
        print('{}: {}'.format(nombre, archivos[str(pagina['archivo'])]))
    print('Rules by level:')
    for nivel, cantidad in sorted(niveles.items()):
        print('{}: {}'.format(nivel, cantidad))
    print('Total: {} rules; {} failures.'.format(len(filas), len(fallas) + len(errores)))
    if errores:
        return 2
    return 1 if fallas else 0


def normalizar_conteo(texto):
    texto = texto.replace('\r\n', '\n').replace('\r', '\n')
    if texto.endswith('\n'):
        texto = texto[:-1]
    return unicodedata.normalize('NFC', texto)


def contar_caracteres(texto):
    texto = normalizar_conteo(texto)
    total, i = 0, 0
    while i < len(texto):
        letra = ord(texto[i])
        i += 1
        total += 1
        if 0x1f1e6 <= letra <= 0x1f1ff and i < len(texto) and 0x1f1e6 <= ord(texto[i]) <= 0x1f1ff:
            i += 1
        while i < len(texto):
            actual = ord(texto[i])
            if (unicodedata.combining(texto[i]) or unicodedata.category(texto[i]) in ('Mn', 'Mc', 'Me')
                    or 0xfe00 <= actual <= 0xfe0f or 0x1f3fb <= actual <= 0x1f3ff
                    or 0xe0020 <= actual <= 0xe007f):
                i += 1
            elif actual == 0x200d and i + 1 < len(texto):
                i += 2
            else:
                break
    return total


def normalizar_busqueda(texto):
    texto = unicodedata.normalize('NFD', texto.casefold())
    resultado = []
    for letra in texto:
        if letra == '\u0303' and resultado and resultado[-1] == 'n':
            resultado[-1] = 'ñ'
        elif not unicodedata.combining(letra):
            resultado.append(letra)
    return re.sub(r'\s+', ' ', ''.join(resultado))


def buscar_termino(texto, termino):
    texto, termino = normalizar_busqueda(texto), normalizar_busqueda(termino.strip())
    if not termino:
        return False
    if not any(c.isalnum() for c in termino):
        return termino in texto
    izquierda = r'(?<!\w)' if termino[0].isalnum() else ''
    derecha = r'(?!\w)' if termino[-1].isalnum() else ''
    return bool(re.search(izquierda + re.escape(termino) + derecha, texto))


def termino_negado(texto, termino):
    texto, termino = normalizar_busqueda(texto), normalizar_busqueda(termino)
    patron = r'(?<!\w)' + re.escape(termino) + r'(?!\w)'
    hallazgos = list(re.finditer(patron, texto))
    if not hallazgos:
        return False
    return all(re.search(r'\b(?:no(?:\s+(?:es|esta|estan|son|fue|sea|tiene|resulta))?|ni(?:\s+(?:es|esta|son))?|sin|nunca)\s*$', texto[max(0, m.start() - 24):m.start()]) for m in hallazgos)


def contiene_emoji(texto):
    for letra in texto:
        codigo = ord(letra)
        if (0x1f000 <= codigo <= 0x1faff or 0x2600 <= codigo <= 0x27bf
                or codigo in (0x231a, 0x231b, 0x23f0, 0x23f3, 0x2b1b, 0x2b1c, 0x2b50, 0x2b55, 0xfe0f)
                or codigo == 0x20e3):
            return True
    return False


def buscar_clase(texto, clase):
    if clase == 'link':
        terminaciones = 'com|net|org|ar|mx|cl|co|pe|uy|shop|store|online|tienda|app|io|me|ly|link|web|site|info|es|br|us'
        if re.search(r'(?i)\b(?:https?://|www\.)\S+', texto):
            return True
        # La terminación va en minúsculas: "12 cm.Es fuerte" es un espacio que falta, no un link.
        dominio = r'(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+(?:' + terminaciones + r')(?![\w-])'
        return bool(re.search(r'(?<![\w@])' + dominio, texto) or re.search(r'(?<![\w@])' + dominio.replace(terminaciones, terminaciones.upper()), texto))
    if clase == 'mail':
        return bool(re.search(r'(?i)\b[\w.+-]+@[a-z0-9-]+(?:\.[a-z0-9-]+)+\b', texto))
    if clase == 'html':
        return bool(re.search(r'</?[a-zA-Z][^<>]*>|&(?:#[0-9]+|#x[0-9a-fA-F]+|[a-zA-Z][a-zA-Z0-9]+);', texto))
    if clase == 'emoji':
        return contiene_emoji(texto)
    if clase == 'mayusculas':
        palabras = [x for x in re.findall(r'[^\W\d_]+', texto, re.UNICODE) if any(c.isalpha() for c in x)]
        return len(palabras) >= 2 and all(x.upper() == x for x in palabras)
    if clase == 'telefono':
        for m in re.finditer(r'(?<![\w.,])\+?\d[\d ()-]{5,}\d(?!\w|[.,]\d)', texto):
            candidato = m.group()
            cifras = re.sub(r'\D', '', candidato)
            if re.fullmatch(r'\d{1,2}[ -]\d{1,2}[ -]\d{4}|\d{4}[ -]\d{1,2}[ -]\d{1,2}', candidato):
                continue
            if 7 <= len(cifras) <= 15 and (candidato.startswith('+') or re.search(r'[ ()-]', candidato) or len(cifras) in (10, 11)):
                if not re.search(r'(?i)\b(?:cm|mm|kg|precio|ars|usd)\b', texto[max(0, m.start()-8):m.end()+8]):
                    return True
        return False
    m = re.fullmatch(r'repetida_([1-9][0-9]*)', clase)
    if m:
        palabras = re.findall(r'[^\W\d_]+', normalizar_busqueda(texto), re.UNICODE)
        return any(cantidad >= int(m.group(1)) for palabra, cantidad in Counter(palabras).items() if palabra not in CONECTORES)
    return False


def formato_correcto(texto, formato, campo=''):
    texto = texto.strip()
    numero = r'\d+(?:\.\d+)?'
    entero = r'\d+'
    if formato.startswith('digitos:'):
        return bool(re.fullmatch(r'\d+', texto) and len(texto) in [int(x) for x in formato[8:].split(',')])
    if formato == 'sin_tildes_ni_espacios':
        return not any(c.isspace() or unicodedata.combining(c) for c in unicodedata.normalize('NFD', texto))
    if formato == 'numero_y_moneda':
        return bool(re.fullmatch(numero + r'\s+[A-Z]{3}', texto) and not re.fullmatch(r'\d+\.\d{3}\s+[A-Z]{3}', texto))
    if formato == 'numero' and re.fullmatch(r'\d+\.\d{3}', texto):
        return False
    patron = entero if formato.startswith('entero') else numero
    if campo in ('medidas', 'paquete_medidas'):
        patron = patron + r'\s*[xX×]\s*' + patron + r'\s*[xX×]\s*' + patron
    return bool(re.fullmatch(patron, texto))


def evaluar_texto_regla(tipo, valor, texto, campo=''):
    texto = normalizar_conteo(texto)
    if tipo in ('max_caracteres', 'min_caracteres', 'max_palabras', 'min_palabras', 'max_bytes', 'min_bytes', 'max_caracteres_total'):
        if not texto.strip():
            return []
        if 'caracteres' in tipo:
            cantidad, unidad = contar_caracteres(texto), 'characters'
        elif 'palabras' in tipo:
            cantidad = sum(any(c.isalnum() for c in palabra) for palabra in texto.split())
            unidad = 'words'
        else:
            cantidad, unidad = len(texto.encode('utf-8')), 'bytes'
        limite = Decimal(valor.lstrip('<'))
        maximo = tipo.startswith('max_')
        falla = (Decimal(cantidad) >= limite if valor.startswith('<') else Decimal(cantidad) > limite) if maximo else Decimal(cantidad) < limite
        if falla:
            instruccion = 'Remove' if maximo else 'Add'
            diferencia = abs(Decimal(cantidad) - limite) + (1 if valor.startswith('<') and maximo else 0)
            if valor.startswith('<') and maximo:
                return ['has {} {} and must have fewer than {}. {} {}.'.format(cantidad, unidad, limite, instruccion, diferencia)]
            return ['has {} {} and the {} is {}. {} {}.'.format(cantidad, unidad, 'maximum' if maximo else 'minimum', valor, instruccion, diferencia)]
        return []
    if tipo == 'texto_prohibido':
        encontrados = [x for x in (lista(valor) or []) if x.startswith('clase:') and buscar_clase(texto, x[6:])]
        encontrados += [x for x in (lista(valor) or []) if not x.startswith('clase:') and buscar_termino(texto, x)]
        nombres = {'link': 'a link', 'telefono': 'a phone number', 'mail': 'an email address', 'html': 'HTML code', 'emoji': 'an emoji', 'mayusculas': 'all in capital letters'}
        presentados = []
        for encontrado in encontrados:
            if encontrado.startswith('clase:repetida_'):
                numero = int(encontrado.rsplit('_', 1)[1])
                palabras = re.findall(r'[^\W\d_]+', normalizar_busqueda(texto), re.UNICODE)
                repetidas = [palabra for palabra, cantidad in Counter(palabras).items() if cantidad >= numero and palabra not in CONECTORES]
                presentados.extend('the same word {} times or more: {}'.format(numero, palabra) for palabra in repetidas)
            elif encontrado.startswith('clase:'):
                presentados.append(nombres.get(encontrado[6:], encontrado))
            else:
                presentados.append(encontrado)
        return ['contains {}. Take it out or change it.'.format(', '.join(presentados))] if presentados else []
    if tipo == 'lista_de_valores':
        return [] if texto in (lista(valor) or []) else ["the value isn't among the accepted ones: {}. Choose one from the list.".format(valor)]
    if tipo == 'formato_de_dato':
        ejemplos = {'numero': 'just a number, like 15.5', 'entero': 'a whole number, like 15', 'numero_kg': 'just a number, in kilos, like 0.35', 'entero_g': 'a whole number, in grams, like 350', 'numero_cm': 'just a number, in centimeters, like 15.5', 'entero_cm': 'a whole number, in centimeters, like 15', 'numero_y_moneda': 'a number and the currency, like 15000 ARS', 'sin_tildes_ni_espacios': 'a text without accents or spaces, like producto123'}
        ejemplo = ejemplos.get(valor, 'a code of {} digits, like {}'.format(valor[8:].replace(',', ' or '), '1' * int(valor[8:].split(',')[0])) if valor.startswith('digitos:') else valor)
        if campo in ('medidas', 'paquete_medidas') and valor not in ('numero_y_moneda', 'sin_tildes_ni_espacios') and not valor.startswith('digitos:'):
            ejemplo += ', with three numbers separated by x, like 5 x 8 x 15'
        return [] if formato_correcto(texto, valor, campo) else ['must be {}. Correct it.'.format(ejemplo)]
    return None


PESO_ESCRITO = re.compile(r'\b(\d+(?:[.,](\d+))?)\s*(mb|kb|bytes?)\b', re.I)
BYTES_POR_UNIDAD = {'mb': 1000000, 'kb': 1000, 'byte': 1, 'bytes': 1}


def margen_de_peso(texto):
    """Cuántos bytes puede correrse un peso por estar redondeado: «0.4 MB» vale de 0.35 a 0.45."""
    m = PESO_ESCRITO.search(texto)
    if not m or m.group(3).lower().startswith('byte'):
        return Decimal(0)
    decimales = len(m.group(2) or '')
    if m.group(3).lower() == 'mb':
        decimales = max(decimales, 1)
    return Decimal(BYTES_POR_UNIDAD[m.group(3).lower()]) / (2 * Decimal(10) ** decimales)


def medida_declarada(texto):
    datos = {'ancho': None, 'alto': None, 'formato': None, 'bytes': None}
    m = re.search(r'\b(\d+)\s*[x×]\s*(\d+)\b', texto, re.I)
    if m:
        datos['ancho'], datos['alto'] = int(m.group(1)), int(m.group(2))
    m = re.search(r'\b(jpe?g|png|gif|webp|bmp|tiff?|heic|avif|svg)\b', texto, re.I)
    if m:
        datos['formato'] = {'jpeg': 'jpg', 'tif': 'tiff'}.get(m.group(1).lower(), m.group(1).lower())
    m = PESO_ESCRITO.search(texto)
    if m:
        datos['bytes'] = Decimal(m.group(1).replace(',', '.')) * BYTES_POR_UNIDAD[m.group(3).lower()]
    return datos


def leer_tiff_foto(data, inicio=0):
    if len(data) < inicio + 8:
        raise ValueError('file cut off')
    firma = data[inicio:inicio + 2]
    if firma not in (b'II', b'MM'):
        raise ValueError('invalid TIFF file')
    orden = 'little' if firma == b'II' else 'big'
    def numero(pos, tam):
        if pos < inicio or pos + tam > len(data):
            raise ValueError('file cut off')
        return int.from_bytes(data[pos:pos + tam], orden)
    if numero(inicio + 2, 2) != 42:
        raise ValueError('invalid TIFF file')
    ifd = inicio + numero(inicio + 4, 4)
    cantidad = numero(ifd, 2)
    ancho = alto = None
    orientacion = 1
    for i in range(cantidad):
        pos = ifd + 2 + i * 12
        etiqueta, tipo, cuenta = numero(pos, 2), numero(pos + 2, 2), numero(pos + 4, 4)
        if etiqueta not in (256, 257, 274) or tipo not in (3, 4) or cuenta != 1:
            continue
        valor = numero(pos + 8, 2 if tipo == 3 else 4)
        if etiqueta == 256:
            ancho = valor
        elif etiqueta == 257:
            alto = valor
        else:
            orientacion = valor
    if ancho and alto and orientacion in (5, 6, 7, 8):
        ancho, alto = alto, ancho
    return ancho, alto, orientacion


def dimensiones_jpg(data):
    pos = 2
    ancho = alto = None
    orientacion = 1
    while pos < len(data):
        if data[pos] != 255:
            raise ValueError('invalid JPG file')
        while pos < len(data) and data[pos] == 255:
            pos += 1
        if pos >= len(data):
            raise ValueError('file cut off')
        marcador = data[pos]
        pos += 1
        if marcador in (0xd9, 0xda):
            break
        if marcador in (0x01,) or 0xd0 <= marcador <= 0xd7:
            continue
        if pos + 2 > len(data):
            raise ValueError('file cut off')
        largo = int.from_bytes(data[pos:pos + 2], 'big')
        if largo < 2 or pos + largo > len(data):
            raise ValueError('file cut off')
        cuerpo = data[pos + 2:pos + largo]
        if marcador == 0xe1 and cuerpo.startswith(b'Exif\x00\x00'):
            try:
                _, _, orientacion = leer_tiff_foto(cuerpo, 6)
            except ValueError:
                pass
        if marcador in (0xc0, 0xc1, 0xc2, 0xc3, 0xc5, 0xc6, 0xc7, 0xc9, 0xca, 0xcb, 0xcd, 0xce, 0xcf):
            if len(cuerpo) < 6:
                raise ValueError('file cut off')
            alto = int.from_bytes(cuerpo[1:3], 'big')
            ancho = int.from_bytes(cuerpo[3:5], 'big')
        pos += largo
    if not ancho or not alto or not data.endswith(b'\xff\xd9'):
        raise ValueError('JPG file cut off or without dimensions')
    if orientacion in (5, 6, 7, 8):
        ancho, alto = alto, ancho
    return ancho, alto


def reconocer_foto(data):
    ancho = alto = None
    if data.startswith(b'\xff\xd8'):
        formato = 'jpg'
        ancho, alto = dimensiones_jpg(data)
    elif data.startswith(b'\x89PNG\r\n\x1a\n'):
        formato = 'png'
        if len(data) < 33 or data[12:16] != b'IHDR' or b'IEND' not in data:
            raise ValueError('PNG file cut off')
        ancho = int.from_bytes(data[16:20], 'big')
        alto = int.from_bytes(data[20:24], 'big')
    elif data.startswith((b'GIF87a', b'GIF89a')):
        formato = 'gif'
        if len(data) < 14 or not data.endswith(b'\x3b'):
            raise ValueError('GIF file cut off')
        ancho = int.from_bytes(data[6:8], 'little')
        alto = int.from_bytes(data[8:10], 'little')
    elif data.startswith(b'RIFF') and data[8:12] == b'WEBP':
        formato = 'webp'
        if len(data) < 30 or int.from_bytes(data[4:8], 'little') + 8 > len(data):
            raise ValueError('WebP file cut off')
        tipo = data[12:16]
        if tipo == b'VP8X':
            ancho = 1 + int.from_bytes(data[24:27], 'little')
            alto = 1 + int.from_bytes(data[27:30], 'little')
        elif tipo == b'VP8 ' and data[23:26] == b'\x9d\x01\x2a':
            ancho = int.from_bytes(data[26:28], 'little') & 0x3fff
            alto = int.from_bytes(data[28:30], 'little') & 0x3fff
        elif tipo == b'VP8L' and data[20:21] == b'\x2f':
            bits = int.from_bytes(data[21:25], 'little')
            ancho, alto = (bits & 0x3fff) + 1, ((bits >> 14) & 0x3fff) + 1
        else:
            raise ValueError('unrecognized WebP file')
    elif data.startswith(b'BM'):
        formato = 'bmp'
        if len(data) < 26 or int.from_bytes(data[2:6], 'little') > len(data):
            raise ValueError('BMP file cut off')
        dib = int.from_bytes(data[14:18], 'little')
        if dib == 12:
            ancho = int.from_bytes(data[18:20], 'little')
            alto = int.from_bytes(data[20:22], 'little')
        elif dib >= 40 and len(data) >= 14 + dib:
            ancho = int.from_bytes(data[18:22], 'little', signed=True)
            alto = abs(int.from_bytes(data[22:26], 'little', signed=True))
        else:
            raise ValueError('unrecognized BMP file')
    elif data.startswith((b'II*\x00', b'MM\x00*')):
        formato = 'tiff'
        ancho, alto, _ = leer_tiff_foto(data)
    elif len(data) >= 16 and data[4:8] == b'ftyp':
        marcas = data[8:min(len(data), int.from_bytes(data[:4], 'big'))]
        if b'avif' in marcas or b'avis' in marcas:
            formato = 'avif'
        elif any(x in marcas for x in (b'heic', b'heix', b'hevc', b'hevx', b'mif1', b'msf1')):
            formato = 'heic'
        else:
            raise ValueError('unrecognized image format')
    elif re.search(br'<svg(?:\s|>)', data[:4096], re.I):
        formato = 'svg'
    else:
        raise ValueError('unrecognized image format')
    if formato not in ('heic', 'avif', 'svg') and (not ancho or not alto or ancho < 0 or alto < 0):
        raise ValueError('the image has no valid dimensions')
    return formato, ancho, alto


def inspeccionar_foto(archivo, medida, carpeta=None):
    declarado = medida_declarada(medida)
    if carpeta is None:
        avisos = []
        if any(declarado[x] is None for x in declarado):
            avisos.append("The photo couldn't be fully measured. Fill in the medida line or give the photo folder.")
        return declarado, avisos
    datos = {'ancho': None, 'alto': None, 'formato': None, 'bytes': None}
    avisos = []
    try:
        base = Path(carpeta).resolve(strict=True)
        ruta = (base / archivo).resolve(strict=True)
        if not ruta.is_relative_to(base) or ruta == base:
            raise ValueError('the file is outside the photo folder')
        contenido = ruta.read_bytes()
        datos['bytes'] = len(contenido)
        datos['formato'], datos['ancho'], datos['alto'] = reconocer_foto(contenido)
        extension = ruta.suffix.lower().lstrip('.')
        extension = {'jpeg': 'jpg', 'tif': 'tiff'}.get(extension, extension)
        if extension != datos['formato']:
            avisos.append('The real format is {}, but the name ends in {}. Correct the name.'.format(datos['formato'], extension or 'no extension'))
        distintos = []
        for clave in datos:
            if declarado[clave] is None or datos[clave] is None or declarado[clave] == datos[clave]:
                continue
            if clave == 'bytes' and abs(declarado[clave] - datos[clave]) <= margen_de_peso(medida):
                continue
            distintos.append(clave)
        if distintos:
            avisos.append("The medida line doesn't match the file in: {}. The file counts.".format(', '.join(distintos)))
        if datos['ancho'] is None or datos['alto'] is None:
            avisos.append("This photo's width and height couldn't be measured.")
    except (OSError, ValueError, OverflowError) as exc:
        avisos.append("The photo couldn't be read or measured: {}. Check the file.".format(exc.strerror if isinstance(exc, OSError) else exc))
    return datos, avisos


def evaluar_regla_foto(tipo, valor, datos):
    ancho, alto = datos['ancho'], datos['alto']
    if tipo == 'foto_formatos':
        if datos['formato'] is None:
            return None
        aceptados = ['jpg' if x == 'jpeg' else x for x in lista(valor)]
        return '' if datos['formato'] in aceptados else 'The format is {} and the accepted ones are {}. Change the file.'.format(datos['formato'], ', '.join(aceptados))
    if tipo == 'foto_max_mb':
        if datos['bytes'] is None:
            return None
        medida = Decimal(datos['bytes']) / Decimal(1000000)
        limite = Decimal(valor.lstrip('<'))
        excede = medida >= limite if valor.startswith('<') else medida > limite
        return "It's {} MB and the maximum is {} MB. Make the file smaller.".format(medida, valor) if excede else ''
    if ancho is None or alto is None:
        return None
    if tipo in ('foto_min_px', 'foto_max_px'):
        limite_ancho, limite_alto = (int(x) for x in valor.split('x'))
        excede = (ancho < limite_ancho or alto < limite_alto) if tipo == 'foto_min_px' else (ancho > limite_ancho or alto > limite_alto)
        if excede:
            return 'It measures {}x{} pixels and the {} is {}. Change the image.'.format(ancho, alto, 'minimum' if tipo == 'foto_min_px' else 'maximum', valor)
        return ''
    if tipo == 'foto_proporcion':
        a, b = (int(x) for x in valor.split(':'))
        if abs(ancho * b - alto * a) <= max(a, b):
            return ''
        return 'It measures {}x{} pixels and the requested aspect ratio is {}. Adjust the image.'.format(ancho, alto, valor)
    if tipo == 'foto_max_megapixeles':
        medida = Decimal(ancho * alto) / Decimal(1000000)
        unidad = 'megapixels'
    elif 'lado_largo' in tipo:
        medida, unidad = Decimal(max(ancho, alto)), 'pixels on the long side'
    elif 'lado_corto' in tipo:
        medida, unidad = Decimal(min(ancho, alto)), 'pixels on the short side'
    else:
        return None
    limite = Decimal(valor.lstrip('<'))
    if '_min_' in tipo:
        incumple, etiqueta = medida < limite, 'minimum'
    else:
        incumple, etiqueta = (medida >= limite if valor.startswith('<') else medida > limite), 'maximum'
    if incumple:
        return 'It has {} {} and the {} is {}. Change the image.'.format(medida, unidad, etiqueta, valor)
    return ''


# Comparación de los datos que la publicación toma de la ficha.
def cd_normalizar(texto):
    texto = unicodedata.normalize('NFC', str(texto)).lower().replace('ñ', '\u0001')
    texto = unicodedata.normalize('NFD', texto)
    return ''.join(c for c in texto if not unicodedata.combining(c)).replace('\u0001', 'ñ')


CD_UNIDADES = {
    'mm': ('largo', '1'), 'milimetro': ('largo', '1'), 'milimetros': ('largo', '1'),
    'cm': ('largo', '10'), 'centimetro': ('largo', '10'), 'centimetros': ('largo', '10'),
    'm': ('largo', '1000'), 'metro': ('largo', '1000'), 'metros': ('largo', '1000'),
    'pulgada': ('largo', '25.4'), 'pulgadas': ('largo', '25.4'), 'inch': ('largo', '25.4'), 'inches': ('largo', '25.4'),
    'mg': ('peso', '1'), 'miligramo': ('peso', '1'), 'miligramos': ('peso', '1'),
    'g': ('peso', '1000'), 'gr': ('peso', '1000'), 'gramo': ('peso', '1000'), 'gramos': ('peso', '1000'),
    'kg': ('peso', '1000000'), 'kilo': ('peso', '1000000'), 'kilos': ('peso', '1000000'), 'kilogramo': ('peso', '1000000'), 'kilogramos': ('peso', '1000000'),
    'ml': ('volumen', '1'), 'cc': ('volumen', '1'), 'mililitro': ('volumen', '1'), 'mililitros': ('volumen', '1'),
    'l': ('volumen', '1000'), 'litro': ('volumen', '1000'), 'litros': ('volumen', '1000'),
    'min': ('tiempo_corto', '1'), 'minuto': ('tiempo_corto', '1'), 'minutos': ('tiempo_corto', '1'),
    'hora': ('tiempo_corto', '60'), 'horas': ('tiempo_corto', '60'),
    'dia': ('tiempo_corto', '1440'), 'dias': ('tiempo_corto', '1440'),
    'semana': ('tiempo_corto', '10080'), 'semanas': ('tiempo_corto', '10080'),
    'mes': ('tiempo_largo', '1'), 'meses': ('tiempo_largo', '1'), 'año': ('tiempo_largo', '12'), 'años': ('tiempo_largo', '12'),
    'v': ('voltaje', '1'), 'volts': ('voltaje', '1'), 'voltios': ('voltaje', '1'),
    'w': ('potencia', '1'), 'watts': ('potencia', '1'), 'vatios': ('potencia', '1'),
    'mah': ('capacidad_electrica', '1'), 'hz': ('frecuencia', '1'), '%': ('porcentaje', '1')}
CD_LETRAS = dict(zip(('dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez', 'once', 'doce', 'trece', 'catorce', 'quince', 'dieciseis', 'diecisiete', 'dieciocho', 'diecinueve', 'veinte'), range(2, 21)))
CD_LETRAS.update({'un': 1, 'una': 1})
CD_LETRAS.update(dict(zip(('veintiuno', 'veintidos', 'veintitres', 'veinticuatro', 'veinticinco', 'veintiseis', 'veintisiete', 'veintiocho', 'veintinueve'), range(21, 30))))
CD_LETRAS.update(dict(zip(('treinta', 'cuarenta', 'cincuenta', 'sesenta', 'setenta', 'ochenta', 'noventa', 'cien'), range(30, 101, 10))))
CD_MATERIALES = {
    'pla': ('pla', False), 'petg': ('petg', False), 'abs': ('abs', False), 'asa': ('asa', False), 'tpu': ('tpu', False),
    'nailon': ('nailon', False), 'nylon': ('nailon', False), 'resina': ('resina', False), 'resin': ('resina', False),
    'madera': ('madera', False), 'wood': ('madera', False), 'mdf': ('mdf', False), 'bambu': ('bambu', False), 'bamboo': ('bambu', False),
    'metal': ('metal', False), 'acero': ('acero', False), 'inoxidable': ('acero inoxidable', False), 'steel': ('acero', False), 'aluminio': ('aluminio', False), 'aluminum': ('aluminio', False), 'aluminium': ('aluminio', False),
    'hierro': ('hierro', False), 'iron': ('hierro', False), 'bronce': ('bronce', False), 'bronze': ('bronce', False), 'cobre': ('cobre', False), 'copper': ('cobre', False),
    'vidrio': ('vidrio', False), 'glass': ('vidrio', False), 'ceramica': ('ceramica', False), 'ceramic': ('ceramica', False), 'porcelana': ('porcelana', False), 'porcelain': ('porcelana', False),
    'cemento': ('cemento', False), 'cement': ('cemento', False), 'cuero': ('cuero', False), 'leather': ('cuero', False), 'ecocuero': ('ecocuero', False),
    'algodon': ('algodon', False), 'cotton': ('algodon', False), 'lino': ('lino', False), 'linen': ('lino', False), 'lana': ('lana', False), 'wool': ('lana', False),
    'poliester': ('poliester', False), 'polyester': ('poliester', False), 'silicona': ('silicona', False), 'silicone': ('silicona', False),
    'goma': ('goma', True), 'rubber': ('goma', False), 'corcho': ('corcho', False), 'yute': ('yute', False), 'mimbre': ('mimbre', False), 'ratan': ('ratan', False), 'neopreno': ('neopreno', False), 'alpaca': ('alpaca', False), 'cork': ('corcho', False), 'papel': ('papel', True), 'paper': ('papel', True),
    'carton': ('carton', False), 'cardboard': ('carton', False), 'acrilico': ('acrilico', False), 'acrylic': ('acrilico', False),
    'polipropileno': ('polipropileno', False), 'polypropylene': ('polipropileno', False), 'plastico': ('plastico', False), 'plastic': ('plastico', False),
    'plata': ('plata', True), 'oro': ('oro', True), 'silver': ('plata', True), 'gold': ('oro', True),
    'polietileno': ('polietileno', False), 'polyethylene': ('polietileno', False), 'pvc': ('pvc', False), 'pet': ('pet', False)}
CD_PLASTICOS = {'pla', 'petg', 'abs', 'asa', 'tpu', 'nailon', 'resina', 'acrilico', 'polipropileno', 'polietileno', 'pvc', 'pet', 'plastico'}


def cd_numeros_posibles(texto):
    texto = texto.replace(',', '.')
    valores = set()
    try:
        valores.add(Fraction(texto))
        partes = texto.split('.')
        if len(partes) > 1 and all(len(p) == 3 for p in partes[1:]):
            valores.add(Fraction(''.join(partes)))
        if len(partes) > 2 and all(len(p) == 3 for p in partes[1:-1]):
            valores.add(Fraction(''.join(partes[:-1]) + '.' + partes[-1]))
    except (ValueError, ZeroDivisionError):
        pass
    return valores


def cd_sin_codigo(texto):
    texto = re.sub(r'\[([^]]+)\]\([^)]*\)', r'\1', str(texto))
    texto = re.sub(r'<?https?://[^\s>]+>?', ' ', texto, flags=re.I)
    texto = re.sub(r'</?[a-zA-Z][^<>]*>', ' ', texto)
    lineas = texto.splitlines()
    siguiente = 1
    for i, linea in enumerate(lineas):
        m = re.match(r'^(\s*)(\d+)[.)]\s+', linea)
        if m and int(m.group(2)) == siguiente:
            lineas[i] = linea[m.end():]
            siguiente += 1
    return cd_normalizar('\n'.join(lineas))


def cd_medidas(texto):
    texto = cd_sin_codigo(texto)
    unidades = '|'.join(sorted((re.escape(x) for x in CD_UNIDADES), key=len, reverse=True))
    texto = re.sub(r'(?<!\w)\d+(?:[.,]\d+)*(?:\s*[x×]\s*\d+(?:[.,]\d+)*)+(?=$|[^\w]|(?:' + unidades + r')\b)',
                   lambda m: re.sub(r'\s*([x×])\s*', r' \1 ', m.group()), texto)
    palabras = '|'.join(sorted((re.escape(x) for x in CD_LETRAS), key=len, reverse=True))
    patron = r'(?<![\w])(?:\d+(?:[.,]\d+)*|' + palabras + r')(?=\s|$|[^\w]|(?:' + unidades + r')\b)'
    encontrados = list(re.finditer(patron, texto))
    resultado = []
    for i, m in enumerate(encontrados):
        raw = m.group()
        despues = texto[m.end():]
        unidad_m = re.match(r'\s*([a-zñ]+\b|%)', despues)
        unidad = unidad_m.group(1) if unidad_m else ''
        if unidad not in CD_UNIDADES:
            unidad = ''
        if not unidad:
            # En 12 x 12 x 12 cm, la unidad final vale para cada medida.
            cadena = re.match(r'\s*(?:[x×]\s*\d+(?:[.,]\d+)*\s*)+([a-zñ]+)\b', despues)
            if cadena and cadena.group(1) in CD_UNIDADES:
                unidad = cadena.group(1)
        if raw in ('un', 'una') and not unidad:
            continue
        vals = {Fraction(CD_LETRAS[raw])} if raw in CD_LETRAS else cd_numeros_posibles(raw)
        clase, factor = CD_UNIDADES.get(unidad, ('', '1'))
        escritos = vals
        vals = {v * Fraction(factor) for v in vals}
        articulo = bool(re.search(r'\b(?:los|las)\s*$', texto[:m.start()])) and raw in ('dos', '2') and not unidad
        resultado.append((m.group(), clase, vals, articulo, escritos))
    # Los códigos alfanuméricos no son medidas.
    codigos = set(re.findall(r'(?<!\w)(?=[a-z0-9_-]*\d)(?=[a-z0-9_-]*[a-z])[a-z0-9]+(?:[-_][a-z0-9]+)*(?!\w)', texto))
    codigos = {x for x in codigos if not re.fullmatch(r'\d+(?:' + '|'.join(sorted(CD_UNIDADES, key=len, reverse=True)) + r')', x)}
    return resultado, codigos


# «Papeles» casi siempre son documentos o cosas para guardar. Son un material si el texto lo dice así.
PAPELES_ANTES = re.compile(r'(?:hech|armad|forrad|fabricad|decorad|cubiert|rellen|realizad|confeccionad|elaborad)[oa]s?\s+(?:de|con|en)\s+$')
PAPELES_DESPUES = re.compile(r'\s+(?:de\s+(?:color(?:es)?|seda|arroz|regalo|diario|revista|lija)|(?:pintado|reciclado|decorado|estampado|satinado|metalizado|plegado|picado|recortado)s?|crepe|kraft|glase)(?!\w)')
PAPEL_DOCUMENTO = re.compile(r'\s+(?:del?\s+(?:la\s+|los\s+|las\s+)?(?:ensayo|certificad[oa]|certificacion|declaracion|permiso|autorizacion|licencia|norma)s?|que\s+(?:l[oa]s?\s+)?(?:respalda|certifica|prueba|acredita|avala))(?!\w)')


def papel_que_no_es_material(palabra, antes, despues):
    """«Los papeles del juguete» o «el papel del ensayo» hablan de documentos."""
    if palabra == 'papel':
        return bool(PAPEL_DOCUMENTO.match(despues))
    dato_entero = re.search(r'(?:^|;)\s*$', antes) and re.match(r'\s*(?:;|$)', despues)
    return palabra == 'papeles' and not (dato_entero or PAPELES_ANTES.search(antes) or PAPELES_DESPUES.match(despues))


def cd_materiales(texto):
    resultado = {}
    texto = str(texto)
    for hallazgo in re.finditer(r'[^\W\d_]+', texto, re.UNICODE):
        original = hallazgo.group()
        palabra = cd_normalizar(original)
        if palabra in ('asa', 'pet') and original != original.upper():
            continue
        if palabra in ('papel', 'papeles') and papel_que_no_es_material(palabra, cd_normalizar(texto[:hallazgo.start()]), cd_normalizar(texto[hallazgo.end():])):
            continue
        opciones = (palabra, palabra[:-1] if palabra.endswith('s') else palabra, palabra[:-2] if palabra.endswith('es') else palabra)
        for opcion in opciones:
            if opcion in CD_MATERIALES:
                nombre, dudoso = CD_MATERIALES[opcion]
                anterior = cd_normalizar(texto[:hallazgo.start()])
                dudoso = dudoso or bool(re.search(r'\b(?:color|tono|efecto|acabado|simil|tipo|imitacion)\s+(?:de\s+)?$', anterior))
                resultado[nombre] = resultado.get(nombre, True) and dudoso
                break
    return resultado


def cd_gtin(codigo):
    digitos = [int(x) for x in codigo]
    total = sum(v * (3 if i % 2 == 0 else 1) for i, v in enumerate(reversed(digitos[:-1])))
    return (10 - total % 10) % 10 == digitos[-1]


def cd_barra(valor, esperado, campo):
    resultado = []
    valor, esperado = str(valor).strip(), str(esperado).strip()
    if not valor or valor in ('FALTA', 'no_aplica'):
        return resultado
    if valor == 'no_tiene':
        if re.search(r'\d', esperado):
            resultado.append(('ERRORES', 'codigo_de_barras', campo, 'The sheet has a code and here it says no_tiene. Use the one in the sheet.'))
        return resultado
    valor = re.sub(r'\D', '', valor)
    esperado = re.sub(r'\D', '', esperado)
    if valor:
        if valor != esperado:
            resultado.append(('ERRORES', 'codigo_de_barras', campo, "The code doesn't match the sheet. Use the one in the sheet."))
        if len(valor) not in (8, 12, 13, 14):
            resultado.append(('AVISOS', 'codigo_de_barras', campo, "The last digit can't be verified with this length. Look at the platform's rule on digits."))
        elif not cd_gtin(valor):
            resultado.append(('ERRORES', 'codigo_de_barras', campo, "The code's last digit doesn't add up. Check the code."))
    return resultado


def cuenta_otra_cosa(texto, numero):
    """«3 macetas» cuenta macetas: no es un «3 días» de la ficha escrito sin la unidad."""
    siguientes = re.findall(r'(?<![\w.,])' + re.escape(numero) + r'[ \t]+([^\W\d_]+)', cd_normalizar(texto))
    no_son_cosas = CONECTORES | set(CD_UNIDADES) | {'alto', 'ancho', 'largo', 'profundo', 'profundidad', 'diametro', 'x', 'no'}
    return any(palabra not in no_son_cosas for palabra in siguientes)


EDAD_NUMERO = r'(\d+(?:[.,]\d+)?|' + '|'.join(sorted(CD_LETRAS, key=len, reverse=True)) + ')'
EDAD_UNIDAD = r'(años?|mes(?:es)?)'
EDAD_RANGO = re.compile(r'(?<![\w.,])' + EDAD_NUMERO + r'\s*' + EDAD_UNIDAD + r'?\s*(a|hasta|y|-|\u2013|\u2014)\s*(?:los\s+)?' + EDAD_NUMERO + r'\s*' + EDAD_UNIDAD + r'?(?!\w)')
EDAD_DESDE = re.compile(r'(?:desde(?:\s+los)?|a partir de(?:\s+los)?|mayores de|\+)\s*' + EDAD_NUMERO + r'\s*' + EDAD_UNIDAD + r'?(?!\w)')
EDAD_HASTA = re.compile(r'(?:hasta(?:\s+los)?|menores de)\s*' + EDAD_NUMERO + r'\s*' + EDAD_UNIDAD + r'?(?!\w)')
NO_ES_EDAD = (re.compile(r'(?:garantia|dura|duracion|vida util|experiencia|despach\w*|entrega\w*|demora\w*|envio\w*|plazo|cuotas?|pag\w*|financ\w*)[^.\n]{0,30}$|(?:^|\W)(?:cada|en|durante)\s+$'),
              re.compile(r'\s*(?:de (?:garantia|uso|duracion|vida|experiencia)|sin interes|con interes)'))


def en_meses(numero, unidad):
    valor = Fraction(CD_LETRAS[numero]) if numero in CD_LETRAS else Fraction(numero.replace(',', '.'))
    return valor * (1 if unidad.startswith('mes') else 12)


def rangos_de_edad(texto, habla_de_edad=False, unidad='años'):
    """Los rangos con sus dos puntas, en meses: (desde, hasta, mínimo, máximo). En un texto común hace falta la unidad."""
    texto, resultado = cd_normalizar(texto), []
    for m in EDAD_RANGO.finditer(texto):
        if not habla_de_edad and not m.group(5):
            continue
        if m.group(3) == 'y' and not re.search(r'entre\s+(?:los\s+)?$', texto[:m.start()]):
            continue
        if not habla_de_edad and (NO_ES_EDAD[0].search(texto[:m.start()]) or NO_ES_EDAD[1].match(texto[m.end():])):
            continue
        ultima = m.group(5) or m.group(2) or unidad
        resultado.append((m.start(), m.end(), en_meses(m.group(1), m.group(2) or ultima), en_meses(m.group(4), ultima)))
    return resultado


def edad_abierta(texto, unidad='años', con_unidad=False):
    """«Desde 4 años» o «Hasta 4 años», en un campo que habla de edad. None si no dice eso."""
    texto = cd_normalizar(texto)
    desde, hasta = EDAD_DESDE.search(texto), EDAD_HASTA.search(texto)
    if con_unidad:
        desde, hasta = (m if m and m.group(2) else None for m in (desde, hasta))
    if desde:
        return en_meses(desde.group(1), desde.group(2) or unidad), None
    if hasta:
        return Fraction(0), en_meses(hasta.group(1), hasta.group(2) or unidad)
    return None


def edades_de_la_ficha(datos):
    """[(mínimo, máximo o None, cómo lo dice)]: de edad, para_quien y los otro_ que nombran la edad."""
    resultado = []
    for clave, valor in datos.items():
        if clave not in ('edad', 'para_quien') and not re.fullmatch(r'otro_(?:.*_)?edad(?:_.*)?', clave):
            continue
        # «Para 2 a 4 personas» no es una edad: en para_quien tiene que decir años o meses.
        suelto = clave == 'para_quien'
        rangos = [r[2:] for r in rangos_de_edad(valor, not suelto)]
        if not rangos and edad_abierta(valor, con_unidad=suelto):
            rangos = [edad_abierta(valor, con_unidad=suelto)]
        if not rangos and clave == 'edad' and anios_desde(valor) is not None:
            rangos = [(anios_desde(valor) * 12, None)]
        resultado.extend((minimo, maximo, valor) for minimo, maximo in rangos)
    return resultado


def juzgar_edad(minimo, maximo, escrito, de_la_ficha):
    """Igual a la ficha: nada. Adentro de lo que dice: AVISO. Si la contradice: ERROR."""
    if any((minimo, maximo) == (a, b) for a, b, _ in de_la_ficha):
        return None
    dichas = ', '.join(dict.fromkeys('«{}»'.format(valor) for _, _, valor in de_la_ficha))
    if any(a <= minimo and (b is None or (maximo is not None and maximo <= b)) for a, b, _ in de_la_ficha):
        return 'AVISOS', "says «{}». It fits within the sheet's age ({}), but that range isn't noted. Confirm it with the person.".format(escrito, dichas)
    return 'ERRORES', "says «{}» and contradicts the sheet's age ({}). Correct it.".format(escrito, dichas)


def sacar_edades(texto, de_la_ficha, habla_de_edad=False, unidad='años'):
    """Juzga los rangos de edad de un texto y los borra, para que no se miren otra vez como números sueltos."""
    original = unicodedata.normalize('NFC', texto)
    if len(cd_normalizar(original)) != len(original):
        original = cd_normalizar(original)
    marcas, limpio = [], original
    for inicio, fin, minimo, maximo in rangos_de_edad(original, habla_de_edad, unidad):
        marcas.append(juzgar_edad(minimo, maximo, original[inicio:fin], de_la_ficha))
        limpio = limpio[:inicio] + ' ' * (fin - inicio) + limpio[fin:]
    if habla_de_edad and not marcas and edad_abierta(original, unidad):
        marca = juzgar_edad(*edad_abierta(original, unidad), original.strip(), de_la_ficha)
        # Un número que no está en la ficha ya lo marca el control de números.
        if marca and marca[0] == 'ERRORES':
            marcas, limpio = [marca], ''
    return limpio, [marca for marca in marcas if marca]


def controlar_edad(campo, bloque, de_la_ficha):
    """Devuelve el bloque sin los rangos de edad ya juzgados, y lo que hay que marcar."""
    if not de_la_ficha or 'archivo' in bloque or campo in ('garantia', 'dias_de_despacho', 'variantes'):
        return bloque, []
    bloque, marcas = dict(bloque), []
    if bloque.get('valor'):
        bloque['valor'], marcas = sacar_edades(bloque['valor'], de_la_ficha, campo == 'edad')
    filas, puntas = [], {}
    for fila in bloque.get('tabla', []):
        fila = dict(fila)
        nombre = cd_normalizar(fila.get('caracteristica', ''))
        habla = bool(re.search(r'(?<!\w)edad(?:es)?(?!\w)', nombre))
        unidad = 'meses' if re.search(r'(?<!\w)mes(?:es)?(?!\w)', nombre) else 'años'
        punta = re.search(r'minim|maxim', nombre) if habla else None
        numero = re.fullmatch(r'\s*' + EDAD_NUMERO + r'\s*' + EDAD_UNIDAD + r'?\s*', cd_normalizar(fila.get('valor', '')))
        if punta and numero:
            puntas[punta.group()] = (en_meses(numero.group(1), numero.group(2) or unidad), fila)
        elif fila.get('valor'):
            fila['valor'], nuevas = sacar_edades(fila['valor'], de_la_ficha, habla, unidad)
            marcas += nuevas
        filas.append(fila)
    if len(puntas) == 2:
        (minimo, fila_min), (maximo, fila_max) = puntas['minim'], puntas['maxim']
        marcas.append(juzgar_edad(minimo, maximo, 'from {} to {}'.format(fila_min['valor'], fila_max['valor']), de_la_ficha))
        fila_min['valor'] = fila_max['valor'] = ''
    if filas:
        bloque['tabla'] = filas
    return bloque, [marca for marca in marcas if marca]


def lo_que_cambia(fila):
    """La columna `cambia` de una variante de la ficha: «peso = 210 g; codigo_fabricante = X-1», como diccionario."""
    partes = (parte.partition('=') for parte in str(fila.get('cambia', '')).split(';'))
    return {clave.strip(): valor.strip() for clave, signo, valor in partes if signo and valor.strip()}


def direccion_en_palabras(direccion, fuente):
    """«juego-de-4-organizadores» se lee «juego de 4 organizadores». Los 5,5 cm de la ficha ahí se escriben 5-5."""
    for entero, decimal in set(re.findall(r'(?<![\w.,])(\d+)[.,](\d+)(?![.,]?\d)', fuente)):
        direccion = re.sub(r'(?<![^\W_])' + entero + r'[-_]' + decimal + r'(?!\d)', entero + '.' + decimal, direccion)
    return re.sub(r'[-_]+', ' ', direccion)


def numeros_de_los_codigos(datos, variantes_ficha):
    """Qué número sigue a cada palabra en los códigos y el modelo: DINO-18-VER da {'dino': {'18'}}."""
    textos = [datos.get(clave, '') for clave in ('codigo_propio', 'codigo_fabricante', 'modelo')]
    textos += [x for v in variantes_ficha for x in (v.get('codigo_propio', ''), lo_que_cambia(v).get('codigo_fabricante', ''))]
    resultado = {}
    for texto in textos:
        for palabra, numero in re.findall(r'([^\W\d_]+)[\s_-]+(\d+)(?![\w.,])', cd_normalizar(texto)):
            resultado.setdefault(palabra, set()).add(numero)
    return resultado


def comparar_datos(campos, datos, variantes_ficha, variantes_pub, excluidos, fotos_ficha=None, formatos=None):
    resultado = []
    valores_validos = [str(v) for k, v in datos.items() if k not in ('no_decir', 'dias_de_despacho') and str(v).strip() not in ('FALTA', 'no_aplica')]
    for v in variantes_ficha:
        if v.get('estado') not in ('FALTA', 'no_aplica'):
            valores_validos.extend(str(x) for k, x in v.items() if k not in ('estado', 'de_donde_salio') and x not in ('FALTA', 'no_aplica'))
    fuente = ' ; '.join(valores_validos) + ' ; ' + str(datos.get('dias_de_despacho', '')) + ' dias'
    materiales_ficha = cd_materiales(fuente)
    medidas_ficha, codigos_ficha = cd_medidas(fuente)
    # La cantidad de colores y variantes también respalda esos números.
    colores = [x.strip() for x in str(datos.get('colores', '')).split(',') if x.strip()]
    propios = {'precio', 'precio_oferta', 'stock', 'dias_de_despacho', 'peso', 'medidas', 'paquete_peso', 'paquete_medidas', 'edad', 'garantia'}
    comparables = {'marca', 'modelo', 'codigo_fabricante', 'codigo_propio', 'link_producto', 'pais_de_origen'}
    edades = edades_de_la_ficha(datos)
    en_codigos = numeros_de_los_codigos(datos, variantes_ficha)
    codigos_por_variante = [lo_que_cambia(v).get('codigo_fabricante') for v in variantes_ficha if v.get('estado') not in ('FALTA', 'no_aplica')]
    # El título de cada variante también lo lee quien compra.
    titulos = {'variantes ' + fila.get('variante', ''): {'valor': fila['titulo']} for fila in variantes_pub if not vacio(fila.get('titulo', ''))}
    for campo, bloque in list(campos.items()) + list(titulos.items()):
        # También si el valor es de una lista de la página: puede ser válido ahí y contradecir la ficha.
        bloque, marcas = controlar_edad(campo, bloque, edades)
        resultado.extend((seccion, 'dato_fuera_de_la_ficha', campo, mensaje) for seccion, mensaje in marcas)
        if campo in excluidos or campo in ('variantes', 'codigo_de_barras'):
            continue
        es_foto = campo.startswith('foto_') and 'archivo' in bloque
        partes = [str(bloque.get('que_muestra', '') if es_foto else bloque.get('valor', ''))]
        for fila in bloque.get('tabla', []):
            for k, v in fila.items():
                if k in ('sale_de', 'caracteristica'):
                    continue
                unidad = re.search(r'\(([^()]+)\)\s*$', fila.get('caracteristica', ''))
                if k == 'valor' and unidad and re.fullmatch(r'\d+(?:[.,]\d+)?', str(v).strip()):
                    v = '{} {}'.format(v, unidad.group(1))
                partes.append(str(v))
        if campo == 'url_corta':
            partes = [direccion_en_palabras(parte, fuente) for parte in partes]
        texto = ' '.join(partes).strip()
        if not texto or texto in ('FALTA', 'no_aplica', 'no_tiene'):
            continue
        if campo in comparables:
            if campo == 'marca' and datos.get('marca') == 'sin_marca' and cd_normalizar(texto).strip() in ('generica', 'generico', 'sin marca'):
                continue
            aceptados = [datos.get(campo)] + (codigos_por_variante if campo == 'codigo_fabricante' else [])
            aceptados = {cd_normalizar(x).strip() for x in aceptados if x}
            if aceptados and cd_normalizar(texto).strip() not in aceptados:
                resultado.append(('AVISOS', 'dato_fuera_de_la_ficha', campo, "It doesn't match the sheet. Check the fact."))
            continue
        texto_medible = '\n'.join(partes)
        cantidades, codigos = cd_medidas(texto_medible)
        fuente_campo = medidas_ficha
        codigos_validos = codigos_ficha
        if campo == 'url_corta':
            codigos_validos = codigos_ficha | {trozo for codigo in codigos_ficha for trozo in re.split(r'[-_]', codigo)}
        materiales_campo = materiales_ficha
        numero_foto = campo[len('texto_alternativo_'):] if campo.startswith('texto_alternativo_') else None
        bloque_foto = campos.get('foto_' + numero_foto, {}) if numero_foto else bloque if es_foto else {}
        if bloque_foto:
            original = next((f for f in (fotos_ficha or []) if f.get('archivo') == bloque_foto.get('archivo')), {})
            if original and original.get('estado') not in ('FALTA', 'no_aplica'):
                respaldo = original.get('que_muestra', '')
                extra_medidas, extra_codigos = cd_medidas(respaldo)
                fuente_campo = medidas_ficha + extra_medidas
                codigos_validos = codigos_ficha | extra_codigos
                materiales_campo = dict(materiales_ficha)
                materiales_campo.update(cd_materiales(respaldo))
        if campo in propios:
            texto_ficha = str(datos.get(campo, '')) + ' ; ' + ' ; '.join(str(v.get(campo, '')) + ' ; ' + str(v.get('cambia', '')) for v in variantes_ficha)
            if campo == 'dias_de_despacho':
                texto_ficha += ' ' + str(datos.get(campo, '')) + ' dias'
            fuente_campo, codigos_validos = cd_medidas(texto_ficha)
        for original, clase, valores, articulo, escritos in cantidades:
            formato = (formatos or {}).get(campo, '')
            unidad_formato = {'numero_kg': 'kg', 'entero_g': 'g', 'numero_cm': 'cm', 'entero_cm': 'cm'}.get(formato)
            if unidad_formato and not clase:
                clase, factor = CD_UNIDADES[unidad_formato]
                valores = {v * Fraction(factor) for v in valores}
            coincidencias = [(cl, vs) for _, cl, vs, _, _ in fuente_campo if valores & vs]
            con_otra_unidad = any(valores & tal_cual for _, _, _, _, tal_cual in fuente_campo)
            if campo in propios:
                coincide = bool(coincidencias) if not clase else any(not cl or cl == clase for cl, _ in coincidencias)
                if not clase and not coincide:
                    coincide = any(valores.intersection({v / Fraction(factor) for v in vs})
                                   for _, cl, vs, _, _ in fuente_campo
                                   for categoria, factor in CD_UNIDADES.values() if cl and categoria == cl)
            else:
                coincide = any(cl == clase for cl, _ in coincidencias)
                cuenta = re.search(r'(?<!\w)' + re.escape(original) + r'\s+(color(?:es)?|variantes?|modelos?|opcion(?:es)?|diseños?)(?!\w)', cd_normalizar(texto_medible))
                if cuenta and not clase:
                    total = len(colores) if cuenta.group(1).startswith('color') else len(variantes_ficha)
                    coincide = coincide or total in valores
                if campo == 'url_corta' and not clase and con_otra_unidad:
                    # Ahí no suele ir la unidad: «organizador-24-blanco» son los 24 cm. «juego-de-24-organizadores» cuenta piezas.
                    piezas = re.search(r'(?<!\w)' + re.escape(original) + r'\s+(?!gris(?!\w))[^\W\d_]+s(?!\w)', cd_normalizar(texto_medible))
                    coincide = coincide or not piezas
                if campo == 'url_corta' and not clase and original.isdigit():
                    # DINO-20 no es DINO-18, aunque el 20 esté en otra fila de la ficha.
                    pares = re.findall(r'([^\W\d_]+)\s+' + original + r'(?!\w)', cd_normalizar(texto_medible))
                    ajenos = [x for x in pares if original not in en_codigos.get(x, {original})]
                    if ajenos:
                        resultado.append(('ERRORES', 'dato_fuera_de_la_ficha', campo, "says {0}-{1}, and in the sheet's codes {0} goes with {2}. Correct it. If it's a measurement, add the unit.".format(ajenos[0], original, ' or '.join(sorted(en_codigos[ajenos[0]])))))
                        continue
            if not coincide:
                aviso = articulo or (not clase and con_otra_unidad and not cuenta_otra_cosa(texto_medible, original))
                mostrado = original
                if clase:
                    unidades = '|'.join(sorted((re.escape(u) for u in CD_UNIDADES), key=len, reverse=True))
                    coincidencia = re.search(r'(?<!\w)' + re.escape(original) + r'\s*(?:' + unidades + r')(?!\w)', cd_normalizar(texto_medible))
                    if coincidencia:
                        mostrado = coincidencia.group()
                if aviso and not articulo:
                    mensaje = 'says {} without the unit, and the sheet has it with a unit. Write it.'.format(mostrado)
                else:
                    mensaje = "says {} and that fact isn't in the sheet. Correct it or fill in the sheet.".format(mostrado)
                resultado.append(('AVISOS' if aviso else 'ERRORES', 'dato_fuera_de_la_ficha', campo, mensaje))
        for codigo in sorted(codigos - codigos_validos):
            resultado.append(('ERRORES', 'dato_fuera_de_la_ficha', campo, "{} isn't in the sheet. Take it out or fill in the sheet.".format(codigo)))
        materiales_texto = cd_materiales(texto)
        for material, dudoso in materiales_texto.items():
            if material == 'acero' and 'acero inoxidable' in materiales_texto and 'acero inoxidable' not in materiales_campo:
                continue
            if material not in materiales_campo and not (material == 'plastico' and CD_PLASTICOS.intersection(materiales_campo)):
                resultado.append(('AVISOS' if dudoso else 'ERRORES', 'dato_fuera_de_la_ficha', campo, "{} isn't listed as a material in the sheet. Check it.".format(material)))
        for palabra in str(datos.get('no_decir', '')).split(','):
            palabra = cd_normalizar(palabra.strip())
            if palabra and re.search(r'(?<!\w)' + re.escape(palabra) + r'(?!\w)', cd_normalizar(texto)):
                resultado.append(('AVISOS', 'dato_fuera_de_la_ficha', campo, "«{}» appears, and it's in no_decir. Check it.".format(palabra)))
    if 'codigo_de_barras' in campos:
        resultado.extend(cd_barra(campos['codigo_de_barras'].get('valor', ''), datos.get('codigo_de_barras', ''), 'codigo_de_barras'))
    por_id = {v.get('variante'): v for v in variantes_ficha}
    vistos = set()
    ids_pub = set()
    for fila in variantes_pub:
        identificador = fila.get('variante', '')
        ids_pub.add(identificador)
        campo = 'variantes ' + identificador
        propio = str(fila.get('codigo_propio', '')).strip()
        if propio == 'FALTA':
            continue
        if not propio or propio == 'no_aplica' or propio in vistos:
            resultado.append(('ERRORES', 'codigo_propio', campo, "This variant's codigo_propio is empty or repeated. Use a different one for each variant."))
        vistos.add(propio)
        original = por_id.get(identificador)
        if original is None:
            resultado.append(('AVISOS', 'dato_fuera_de_la_ficha', campo, "This variant isn't in the sheet. Check it."))
            continue
        resultado.extend(cd_barra(fila.get('codigo_de_barras', ''), original.get('codigo_de_barras', ''), campo))
        codigo = str(fila.get('codigo_fabricante', '')).strip()
        if not vacio(codigo) and codigo not in ('no_tiene', lo_que_cambia(original).get('codigo_fabricante') or datos.get('codigo_fabricante')):
            resultado.append(('ERRORES', 'dato_fuera_de_la_ficha', campo, "codigo_fabricante isn't the one for this variant in the sheet. Correct it or, if it has its own, note it in the cambia column."))
        for clave in ('opcion_1', 'opcion_2', 'opcion_3', 'codigo_propio', 'precio', 'stock'):
            a, b = str(fila.get(clave, '')).strip(), str(original.get(clave, '')).strip()
            igual = a == b
            if not igual and clave in ('precio', 'stock'):
                numeros_a, _ = cd_medidas(a)
                numeros_b, _ = cd_medidas(b)
                igual = bool(numeros_a and numeros_b and numeros_a[0][2] & numeros_b[0][2])
            if not igual and a != 'FALTA':
                resultado.append(('ERRORES' if clave in ('codigo_propio', 'precio', 'stock') else 'AVISOS', 'dato_fuera_de_la_ficha', campo, "{} doesn't match the sheet. Check it.".format(clave)))
    for identificador in sorted(set(por_id) - ids_pub):
        resultado.append(('AVISOS', 'dato_fuera_de_la_ficha', 'variantes ' + str(identificador), "This variant from the sheet isn't in the listing. Check it."))
    return list(dict.fromkeys(resultado))


def quitar_cerca_entera(texto):
    lineas = texto.strip().split('\n')
    if len(lineas) >= 2:
        m = re.fullmatch(r'(`{3,}|~{3,})\s*', lineas[0])
        if m and lineas[-1].strip() == m.group(1):
            return '\n'.join(lineas[1:-1])
    return texto


def tablas_dict(texto):
    resultado = []
    for _, columnas, filas in tablas(texto):
        for _, valores in filas:
            if len(valores) != len(columnas):
                raise ValueError('The row «{}» of the table that starts with «{}» has {} cells and there must be {}. If the text has a vertical bar, put a backslash in front of it.'.format(valores[0], columnas[0], len(valores), len(columnas)))
        # `no_tiene` entre acentos graves es lo mismo que no_tiene.
        resultado.append([dict(zip(columnas, [re.sub(r'^`([^`]*)`$', r'\1', v) for v in valores])) for _, valores in filas])
    return resultado


def separar_encabezados(texto, patron):
    visibles = dict(lineas_visibles(texto))
    lineas = texto.split('\n')
    indices = [(n - 1, re.match(patron, linea)) for n, linea in visibles.items() if re.match(patron, linea)]
    return [(m, '\n'.join(lineas[inicio:indices[i + 1][0] if i + 1 < len(indices) else len(lineas)]))
            for i, (inicio, m) in enumerate(indices)]


def leer_publicacion(texto):
    texto = quitar_cerca_entera(texto)
    documentos = separar_encabezados(texto, r'^#\s+publicacion\s+\S+')
    if len(documentos) != 1:
        raise ValueError('There must be a single listing with its header.')
    texto = documentos[0][1]
    visibles = list(lineas_visibles(texto))
    primera = next((n for n, l in visibles if re.match(r'^#{2,3}\s+', l)), len(texto.split('\n')) + 1)
    tablas_cab = tablas_dict('\n'.join(texto.split('\n')[:primera - 1]))
    cab = {r.get('dato'): r.get('valor', '') for t in tablas_cab for r in t if 'dato' in r and 'valor' in r}
    necesarias = {'producto', 'pagina', 'canal', 'pais', 'estado', 'forma_de_carga', 'textos_hechos_por', 'largo_contado_por', 'fecha_de_armado'}
    if any(not cab.get(k) for k in necesarias):
        raise ValueError('The header is missing or incomplete: {}.'.format(', '.join(sorted(k for k in necesarias if not cab.get(k)))))
    campos = {}
    lineas = texto.split('\n')
    posiciones = [(n - 1, re.match(r'^###\s+(.+?)(?:\s+·.*)?\s*$', l)) for n, l in visibles]
    posiciones = [(n, m) for n, m in posiciones if m]
    for i, (inicio, m) in enumerate(posiciones):
        fin = posiciones[i + 1][0] if i + 1 < len(posiciones) else len(lineas)
        for n, l in visibles:
            if inicio < n - 1 < fin and re.match(r'^##\s+', l):
                fin = n - 1
                break
        bloque = '\n'.join(lineas[inicio + 1:fin])
        atributos = {}
        for _, linea in lineas_visibles(bloque):
            mt = re.match(r'^\s*-\s*([a-z][a-z0-9_]*)\s*:\s*(.*)$', linea)
            if mt:
                atributos[mt.group(1)] = mt.group(2).strip()
        cercas = re.findall(r'(?ms)^ {0,3}(`{3,}|~{3,})[^\n]*\n(.*?)\n\1\s*$', bloque)
        if 'archivo' not in atributos and (atributos.get('accion') == 'pegar' or ('valor' not in atributos and cercas)):
            atributos['valor'] = cercas[0][1] if cercas else ''
            atributos['cantidad_textos'] = len(cercas)
        atributos['tabla'] = next(iter(tablas_dict(bloque)), [])
        if m.group(1) in campos:
            raise ValueError('The field {} appears in two blocks.'.format(m.group(1)))
        campos[m.group(1)] = atributos
    secciones = {}
    for i, (n, linea) in enumerate(visibles):
        m = re.match(r'^##\s+([a-z][a-z0-9_]*)(?:\s+·.*)?\s*$', linea)
        if m:
            fin = next((n2 - 1 for n2, l2 in visibles[i + 1:] if re.match(r'^##\s+', l2)), len(lineas))
            secciones[m.group(1)] = '\n'.join(lineas[n:fin])
    return cab, campos, secciones


def leer_ficha(texto, codigo):
    texto = quitar_cerca_entera(texto)
    piezas = separar_encabezados(texto, r'^#\s+(datos_del_negocio|ficha\s+P\d{2,})(?:\s|$)')
    negocio = [t for m, t in piezas if m.group(1) == 'datos_del_negocio']
    productos = [t for m, t in piezas if m.group(1) == 'ficha ' + codigo]
    if len(negocio) != 1 or len(productos) != 1:
        raise ValueError('The sheet must have a single «# datos_del_negocio» (there are {}) and a single «# ficha {}» (there are {}).'.format(len(negocio), codigo, len(productos)))
    datos, estados = {}, {}
    for contenido in negocio + productos:
        for tabla in tablas_dict(contenido):
            for fila in tabla:
                if 'dato' in fila and 'estado' in fila:
                    clave = fila['dato'].strip('`')
                    if clave in datos:
                        raise ValueError('The fact {} is repeated in the sheet.'.format(clave))
                    datos[clave] = fila.get('valor', '')
                    estados[clave] = fila['estado']
    if not datos:
        raise ValueError("The sheet's fact table is missing.")
    variantes, fotos = [], []
    for tabla in tablas_dict(productos[0]):
        if tabla and 'variante' in tabla[0] and 'opcion_1' in tabla[0]:
            variantes = tabla
        if tabla and 'foto' in tabla[0] and 'archivo' in tabla[0]:
            fotos = tabla
    return datos, estados, variantes, fotos


OBLIGATORIOS = {
    'siempre': set('pais_de_venta pais_de_despacho paginas tipo_de_vendedor trato nombre_del_negocio nombre para_que_sirve que_incluye no_incluye cantidad material colores tiene_variantes medidas medidas_detalle usos_con_riesgo fabricado_o_reventa marca codigo_de_barras marcas_o_personajes para_jugar precio disponibilidad dias_de_despacho'.split()),
    'pagina': set('ubicacion condicion peso codigo_propio codigo_fabricante pais_de_origen paquete_peso paquete_medidas garantia link_producto'.split()),
    'fabrica': {'quien_lo_diseno', 'licencia'},
    'ajeno': {'licencia_link', 'permiso_del_autor', 'prueba_guardada'},
    'marca_ajena': {'permiso_de_la_marca'},
    'juego': {'edad', 'papel_ensayo', 'papel_declaracion', 'papel_qr'},
    'stock': {'stock'},
    'riesgo': {'como_se_probo', 'para_que_no_sirve'},
    'no': set('para_quien categoria fabricacion forma terminacion cuidados modelo papel_otros precio_oferta como_lo_llaman no_decir'.split())}


CERRADOS = {
    'para_jugar': r'si|no', 'tiene_variantes': r'si|no', 'disponibilidad': r'en_stock|a_pedido',
    'fabricado_o_reventa': r'lo_fabrico|lo_revendo', 'marcas_o_personajes': r'ninguno|(?:propio|ajeno):.*\S.*',
    'usos_con_riesgo': r'ninguno|(?:comida|calor|agua|electricidad|peso)(?:\s*,\s*(?:comida|calor|agua|electricidad|peso))*'}
CON_RESPALDO = {'permiso_del_autor', 'prueba_guardada', 'permiso_de_la_marca', 'papel_ensayo', 'papel_declaracion', 'papel_qr', 'papel_otros'}


def ordenar_valores(datos, estados, agregar):
    """Un valor mal escrito en una lista cerrada podría esquivar un freno: se toma como FALTA y se avisa."""
    for clave, valor in list(datos.items()):
        if estados.get(clave) in ('FALTA', 'no_aplica') or valor in ('FALTA', 'no_aplica', ''):
            continue
        patron = r'no|si:.*\S.*' if clave in CON_RESPALDO else CERRADOS.get(clave)
        if not patron:
            continue
        simple = normalizar_busqueda(valor).strip()
        if re.fullmatch(patron, simple):
            if ':' not in simple:
                datos[clave] = simple
            continue
        estados[clave] = 'FALTA'
        esperado = 'no, or si: and which one it is' if clave in CON_RESPALDO else 'one of the ones ficha_producto.md names'
        agregar('AVISOS', 'ficha', clave, "says «{}» and must be {}. It's treated as FALTA.".format(valor, esperado))


def anios_desde(edad):
    """La edad en años; None si no se entiende. 18 meses es menos de 2 años."""
    m = re.search(r'(\d+)\s*(?:a\s*\d+\s*)?(mes)?', normalizar_busqueda(edad))
    if not m:
        return None
    return Fraction(int(m.group(1)), 12 if m.group(2) else 1)


def condicion_cumple(condicion, datos, cab, foto):
    if condicion == 'tiene_variantes': return datos.get('tiene_variantes') == 'si'
    if condicion == 'con_codigo_de_barras': return bool(re.search(r'\d', datos.get('codigo_de_barras', '')))
    if condicion == 'sin_codigo_de_barras': return datos.get('codigo_de_barras') == 'no_tiene'
    if condicion in ('lo_fabrico', 'lo_revendo'): return datos.get('fabricado_o_reventa') == condicion
    if condicion == 'para_jugar': return datos.get('para_jugar') == 'si'
    if condicion == 'para_jugar_menor_de_14':
        edad = anios_desde(datos.get('edad', ''))
        return datos.get('para_jugar') == 'si' and (edad is None or edad < int(condicion.rsplit('_', 1)[1]))
    if condicion == 'a_pedido': return datos.get('disponibilidad') == 'a_pedido'
    if condicion == 'va_a_google': return 'google' in [x.strip() for x in datos.get('paginas', '').split(',')]
    if condicion in ('foto_hecha_con_ia', 'foto_retocada_con_ia'): return foto.get('origen') == condicion[5:]
    if condicion == 'persona_creada_con_ia': return foto.get('persona_en_la_foto') == 'creada_con_ia'
    if condicion == 'texto_hecho_con_ia': return cab.get('textos_hechos_por') in ('ia', 'ia_y_persona')
    if condicion in ('se_pega', 'se_importa'): return cab.get('forma_de_carga') == {'se_pega': 'pegar', 'se_importa': 'importar'}[condicion]
    if condicion.startswith('canal_'): return cab.get('canal') == condicion[6:]
    return False


def corresponde(regla, pais, datos, cab, foto=None):
    if regla['pais'] != 'todos' and pais not in [p.strip() for p in regla['pais'].split(',')]:
        return False
    return all(condicion_cumple(p[7:], datos, cab, foto or {}) for p in regla['alcance'].split(' + ') if p.startswith('cuando:'))


def vacio(valor):
    return not valor or valor.strip() in ('FALTA', 'no_aplica')


def es_freno(regla, datos):
    valor = datos.get(regla['campo'], '')
    partes = regla['valor'].split(' salvo ', 1)
    if len(partes) > 1 and re.match(r'^s[ií]:\s*\S', datos.get(partes[1], ''), re.I):
        return False
    if partes[0] == 'falta':
        return not valor or valor in ('FALTA', 'no')
    if valor in ('', 'FALTA', 'no_aplica'):
        return False
    return any(buscar_termino(valor, palabra) for palabra in lista(partes[0][len('contiene '):]) or [])


def licencia_deja_vender(licencia):
    """Solo las que temas/licencias_3d.md da por buenas: CC BY, BY-SA, BY-ND, CC0 y «uso comercial permitido»."""
    texto = re.sub(r'[\s_-]+', ' ', normalizar_busqueda(licencia)).strip()
    if re.search(r'(?<!\w)nc(?!\w)|non ?commercial|no ?comercial', texto):
        return False
    if buscar_termino(texto, 'uso comercial permitido'):
        return not termino_negado(texto, 'uso comercial permitido')
    return bool(re.search(r'(?<!\w)cc ?(?:by|0|zero)(?![a-z])|(?<!\w)creative commons\b.*\b(?:atribucion|reconocimiento|attribution|zero|public domain|dominio publico)', texto))


def controlar_licencia(datos, agregar):
    """Un diseño ajeno se vende si su licencia lo deja o si el autor dio permiso por escrito. Los frenos de temas/ ya se miraron."""
    licencia = datos.get('licencia', '')
    if datos.get('fabricado_o_reventa') != 'lo_fabrico' or not licencia:
        return
    autor = datos.get('quien_lo_diseno', '')
    de_otro = bool(autor) and normalizar_busqueda(autor).strip().replace(' ', '_') != 'la_persona'
    propia = normalizar_busqueda(licencia).strip() == 'propia'
    permiso = bool(re.match(r'^s[ií]:\s*\S', datos.get('permiso_del_autor', ''), re.I))
    if propia and de_otro and permiso:
        agregar('AVISOS', 'licencia', 'licencia', "says propia, but the design belongs to {}. Note the name of the model's license.".format(autor))
    elif propia and de_otro:
        agregar('ERRORES', 'licencia', 'licencia', "says propia, but the design belongs to {} and there's no written permission from them. It can't be sold like this. Note the model's license, or the permission in permiso_del_autor.".format(autor))
    elif not propia and not permiso and not licencia_deja_vender(licencia):
        agregar('ERRORES', 'licencia', 'licencia', "says «{}», and that doesn't make clear that the piece can be sold. Written permission from the author is needed, in permiso_del_autor. If the license does allow selling, write: uso comercial permitido, and the name. If the design is the person's, write propia.".format(licencia))


# Datos, códigos y valores que se eligen de una lista: no llevan promesas.
SIN_PROMESAS = set('categoria condicion marca modelo codigo_de_barras motivo_sin_codigo codigo_fabricante codigo_propio genero edad pais_de_origen precio precio_oferta stock disponibilidad ubicacion link_producto visibilidad'.split())


def textos_con_promesas(campos):
    """Todo texto que ve el comprador, no solo el grupo Textos: una promesa vale igual en una característica."""
    resultado = []
    for clave, bloque in campos.items():
        if clave in SIN_PROMESAS or 'archivo' in bloque:
            continue
        for fila in bloque.get('tabla', []):
            if 'caracteristica' in fila:
                nombre, valor = fila['caracteristica'].strip().rstrip(':'), fila.get('valor', '').strip()
                # «Apto para alimentos: Sí» promete; «Apto para alimentos: No», no.
                niega = re.match(r'no(?!\w)', normalizar_busqueda(valor)) or vacio(valor)
                resultado.append(('{} {}'.format(clave, nombre.replace(':', ' ')), {'valor': valor if niega else nombre + ' ' + valor}))
            else:
                nombre = fila.get('variante') or next(iter(fila.values()), '')
                for columna, valor in fila.items():
                    if columna not in ('variante', 'sale_de', 'fotos') and columna not in SIN_PROMESAS:
                        resultado.append(('{} {}'.format(clave, nombre.replace(':', ' ')), {'valor': valor}))
        valor = bloque.get('valor', '')
        if valor:
            resultado.append((clave, {'valor': re.sub(r'[-_]+', ' ', valor) if clave == 'url_corta' else valor}))
    return resultado


def seleccionar_campos(clave, campos):
    textos = {'titulo', 'nombre_de_familia', 'titulo_seo', 'descripcion_corta', 'descripcion', 'descripcion_seo', 'destacados', 'terminos_ocultos', 'etiquetas'}
    if clave == 'todos_los_textos': return [(k, v) for k, v in campos.items() if k in textos or re.fullmatch(r'vineta_\d+', k)]
    if clave in ('vineta', 'texto_alternativo'): return [(k, v) for k, v in campos.items() if re.fullmatch(clave + r'_\d+', k)]
    if clave in ('foto', 'foto_secundaria'):
        return [(k, v) for k, v in campos.items() if k.startswith('foto_') and 'archivo' in v and (clave != 'foto_secundaria' or k != 'foto_1')]
    return [(clave, campos[clave])] if clave in campos else []


ROPA_Y_CALZADO = re.compile(r'(?<!\w)(?:' + '|'.join('''
    ropa indumentaria vestimenta prendas? moda calzados? apparel clothing clothes footwear fashion shoes? shirts? dress(?:es)? pants jackets? socks
    remeras? camisetas? playeras? poleras? polos? musculosas? tops? blusas? camisas? camisones? chombas? buzos? hoodies? sudaderas? canguros? sueters? sweaters? pulovers? cardigans?
    camperas? chaquetas? chamarras? casacas? abrigos? sacos? tapados? chalecos? ponchos? ruanas? kimonos? batas?
    pantalon(?:es)? jeans? calzas? leggings? leggins? shorts? bermudas? polleras? faldas? vestidos? enteritos? trajes? uniformes? disfraz disfraces delantal(?:es)?
    pijamas? lenceria calzon(?:es)? bombachas? boxers? corpinos? brasier(?:es)? medias calcetin(?:es)? bikinis? mallas? guantes? gorras? gorros? sombreros?
    zapatos? zapatillas? sandalias? botas? botines ojotas? chanclas? tenis championes pantuflas? alpargatas? mocasin(?:es)? zuecos?
    '''.split()) + r')(?!\w)')
# En «Organizador de zapatos» o «Llavero zapatilla», lo que se vende es otra cosa. «Pack de 3 remeras» sí son remeras.
VARIAS_PRENDAS = re.compile(r'(?<!\w)(?:pack|par|set|kit|combo|lote|juego|conjunto|docena)(?: \w+)? de ')
NO_ES_LA_PRENDA = re.compile(r'(?<!\w)(?:de|del|para|con|porta|llaveros?|organizador(?:es)?|percher[oa]s?|perchas?|soportes?|iman(?:es)?|moldes?|hormas?|cajas?) (?:\w+ ){0,2}$')
USO_DE_PRENDA = re.compile(r'(?:para )?(?:vestir(?:se)?|calzarse)(?!\w)(?! (?:a )?(?:la|el|l[ao]s|al|un[ao]?|tu) )|(?:(?:para )?usar(?:l[ao]s?|se)? |sirven? )?(?:como|de) (?:un[ao]?s? )?$')


def nombra_una_prenda(texto):
    texto = VARIAS_PRENDAS.sub('', texto)
    prenda = ROPA_Y_CALZADO.search(texto)
    return bool(prenda) and not NO_ES_LA_PRENDA.search(texto[:prenda.start()])


def es_ropa_o_calzado(datos):
    """Solo si la ficha lo dice, en la categoría, el nombre o para qué sirve. Lo que guarda o cuelga ropa no es ropa."""
    categoria, nombre, uso = (re.sub(r'(?<!\w)ropa (?:de cama|blanca)(?!\w)', '', normalizar_busqueda(datos.get(clave, ''))).strip()
                              for clave in ('categoria', 'nombre', 'para_que_sirve'))
    if nombra_una_prenda(nombre) or any(nombra_una_prenda(tramo) for tramo in re.split(r'[>,;/|]', categoria)):
        return True
    # «Zapatos y remeras», solo, puede ser lo que guarda un organizador. «Usar como remera», «Ropa para entrenar» y «Vestir», no.
    prenda = ROPA_Y_CALZADO.search(uso)
    antes, despues = (uso[:prenda.start()], uso[prenda.end():]) if prenda else (uso, '')
    return bool(USO_DE_PRENDA.match(antes) or (prenda and not antes and re.match(r' (?:de|para) |\W*$', despues)))


def le_toca_por_categoria(categorias, datos, campos):
    """True o False si está claro; None si no se sabe.

    Está claro que sí cuando la ficha o la publicación usan el mismo nombre que la regla, solo o como
    tramo del camino: «Hogar > Macetas» es «Hogar». Que se parezca no alcanza.
    """
    if categorias == {'hecho a mano'}:
        # Es un programa de Amazon, no una categoría: lo dice la persona, y solo si fabrica.
        respuesta = normalizar_busqueda(datos.get('otro_hecho_a_mano', '')).strip()
        if respuesta == 'no' or datos.get('fabricado_o_reventa') == 'lo_revendo':
            return False
        return True if respuesta == 'si' else None
    escritas = datos.get('categoria', '') + ' > ' + campos.get('categoria', {}).get('valor', '')
    if categorias & {parte.strip() for parte in re.split(r'[>;/|]', normalizar_busqueda(escritas))}:
        return True
    # El talle se pide solo si la ficha dice que es ropa o calzado: si no dice nada, no se pregunta.
    if categorias <= {'ropa', 'calzado'} and not es_ropa_o_calzado(datos):
        return False
    return None


def elegir_por_categoria(reglas, datos, campos):
    """Si la categoría está clara, la regla vale como cualquier otra o se saca. Si no se sabe, queda con `categoria:` y solo avisa."""
    elegidas = []
    for regla in reglas:
        partes = regla['alcance'].split(' + ')
        nombres = [x.strip() for parte in partes if parte.startswith('categoria:') for x in parte[10:].split(';')]
        if nombres:
            categorias = {normalizar_busqueda(x) for x in nombres}
            toca = le_toca_por_categoria(categorias, datos, campos)
            if toca is False:
                continue
            if toca:
                resto = [parte for parte in partes if not parte.startswith('categoria:')]
                regla = dict(regla, alcance=' + '.join(resto) or 'todos', por_categoria='; '.join(nombres))
        elegidas.append(regla)
    return elegidas


def texto_de_categoria(parte):
    return " It applies only to: {}. If that isn't your case, skip it.".format(parte[10:].strip())


def clasificar(regla, hoy):
    if 'categoria:' in regla['alcance']:
        return 'AVISOS'
    if regla['tipo'] == 'palabra_con_prueba':
        return 'ERRORES'
    if regla['rige_desde'] and parsear_fecha(regla['rige_desde']) > hoy:
        return 'AVISOS'
    if regla['nivel'] == 'oficial' and regla['exigencia'] == 'obligatoria' and 'segun_la_categoria' not in regla['alcance']:
        return 'ERRORES'
    return 'AVISOS'


def nombre_simple(texto):
    """«Google (fichas gratis)» y «Google» son la misma página."""
    return normalizar_busqueda(re.sub(r'\s*\([^)]*\)', '', texto)).strip()


def lo_que_pide_la_pagina(regla, titulo, reglas):
    """La fila de esta página en la tabla por página del tema, si el tema trae una."""
    for _, encabezado, filas in tablas(leer_texto(regla['archivo'])):
        if encabezado[:2] == COLUMNAS[:2]:
            continue
        for _, valores in filas:
            if len(valores) > 1 and nombre_simple(valores[0]) == nombre_simple(titulo):
                texto = re.sub(r'\[([^\]]+)\]\([^)\s]+\)', r'\1', valores[1]).replace('`', '')
                dudosas = [r['id'] for r in reglas if r['nivel'] == 'sin_confirmar' and re.search(r'\b' + r['id'] + r'\b', texto)]
                duda = " We couldn't confirm on the official page: {}.".format(', '.join(dudosas)) if dudosas else ''
                return ' On {}: {}.'.format(valores[0], texto.rstrip('.')) + duda
    return ''


def detalle_regla(regla, hoy):
    texto = ' It applies to you because of the category: {}.'.format(regla['por_categoria']) if regla.get('por_categoria') else ''
    for parte in regla['alcance'].split(' + '):
        if parte.startswith('categoria:'):
            texto += texto_de_categoria(parte)
        elif parte == 'segun_la_categoria':
            texto += ' The limit changes with the category.'
    if regla.get('rige_desde') and parsear_fecha(regla['rige_desde']) > hoy:
        texto += " It isn't in force yet: it starts on {}.".format(regla['rige_desde'])
    dias = (hoy - parsear_fecha(regla['leido'])).days
    if dias > DIAS_LECTURA_VIEJA:
        texto += ' That reading is {} days old.'.format(dias)
    fuente = regla['fuente']
    link = re.match(r'^\[[^]]+\]\((.+)\)$', fuente)
    url = link.group(1) if link else fuente
    nivel = regla['nivel']
    if nivel == 'oficial':
        texto += ' Read on the official page on {}: {}'.format(regla['leido'], url)
    elif nivel == 'de_terceros':
        texto += ' This comes from another site, not from the platform: {}'.format(url)
    elif nivel == 'sin_confirmar':
        texto += " We couldn't confirm this on the official page. If your screen shows something different, go by your screen. {}".format(url)
    elif nivel == 'criterio_nuestro' and regla['carpeta'] == 'temas':
        # Un tema vale para todas las páginas: no se puede decir que esta no lo pide.
        texto += ' This is our own advice for every platform; yours may require it too.'
    elif nivel == 'criterio_nuestro':
        texto += " The platform doesn't require it; it's our recommendation."
    return texto


def detalle_manual(regla, mensaje=None):
    # El valor de una regla a_mano ya es una frase; en las demás es un número suelto y se muestra la regla.
    propio = regla['valor'] if regla['tipo'] == 'a_mano' else regla['regla']
    texto = (mensaje if mensaje is not None else propio).strip().rstrip('.') + '.'
    for parte in regla['alcance'].split(' + '):
        if parte.startswith('categoria:'):
            texto += texto_de_categoria(parte)
    rotulo = {'sin_confirmar': ' (unconfirmed)', 'de_terceros': ' (another site says so)', 'criterio_nuestro': ' (our recommendation)'}
    if regla['carpeta'] == 'temas':
        rotulo['criterio_nuestro'] = ' (our own advice for every platform)'
    return texto + rotulo.get(regla['nivel'], '')

def combinar_foto(bloque, fotos):
    foto = next((f for f in fotos if f.get('archivo') == bloque.get('archivo')), {}).copy()
    gravedad = {'real': 0, 'retocada_con_ia': 1, 'hecha_con_ia': 2}
    if gravedad.get(bloque.get('origen'), 0) > gravedad.get(foto.get('origen'), 0):
        foto['origen'] = bloque['origen']
    if bloque.get('persona_en_la_foto') == 'creada_con_ia':
        foto['persona_en_la_foto'] = 'creada_con_ia'
    return foto


def controlar_reglas(reglas, cab, validos, campos, fotos, fotos_ficha, medidas, args, hoy, conocidos, pagina, agregar):
    for r in reglas:
        tipo = r['tipo']
        if tipo in ('completar', 'freno') or r['nivel'] == 'no_publicado':
            continue
        if tipo == 'palabra_con_prueba' and r['campo'] == 'todos_los_textos':
            seleccion = textos_con_promesas(campos)
        else:
            seleccion = seleccionar_campos(r['campo'], campos)
        medibles = ['formato_de_dato', 'max_caracteres', 'min_caracteres', 'max_bytes', 'min_bytes', 'max_palabras', 'min_palabras']
        columna = 'titulo' if r['campo'] == 'todos_los_textos' else r['campo']
        if columna == 'titulo':
            medibles += ['texto_prohibido', 'palabra_con_prueba']
        if columna in ('titulo', 'codigo_propio', 'codigo_de_barras', 'codigo_fabricante') and tipo in medibles:
            for fila in campos.get('variantes', {}).get('tabla', []):
                seleccion.append(('variantes ' + fila.get('variante', ''), {'valor': fila.get(columna, '')}))
        if tipo == 'a_mano' or r['campo'] in ('planilla', 'cuenta'):
            dato = validos.get(r['campo'], '')
            if not seleccion and (r['campo'] in ('planilla', 'cuenta') or (r['carpeta'] == 'temas' and dato and dato not in ('propia', 'ninguno', 'no_aplica'))):
                seleccion = [(r['campo'], {})]
            for clave, bloque in seleccion:
                foto = combinar_foto(bloque, fotos)
                if corresponde(r, cab['pais'], validos, cab, foto):
                    agregar('PARA MIRAR A MANO', r['id'], r['campo'], detalle_manual(r))
            continue
        if tipo in ('min_cantidad', 'max_cantidad'):
            clave = r['campo']
            if clave not in ('foto', 'foto_secundaria', 'vineta', 'texto_alternativo', 'variantes', 'caracteristicas', 'etiquetas', 'video', 'foto_de_ambiente'):
                if seleccion and corresponde(r, cab['pais'], validos, cab):
                    agregar('PARA MIRAR A MANO', r['id'], r['campo'], detalle_manual(r))
                continue
            if clave in ('foto', 'foto_secundaria'):
                seleccion = [(k, v) for k, v in seleccion if re.fullmatch(r'foto_\d+', k)]
                cantidad = sum(not vacio(v.get('archivo', '')) for k, v in seleccion)
            elif clave in ('variantes', 'caracteristicas'):
                cantidad = len(campos.get(clave, {}).get('tabla', []))
            elif clave == 'etiquetas':
                cantidad = len([x for x in campos.get(clave, {}).get('valor', '').split(',') if x.strip()])
            elif clave in ('video', 'foto_de_ambiente'):
                cantidad = sum(1 for k in campos if re.fullmatch(clave + r'(?:_\d+)?', k))
            else:
                cantidad = len(seleccion)
            if not corresponde(r, cab['pais'], validos, cab):
                continue
            if tipo == 'min_cantidad' and cantidad == 0 and clave != 'foto':
                nombres = {'vineta': 'bullets', 'texto_alternativo': 'alt texts', 'variantes': 'variants', 'caracteristicas': 'characteristics', 'etiquetas': 'tags', 'video': 'videos', 'foto_secundaria': 'secondary photos'}
                agregar('PARA MIRAR A MANO', r['id'], r['campo'], detalle_manual(r, 'the listing has no {}. If you add them, there must be {} or more.'.format(nombres.get(clave, clave), r['valor'])))
                continue
            limite = Decimal(r['valor'].lstrip('<'))
            falla = cantidad < limite if tipo.startswith('min') else (cantidad >= limite if r['valor'].startswith('<') else cantidad > limite)
            if falla:
                diferencia = abs(Decimal(cantidad) - limite) + (1 if tipo.startswith('max') and r['valor'].startswith('<') else 0)
                instruccion = 'Add' if tipo.startswith('min') else 'Remove'
                descripcion = 'minimum' if tipo.startswith('min') else 'maximum'
                texto_limite = 'there must be fewer than {}'.format(limite) if r['valor'].startswith('<') else 'the {} is {}'.format(descripcion, limite)
                agregar(clasificar(r, hoy), r['id'], clave, 'there are {} and {}. {} {}.'.format(cantidad, texto_limite, instruccion, diferencia) + detalle_regla(r, hoy))
            continue
        if tipo == 'max_caracteres_total':
            seleccion = [(r['campo'], {'valor': ''.join(v.get('valor', '') for _, v in seleccion)})] if seleccion else []
        for clave, bloque in seleccion:
            if 'archivo' in bloque and vacio(bloque['archivo']):
                continue
            foto = combinar_foto(bloque, fotos)
            if not corresponde(r, cab['pais'], validos, cab, foto):
                continue
            texto = bloque.get('valor', '')
            mensajes = None
            if tipo.startswith('foto_'):
                mensajes = evaluar_regla_foto(tipo, r['valor'], medidas.get(clave, {})) if clave in medidas else None
                mensajes = [mensajes] if mensajes else ([] if mensajes == '' else None)
            elif tipo == 'palabra_con_prueba':
                partes = r['valor'].rsplit(' pide ', 1)
                respaldo = validos.get(partes[1], '').strip()
                respaldo_ok = bool(respaldo and respaldo.lower() not in ('no', 'si', 'sí', 'no_tiene', 'no_se_probo', 'ninguno', 'no_aplica', 'falta') and (not partes[1].startswith(('papel_', 'permiso_', 'prueba_')) or re.match(r'^s[ií]:\s*\S', respaldo, re.I)))
                mensajes = []
                if not respaldo_ok:
                    for palabra in lista(partes[0]) or []:
                        if buscar_termino(texto, palabra):
                            if termino_negado(texto, palabra):
                                agregar('AVISOS', r['id'], clave, 'The phrase {} is negated. Check the meaning.'.format(palabra) + detalle_regla(r, hoy))
                            else:
                                mensajes.append('The phrase {} has no backing in {}. Take it out or add the proof.'.format(palabra, partes[1]))
            elif tipo == 'aviso_ia':
                donde, contenido = r['valor'].split(':', 1)
                nombre, _, esperado = contenido.partition('=')
                aviso = bloque.get('aviso_ia', '')
                if donde == 'campo' and (campo_valido(nombre, conocidos) or campo_propio(nombre, pagina['campos'])):
                    presente = bool(esperado and normalizar_busqueda(esperado) in normalizar_busqueda(campos.get(nombre, {}).get('valor', '')))
                elif donde == 'archivo' and args.fotos:
                    try:
                        archivo = (Path(args.fotos).resolve() / bloque.get('archivo', '')).resolve()
                        archivo.relative_to(Path(args.fotos).resolve())
                        # Solo vale el valor: la propiedad puede estar y decir otra cosa.
                        marca = (esperado or nombre).encode('utf-8').lower()
                        datos = archivo.read_bytes().lower()
                        presente = marca in datos
                        if presente and nombre.lower() == 'digitalsourcetype':
                            # Las IA la escriben adentro del certificado C2PA, y Google la pide en los datos XMP.
                            if not any(marca in x for x in re.findall(rb'<x:xmpmeta.*?</x:xmpmeta>', datos, re.S)):
                                agregar('AVISOS', r['id'], clave, "The AI tag is there, but not in the usual place: it may be only in the C2PA certificate. We don't know whether that's enough. It's in fotos/pedidos_de_imagen.md, section 8." + detalle_regla(r, hoy))
                    except (OSError, ValueError):
                        presente = True
                        agregar('AVISOS', r['id'], clave, "The file couldn't be opened to check whether it has the AI disclosure." + detalle_regla(r, hoy))
                else:
                    if donde == 'pantalla':
                        presente = bool(aviso.strip())
                    elif donde == 'campo':
                        presente = nombre.lower() in aviso.lower()
                    else:
                        # Sin la foto a mano se mira la línea aviso_ia, que es obligatoria si hay una regla.
                        presente = nombre.lower() in aviso.lower() or bool(esperado and esperado.lower() in aviso.lower())
                        if presente:
                            agregar('AVISOS', r['id'], clave, "The photo file wasn't opened. Check whether it has the AI disclosure inside: {}.".format(contenido) + detalle_regla(r, hoy))
                lugares = {'archivo': 'in the photo file' if args.fotos else 'in the aviso_ia line and in the photo file', 'campo': 'in the field {}'.format(nombre), 'pantalla': 'on the screen'}
                pedido = '«{}»'.format(esperado) if donde == 'campo' and esperado else contenido
                mensajes = [] if presente else ['The AI disclosure is missing {}: {}. Add it.'.format(lugares.get(donde, donde), pedido)]
            else:
                if tipo == 'formato_de_dato' and texto.strip() == 'no_tiene':
                    mensajes = []
                elif ('archivo' in bloque or bloque.get('tabla')) and tipo in ('max_caracteres', 'min_caracteres', 'max_palabras', 'min_palabras', 'max_bytes', 'min_bytes', 'texto_prohibido', 'lista_de_valores', 'formato_de_dato'):
                    mensajes = None
                else:
                    mensajes = evaluar_texto_regla(tipo, r['valor'], texto, clave) if not vacio(texto) else []
                if tipo == 'max_caracteres' and texto and not mensajes:
                    unidades = len(normalizar_conteo(texto).encode('utf-16-le')) // 2
                    limite = Decimal(r['valor'].lstrip('<'))
                    if unidades > limite or (r['valor'].startswith('<') and unidades == limite):
                        agregar('AVISOS', r['id'], clave, 'has {} characters and fits, but some platforms count each emoji as 2 or more: that would make {} and the maximum is {}. Check it on your screen or take out the emoji.'.format(contar_caracteres(texto), unidades, r['valor']) + detalle_regla(r, hoy))
            if mensajes is None:
                if not tipo.startswith('foto_'):
                    agregar('PARA MIRAR A MANO', r['id'], r['campo'], detalle_manual(r))
            else:
                for mensaje in mensajes:
                    agregar(clasificar(r, hoy), r['id'], clave, mensaje + detalle_regla(r, hoy))


def controlar_fotos(campos, fotos, args, agregar):
    fotos_ficha = {f.get('archivo'): f for f in fotos}
    medidas = {}
    for clave, bloque in campos.items():
        if not clave.startswith('foto_') or 'archivo' not in bloque:
            continue
        if vacio(bloque['archivo']):
            continue
        original = fotos_ficha.get(bloque['archivo'])
        if not original:
            agregar('AVISOS', 'foto', clave, "The file isn't in the sheet. Check it.")
        else:
            if bloque.get('origen') != original.get('origen'):
                agregar('AVISOS', 'foto', clave, "The origin doesn't match the sheet. Check it.")
            if original.get('se_usa', '').startswith('no') or original.get('de_quien_es') == 'ajena':
                agregar('AVISOS', 'foto', clave, "The sheet says this photo isn't used or belongs to someone else. Check it.")
        if clave == 'foto_1':
            if bloque.get('origen') == 'hecha_con_ia' or (original and original.get('origen') == 'hecha_con_ia'):
                agregar('ERRORES', 'foto_1_real', clave, 'The main photo is made with AI. Use a real photo.')
            if 'render' in (bloque.get('que_muestra', '') + ' ' + (original or {}).get('que_muestra', '')).lower():
                agregar('AVISOS', 'foto_1_real', clave, "A rendering doesn't replace the real photo. Check it.")
        medida, avisos_foto = inspeccionar_foto(bloque['archivo'], bloque.get('medida', ''), args.fotos)
        medidas[clave] = medida
        for aviso in avisos_foto:
            agregar('AVISOS', 'foto', clave, aviso)
    return fotos_ficha, medidas


def controlar_foto_por_variante(reglas_pagina, cab, validos, campos, hoy, agregar):
    """Cada color o medida con su foto. La regla que lo pide se reconoce por cómo está escrita (formato_de_reglas.md, punto 3)."""
    piden = [r for r in reglas_pagina if r['tipo'] == 'a_mano' and r['nivel'] != 'no_publicado'
             and r['campo'] in ('foto', 'foto_1', 'foto_secundaria')
             and 'cuando:tiene_variantes' in r['alcance'].split(' + ') and 'categoria:' not in r['alcance']
             and any(buscar_termino(r['valor'], x) for x in ('por variante', 'per variant')) and corresponde(r, cab['pais'], validos, cab)]
    for fila in campos.get('variantes', {}).get('tabla', []):
        nombradas = re.findall(r'foto_\d+', fila.get('fotos', ''))
        if any(not vacio(campos.get(n, {}).get('archivo', '')) for n in nombradas):
            continue
        clave = 'variantes ' + fila.get('variante', '')
        for r in piden:
            agregar(clasificar(r, hoy), r['id'], clave, "This variant doesn't have its photo. Ask for it or take the variant off this platform." + detalle_regla(r, hoy))
        if nombradas and not piden:
            agregar('AVISOS', 'foto', clave, 'Its photo is still missing ({}). Ask for it.'.format(', '.join(nombradas)))


def leer_planilla(publicacion, para_importar):
    """Las filas de la planilla completada, que es la primera que nombra para_importar. None si no está o no se puede leer."""
    nombre = re.search(r'[\w.-]+\.(?:csv|tsv|txt)(?!\w)', para_importar, re.I)
    if not nombre:
        return None
    try:
        texto = leer_texto(Path(publicacion).parent / nombre.group())
        separador = max('\t;,', key=texto.split('\n', 1)[0].count)
        return list(csv.reader(io.StringIO(texto), delimiter=separador))
    except (OSError, UnicodeError, csv.Error):
        return None


def esta_en_la_planilla(link, planilla, columnas):
    """Si una celda de esas columnas trae el link, solo o en una lista con comas. Sin columnas conocidas, se mira toda la planilla."""
    encabezado = [x.strip().casefold() for x in planilla[0]] if planilla else []
    return any(link == celda.strip() or link in [x.strip() for x in celda.split(',')]
               for fila in planilla[1:] for i, celda in enumerate(fila)
               if not columnas or (i < len(encabezado) and encabezado[i] in columnas))


def controlar_link_de_fotos(reglas_pagina, cab, validos, campos, fotos, columnas, args, para_importar, hoy, faltantes, agregar):
    """Al importar, cada foto usada entra por su link. La regla que lo pide se reconoce por cómo está escrita (formato_de_reglas.md, punto 3)."""
    piden = [r for r in reglas_pagina if r['tipo'] == 'a_mano' and r['nivel'] != 'no_publicado'
             and r['campo'] in ('foto', 'foto_1', 'foto_secundaria')
             and 'cuando:se_importa' in r['alcance'].split(' + ')
             and any(buscar_termino(r['valor'], x) for x in ('link de la foto', 'link to the photo'))]
    fotos_ficha = {f.get('archivo'): f for f in fotos}
    planilla = leer_planilla(args.publicacion, para_importar) if piden else None
    de_fotos = set().union(*(nombres for campo, nombres in columnas.items() if re.fullmatch(r'foto_\d+', campo)))
    for r in piden:
        for clave, bloque in seleccionar_campos(r['campo'], campos):
            if vacio(bloque.get('archivo', '')) or not corresponde(r, cab['pais'], validos, cab, combinar_foto(bloque, fotos)):
                continue
            original = fotos_ficha.get(bloque['archivo'], {})
            link = original.get('link', '').strip() if original.get('estado') != 'FALTA' else ''
            if not re.fullmatch(r'https?://\S+', link):
                mensaje = "The link for {} is missing from the sheet's fotos table. Ask for it: the spreadsheet takes the link, not the file.".format(bloque['archivo'])
            elif planilla is None:
                agregar('AVISOS', r['id'], 'planilla', "The spreadsheet named in para_importar couldn't be opened. Check that each photo has its link there." + detalle_regla(r, hoy))
                continue
            else:
                # La principal va en su columna. Las demás, en cualquiera de fotos: la de un color es la principal de su fila.
                propias = de_fotos if re.fullmatch(r'foto_\d+', clave) and clave != 'foto_1' else columnas.get(clave)
                if esta_en_la_planilla(link, planilla, propias):
                    continue
                mensaje = "The link for {} is missing from the spreadsheet{}. It's in the sheet: copy it.".format(bloque['archivo'], ', column ' + ' or '.join(sorted(propias)) if propias else '')
            if r['exigencia'] == 'obligatoria' and 'categoria:' not in r['alcance']:
                faltantes.add('fotos')
                agregar('FALTA', r['id'], clave, mensaje + detalle_regla(r, hoy))
            else:
                agregar('AVISOS', r['id'], clave, mensaje + detalle_regla(r, hoy))


def mostrar_resultado(resultado, estado, cab, reglas, args):
    largos = {'max_caracteres', 'min_caracteres', 'max_palabras', 'min_palabras',
              'max_bytes', 'min_bytes', 'max_caracteres_total'}
    reglas_estrictas = {r['id'] for r in reglas if 'categoria:' not in r['alcance']
                        and (r['tipo'] in largos or
                             (r['tipo'] == 'completar' and r['exigencia'] == 'obligatoria'))}
    avisos_estrictos = [fila for seccion in ('AVISOS', 'FALTA')
                       for fila in resultado[seccion]
                       if fila[0] == 'largo' or fila[0] in reglas_estrictas]
    rechazo = bool(resultado['ERRORES'] or (args.estricto and avisos_estrictos))
    titulo = 'NO PASA' if rechazo else ('PASA CON AVISOS' if resultado['AVISOS'] else 'PASA')
    extra = ' · Not ready to paste yet' if not rechazo and estado != 'LISTA_PARA_PEGAR' else ''
    print('{} · {} · {} · {}{}'.format(titulo, cab['producto'], cab['pagina'], cab['pais'], extra))
    if resultado['ERRORES'] and estado == 'LISTA_PARA_PEGAR':
        print("Written status: {}. It isn't ready: the errors have to be corrected first.".format(cab['estado']))
    else:
        print('Written status: {}. Correct status: {}.'.format(cab['estado'], estado))
    for seccion, filas_resultado in resultado.items():
        if not filas_resultado:
            continue
        print('\n' + seccion)
        if seccion == 'PARA MIRAR A MANO':
            orden = {r['id']: r['exigencia'] != 'obligatoria' for r in reglas}
            filas_resultado.sort(key=lambda f: orden.get(f[0], True))
        for codigo, campo, mensaje in filas_resultado:
            print('[{}] {}: {}'.format(codigo, campo, mensaje))
    if args.estricto and avisos_estrictos:
        print('\nWarnings that keep it from passing in strict mode:')
        for codigo, campo, mensaje in avisos_estrictos:
            print('[{}] {}: {}'.format(codigo, campo, mensaje))
    if args.espera:
        motivos = {codigo for seccion in ('FRENOS', 'FALTA', 'ERRORES') for codigo, campo, mensaje in resultado[seccion]}
        if rechazo and args.espera in motivos:
            otros = motivos - {args.espera}
            print('\nThe expected reason was found.{}'.format(' Other reasons: ' + ', '.join(sorted(otros)) + '.' if otros else ''))
            return 0
        print("\nThe expected rejection wasn't found. {}".format('Reasons: ' + ', '.join(sorted(motivos)) + '.' if rechazo else 'The listing passed.'))
        return 1
    return 1 if rechazo else 0



def controlar_campos_vacios(datos, estados, variantes, campos, reglas_pagina, cab, validos, hoy, faltantes, agregar):
    obligatorios = set(OBLIGATORIOS['siempre'])
    if datos.get('fabricado_o_reventa') == 'lo_fabrico':
        obligatorios |= OBLIGATORIOS['fabrica']
    if datos.get('fabricado_o_reventa') == 'lo_fabrico' and datos.get('quien_lo_diseno') not in ('la_persona', '', 'FALTA'):
        obligatorios |= OBLIGATORIOS['ajeno']
    if datos.get('marcas_o_personajes', '').startswith('ajeno:'):
        obligatorios |= OBLIGATORIOS['marca_ajena']
    if datos.get('para_jugar') == 'si':
        obligatorios |= OBLIGATORIOS['juego']
    if datos.get('disponibilidad') == 'en_stock':
        obligatorios |= OBLIGATORIOS['stock']
    if datos.get('usos_con_riesgo') not in ('ninguno', '', 'FALTA', 'no_aplica'):
        obligatorios |= OBLIGATORIOS['riesgo']
    exigidos = {r['campo'] for r in reglas_pagina if r['tipo'] == 'completar' and r['exigencia'] == 'obligatoria' and corresponde(r, cab['pais'], validos, cab) and 'categoria:' not in r['alcance']}
    obligatorios |= OBLIGATORIOS['pagina'] & exigidos
    no_admiten_no_aplica = set('para_jugar marcas_o_personajes tiene_variantes usos_con_riesgo fabricado_o_reventa codigo_de_barras disponibilidad precio'.split()) | OBLIGATORIOS['fabrica'] | OBLIGATORIOS['ajeno'] | OBLIGATORIOS['marca_ajena'] | OBLIGATORIOS['juego'] | OBLIGATORIOS['stock'] | OBLIGATORIOS['riesgo']
    for clave in sorted(obligatorios):
        if clave not in datos or estados.get(clave) == 'FALTA' or datos.get(clave) in ('FALTA', '') or (clave in no_admiten_no_aplica and (estados.get(clave) == 'no_aplica' or datos.get(clave) == 'no_aplica')):
            faltantes.add(clave)
            agregar('FALTA', 'falta', clave, 'This required sheet fact is missing. Fill it in.')
    if datos.get('tiene_variantes') == 'si' and not variantes:
        faltantes.add('variantes')
        agregar('FALTA', 'falta', 'variantes', "The sheet's variant table is missing. Fill it in.")
    if any('FALTA' in fila.values() for fila in variantes):
        faltantes.add('variantes')
        agregar('FALTA', 'falta', 'variantes', "A fact is pending in the sheet's variant table. Fill it in.")
    requeridos = {'titulo', 'descripcion', 'foto_1'}
    if datos.get('tiene_variantes') == 'si':
        requeridos.add('variantes')
    for clave in sorted(requeridos):
        bloque = campos.get(clave, {})
        valor = bloque.get('archivo', '') if clave == 'foto_1' else (bloque.get('tabla', []) if clave == 'variantes' else bloque.get('valor', ''))
        if not valor or (isinstance(valor, str) and vacio(valor)):
            faltantes.add(clave)
            agregar('FALTA', 'falta', clave, 'This field is missing. Fill it in.')


def controlar_frenos(reglas, cab, titulo, validos, datos_freno, hoy, agregar):
    for r in reglas:
        if r['tipo'] == 'freno' and corresponde(r, cab['pais'], validos, cab) and es_freno(r, datos_freno):
            de_la_pagina = lo_que_pide_la_pagina(r, titulo, reglas) if r['carpeta'] == 'temas' and r['nivel'] == 'criterio_nuestro' else ''
            mensaje = r['regla'].rstrip('.') + '.' + (de_la_pagina or detalle_regla(r, hoy))
            agregar('AVISOS' if 'categoria:' in r['alcance'] else 'FRENOS', r['id'], r['campo'], mensaje)


def controlar_publicacion(args, hoy):
    resultado = {k: [] for k in ('FRENOS', 'FALTA', 'ERRORES', 'AVISOS', 'PARA MIRAR A MANO')}
    cab = {}
    def agregar(seccion, codigo, campo, mensaje):
        fila = (codigo, campo, mensaje)
        if seccion == 'PARA MIRAR A MANO' and any(anterior[0] == codigo for anterior in resultado[seccion]):
            return
        if fila not in resultado[seccion]:
            resultado[seccion].append(fila)
    try:
        cab, campos, secciones = leer_publicacion(leer_texto(args.publicacion))
        datos, estados, variantes, fotos = leer_ficha(leer_texto(args.ficha), cab['producto'])
        filas, paginas, avisos, errores = cargar_reglas(args.base)
        pagina = paginas.get(('paginas', cab['pagina']))
        reglas_pagina = [r for r in filas if r['carpeta'] == 'paginas' and r['nombre'] == cab['pagina']]
        temas = [r for r in filas if r['carpeta'] == 'temas']
        if not pagina or not reglas_pagina:
            raise ValueError('There are no rules for the platform «{}». Its file in paginas/ is missing or has no table.'.format(cab['pagina']))
        if cab['canal'] not in [s.strip() for s in pagina.get('canales', '').split(',')]:
            raise ValueError("The channel «{}» isn't one of this platform's. It must be: {}.".format(cab['canal'], pagina.get('canales', '')))
        if cab['pais'] not in [s.strip() for s in pagina.get('paises', '').split(',')] or cab['pais'] != datos.get('pais_de_venta'):
            raise ValueError("The listing's country is «{}». The sheet says «{}» and the platform works in: {}.".format(cab['pais'], datos.get('pais_de_venta', 'nada'), pagina.get('paises', '')))
        for clave, valores in {'estado': ('FRENADA', 'FALTA_UN_DATO_TUYO', 'LISTA_PARA_PEGAR'), 'forma_de_carga': ('pegar', 'importar'), 'textos_hechos_por': ('ia', 'persona', 'ia_y_persona')}.items():
            if cab[clave] not in valores:
                raise ValueError('In the header, {} says «{}». It must be: {}.'.format(clave, cab[clave], ', '.join(valores)))
        paginas_relevantes = {k: v for k, v in paginas.items()
                              if k == ('paginas', cab['pagina']) or k[0] == 'temas'}
        fallas = juntar_fallas_reglas(args.base, hoy, reglas_pagina + temas,
                                      paginas_relevantes, validar_fecha_leido=False)
        if fallas:
            raise ValueError('Some rules are badly written. Run --revisar-reglas.\n' + '\n'.join(fallas))
        if errores:
            relevantes = [e for e in errores if e.startswith('temas') or e.startswith('paginas/{}'.format(cab['pagina']))]
            if relevantes:
                raise ValueError('Some rules are badly written. Run --revisar-reglas.\n' + '\n'.join(relevantes))
    except (OSError, UnicodeError, ValueError) as exc:
        print('NO SE PUDO CONTROLAR · {} · {} · {}'.format(cab.get('producto', '?'), cab.get('pagina', '?'), cab.get('pais', '?')))
        if isinstance(exc, OSError):
            print("A file is missing or can't be read. Check the listing, the sheet, and the folders.")
            print('Example: python3 controlar.py PUBLICACION.md FICHA.md')
        else:
            print(str(exc))
        return 2
    reglas = reglas_pagina + temas
    ordenar_valores(datos, estados, agregar)
    if not temas:
        agregar('AVISOS', 'temas', 'temas', "The stops for permissions and toys weren't checked: there are no temas files.")
    estados_admitidos = {'lo_dijo_la_persona', 'leido_en_tu_publicacion', 'visto_en_la_foto', 'FALTA', 'no_aplica'}
    for clave, valor in list(estados.items()):
        if valor not in estados_admitidos:
            estados[clave] = 'FALTA'
            agregar('AVISOS', 'estado', clave, "This fact's status isn't recognized. It's treated as FALTA.")
    for nombre, filas in (('variantes', variantes), ('fotos', fotos)):
        for fila in filas:
            if fila.get('estado') not in estados_admitidos:
                fila['estado'] = 'FALTA'
                agregar('AVISOS', 'estado', nombre, "A row has an unknown status. It's treated as FALTA.")
    if cab['estado'] == 'FRENADA' and 'motivo_del_freno' not in secciones:
        agregar('AVISOS', 'motivo_del_freno', 'motivo_del_freno', 'The motivo_del_freno section is missing.')
    validos = {k: v for k, v in datos.items() if estados.get(k) not in ('FALTA', 'no_aplica') and v not in ('FALTA', 'no_aplica')}
    datos_freno = {k: ('FALTA' if estados.get(k) == 'FALTA' else
                       'no_aplica' if estados.get(k) == 'no_aplica' else v)
                   for k, v in datos.items()}
    reglas = elegir_por_categoria(reglas, validos, campos)
    reglas_pagina = [r for r in reglas if r['carpeta'] == 'paginas']
    faltantes = set()
    controlar_frenos(reglas, cab, pagina.get('titulo', ''), validos, datos_freno, hoy, agregar)
    if resultado['FRENOS']:
        estado = 'FRENADA'
        if cab['estado'] != 'FRENADA':
            agregar('ERRORES', 'estado', 'estado', "There's a stop. Change the status to FRENADA.")
        if cab['estado'] == 'FRENADA' and any(v.get('cantidad_textos') and not vacio(v.get('valor', '')) for v in campos.values()):
            agregar('ERRORES', 'estado', 'estado', 'A stopped listing has no texts to paste.')
    else:
        controlar_licencia(validos, agregar)
        controlar_campos_vacios(datos, estados, variantes, campos, reglas_pagina, cab, validos, hoy, faltantes, agregar)
        for r in reglas:
            if r['tipo'] != 'completar' or r['nivel'] == 'no_publicado':
                continue
            seleccion = seleccionar_campos(r['campo'], campos)
            if r['campo'] == 'texto_alternativo':
                seleccion = [('texto_alternativo_' + k[5:], campos.get('texto_alternativo_' + k[5:], {})) for k, v in campos.items() if re.fullmatch(r'foto_\d+', k) and not vacio(v.get('archivo', ''))]
            if not seleccion:
                seleccion = [(r['campo'], {})]
            for clave, bloque in seleccion:
                filas_variantes = campos.get('variantes', {}).get('tabla', [])
                if clave not in campos and clave in ('codigo_propio', 'codigo_de_barras', 'codigo_fabricante', 'precio', 'stock') and filas_variantes and all(not vacio(fila.get(clave, '')) for fila in filas_variantes):
                    continue
                foto = combinar_foto(bloque, fotos)
                if not corresponde(r, cab['pais'], validos, cab, foto):
                    continue
                if vacio(bloque.get('valor', bloque.get('archivo', ''))) and not bloque.get('tabla'):
                    if r['exigencia'] == 'obligatoria' and 'categoria:' not in r['alcance']:
                        faltantes.add(clave)
                        agregar('FALTA', r['id'], clave, "This field can't be left empty. Fill it in." + detalle_regla(r, hoy))
                    else:
                        agregar('AVISOS', r['id'], clave, 'This field is empty. Fill it in if it applies.' + detalle_regla(r, hoy))
        if any('FALTA' in fila.values() for fila in campos.get('variantes', {}).get('tabla', [])):
            faltantes.add('variantes')
            agregar('FALTA', 'falta', 'variantes', "There's a FALTA cell in the variant table. Fill it in.")
        controlar_link_de_fotos(reglas_pagina, cab, validos, campos, fotos, pagina['columnas'], args, secciones.get('para_importar', ''), hoy, faltantes, agregar)
        estado = 'FALTA_UN_DATO_TUYO' if faltantes else 'LISTA_PARA_PEGAR'
        jerarquia = {'FRENADA': 0, 'FALTA_UN_DATO_TUYO': 1, 'LISTA_PARA_PEGAR': 2}
        if jerarquia[cab['estado']] > jerarquia[estado]:
            agregar('ERRORES', 'estado', 'estado', 'The written status promises more than can be delivered. Change it.')
        elif jerarquia[cab['estado']] < jerarquia[estado]:
            agregar('AVISOS', 'estado', 'estado', "The written status is more cautious. Check whether there's another stop we don't see.")
        if cab['estado'] == 'FRENADA' and any(v.get('cantidad_textos') and not vacio(v.get('valor', '')) for v in campos.values()):
            agregar('ERRORES', 'estado', 'estado', 'A stopped listing has no texts to paste.')
        for clave in sorted(faltantes):
            if not re.search(r'(?<!\w)' + re.escape(clave) + r'(?!\w)', secciones.get('falta', '')):
                agregar('AVISOS', 'falta', clave, 'It still has to be noted in the falta section.')
        if cab['forma_de_carga'] == 'importar' and 'para_importar' not in secciones:
            agregar('AVISOS', 'para_importar', 'para_importar', 'The para_importar section is missing.')
        if cab['pagina'] not in [p.strip() for p in datos.get('paginas', '').split(',')]:
            agregar('AVISOS', 'paginas', 'pagina', "This platform isn't among the ones chosen in the sheet.")
        _, conocidos, _ = cargar_especificacion(args.base)
        for clave, bloque in campos.items():
            if not campo_valido(clave, conocidos) and not campo_propio(clave, pagina['campos']):
                agregar('AVISOS', 'campo_desconocido', clave, "This field name isn't on this platform's list. Only what applies to any field was checked.")
            if bloque.get('accion') == 'pegar' and not bloque.get('valor', '').strip():
                agregar('AVISOS', 'pegar', clave, 'The block has no text to copy.')
            elif bloque.get('valor') == 'FALTA' and clave not in faltantes:
                agregar('AVISOS', 'falta', clave, 'This non-required field says FALTA.')
            if bloque.get('cantidad_textos', 0) > 1:
                agregar('AVISOS', 'pegar', clave, "There's more than one text to copy. Only the first was checked.")
            m = re.search(r'(\d+).*?\b(caracteres|palabras|bytes)\b', bloque.get('largo', ''))
            if 'largo' in bloque and not m:
                agregar('AVISOS', 'largo', clave, 'The largo line is badly written. Correct it.')
            if m and bloque.get('valor'):
                texto = normalizar_conteo(bloque['valor'])
                cuenta = {'caracteres': contar_caracteres(texto), 'palabras': sum(any(c.isalnum() for c in p) for p in texto.split()), 'bytes': len(texto.encode('utf-8'))}[m.group(2)]
                if int(m.group(1)) != cuenta:
                    agregar('AVISOS', 'largo', clave, 'The correct length is {} {}. Correct it.'.format(cuenta, m.group(2)))
        fotos_ficha, medidas = controlar_fotos(campos, fotos, args, agregar)
        controlar_foto_por_variante(reglas_pagina, cab, validos, campos, hoy, agregar)
        excluidos = {r['campo'] for r in reglas if r['tipo'] == 'lista_de_valores' and r['nivel'] != 'no_publicado' and corresponde(r, cab['pais'], validos, cab) and campos.get(r['campo'], {}).get('valor') in (lista(r['valor']) or [])}
        formatos = {r['campo']: r['valor'] for r in reglas if r['tipo'] == 'formato_de_dato' and corresponde(r, cab['pais'], validos, cab)}
        for seccion, codigo, campo, mensaje in comparar_datos(campos, validos, variantes, campos.get('variantes', {}).get('tabla', []), excluidos, fotos, formatos):
            agregar(seccion, codigo, campo, mensaje)
        controlar_reglas(reglas, cab, validos, campos, fotos, fotos_ficha, medidas, args, hoy, conocidos, pagina, agregar)
    return mostrar_resultado(resultado, estado, cab, reglas, args)

class ArgumentosEnCastellano(argparse.ArgumentParser):
    def error(self, mensaje):
        self.exit(2, "The arguments weren't understood. Example: python3 controlar.py PUBLICACION.md FICHA.md [--fotos CARPETA] [--hoy 24-dic-2026] [--base CARPETA] [--espera CODIGO]\n")


def main():
    parser = ArgumentosEnCastellano(description='Check a listing or review the rules.')
    parser.add_argument('publicacion', nargs='?')
    parser.add_argument('ficha', nargs='?')
    parser.add_argument('--revisar-reglas', action='store_true')
    parser.add_argument('--base', type=Path, default=BASE_PREDETERMINADA)
    parser.add_argument('--fotos', type=Path)
    grupo = parser.add_mutually_exclusive_group()
    grupo.add_argument('--espera')
    grupo.add_argument('--estricto', action='store_true')
    parser.add_argument('--hoy')
    args = parser.parse_args()
    if args.revisar_reglas:
        if args.publicacion or args.ficha or args.fotos or args.espera or args.estricto: parser.error('incompatible arguments')
    elif not args.publicacion or not args.ficha:
        parser.error('files are missing')
    try:
        hoy = parsear_fecha(args.hoy) if args.hoy else date.today()
    except ValueError as exc:
        print('Wrong date for today: {}.'.format(exc))
        return 2
    return revisar_reglas(args.base, hoy) if args.revisar_reglas else controlar_publicacion(args, hoy)


if __name__ == '__main__':
    sys.exit(main())
