#!/bin/bash
# Control de privacidad. Frena si en la carpeta hay algo que no puede estar en un lugar público:
# mails, teléfonos, nombres de personas, rutas de una computadora, códigos internos, claves,
# marcas que no van, o el lugar donde se sacó una foto.
# Sale 0 si está todo bien y 1 si encontró algo o si falta la lista privada. Sin red.
#
#   PUBLICADABRA_LISTA_PRIVADA=/ruta/a/la/lista.txt bash tools/check_public.sh
#
# Dice el archivo, la línea y qué tipo de dato es. Nunca muestra el dato, porque lo que imprime
# puede terminar en un lugar público.
#
# Las palabras propias de quien mantiene el repositorio no van acá, tampoco cifradas, porque este
# archivo es público. Van en una lista aparte, fuera del repositorio, una por línea:
#   una palabra o frase    frena si aparece entera
#   *palabra               frena también si está adentro de otra palabra
#   re:patrón              frena si coincide el patrón, por ejemplo un código interno
#   # algo                 es una nota y no se busca
# Sin la lista, el control falla. La excepción es GitHub Actions: ahí la lista no está y se
# corren solo los controles generales.
if ! command -v python3 >/dev/null 2>&1; then
    printf '%s\n' 'No se encontró python3.'
    exit 1
fi
raiz=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd -P) || exit 1
export PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8 PYTHONUTF8=1
python3 - "$raiz" <<'PY'
import os
import pwd
import re
import sys
import unicodedata
from pathlib import Path

raiz = Path(sys.argv[1])
FOTOS = {'.jpg', '.jpeg', '.png', '.gif', '.webp'}

# Lo único que se acepta: el mail y el teléfono inventados de una publicación mala a propósito.
# Solo en ese archivo, y solo esas dos cosas. Van partidos para que este control no se frene solo.
M12 = 'ejemplos/malas/M12_promociones_y_contacto/P02_mercadolibre_argentina.md'
ACEPTADO = {(M12, 'mail', 'ventas' + '@' + 'example.com'), (M12, 'teléfono', '11 ' + '0000' + '-0000')}

# Nombres y apellidos comunes, escritos al revés para que este control no se frene solo.
# No están los que también son otra cosa, como Rosa, Marcos, Santiago o Romero.
NOMBRES = '''
nairda anairda erriuga nitsuga anitsuga otrebla ardnajela ordnajela oderfla aicila zeravla aerdna serdna
oinotna orutra zirtaeb zetineb onurb alimac olimac solrac nemrac anilorac ortsac ailicec rasec aidualc oidualc
leinad aleinad divad zaid ogeid zeugnimod odraude anele onailime euqirne otsenre nabetse leiuqeze odnucaf
ociredef epilef adnanref zednanref odnanref aicnerolf ocsicnarf leirbag aleirbag aicrag odrareg zenemig zemog
zelaznog olaznog aleicarg epuladaug omrelliug ovatsug zerreitug rotceh nanreh zednanreh oguh oicangi navi
emiaj reivaj refinnej acissej zenemij niuqaoj egroj esoj nauj anailuj ateiluj anirak arual odranoel zepol
anerol oznerol sacul aicul siul leunam olecram airam anairam onairam oiram atram anitram zenitram saitam
oiciruam onailimixam anidem aleacim leahcim leugim acinom ailatan salocin zitro racso olbap aicirtap aluap
ordep zerep zerimar nomar luar odracir otrebor ogirdor zeugirdor animor nebur zehcnas ardnas naitsabes oigres
aivlis aifos asos zeraus anasus aseret anitnelav airelav asenav zeuqzav acinorev rotciv retlaw mailliw anemix
adnaloy
'''.split()

def simple(texto):
    """En minúsculas y sin acentos."""
    partes = unicodedata.normalize('NFKD', texto)
    return ''.join(c for c in partes if not unicodedata.combining(c)).lower()

def palabras_enteras(lista):
    if not lista:
        return None
    cuerpo = '|'.join(re.escape(x).replace(r'\ ', r'[\s._-]*') for x in sorted(set(lista), key=len, reverse=True))
    return re.compile(r'(?<![a-z0-9])(?:' + cuerpo + r')(?![a-z0-9])')

COMUNES = palabras_enteras([x[::-1] for x in NOMBRES] + ['a' + 'na'])  # este se lee igual al revés
COMUNES_LARGOS = palabras_enteras([x[::-1] for x in NOMBRES if len(x) > 5])

# El nombre y el usuario de quien corre esto: salen de la computadora, no de este archivo.
GENERICOS = {'root', 'runner', 'ubuntu', 'admin', 'administrador', 'administrator', 'usuario', 'user',
             'invitado', 'guest', 'docker', 'nobody', 'github', 'actions', 'publicadabra', 'system'}
yo = pwd.getpwuid(os.getuid())
propias = {simple(yo.pw_name)} | set(re.findall(r'[a-z0-9]+', simple(yo.pw_gecos.split(',')[0])))
propias = sorted(x for x in propias if len(x) >= 5 and x not in GENERICOS and not x.isdigit())
PROPIAS = re.compile('|'.join(map(re.escape, propias))) if propias else None

def frenar(motivo):
    print('FRENADO. ' + motivo)
    sys.exit(1)

# La lista privada. Los mensajes de error no muestran la ruta ni lo que dice la lista.
VARIABLE = 'PUBLICADABRA_LISTA_PRIVADA'
en_github = os.environ.get('GITHUB_ACTIONS') == 'true'
ruta_lista = os.environ.get(VARIABLE, '').strip()
enteras, fragmentos, patrones = [], [], []
if ruta_lista:
    lista_privada = Path(ruta_lista).expanduser().resolve()
    if raiz == lista_privada or raiz in lista_privada.parents:
        frenar('La lista privada está adentro del repositorio. Muévela afuera y corre el control de nuevo.')
    try:
        renglones = lista_privada.read_text(encoding='utf-8-sig').splitlines()
    except (OSError, UnicodeError):
        frenar('No se pudo leer la lista privada que indica {}. Revisa la ruta.'.format(VARIABLE))
    for numero, renglon in enumerate(map(str.strip, renglones), 1):
        if not renglon or renglon.startswith('#'):
            continue
        if renglon.startswith('re:'):
            try:
                patrones.append(re.compile(renglon[3:]))
            except re.error:
                frenar('El patrón de la línea {} de la lista privada está mal escrito.'.format(numero))
        elif renglon.startswith('*'):
            fragmentos.append(re.sub(r'[^a-z0-9]', '', simple(renglon)))
            if len(fragmentos[-1]) < 3:
                frenar('En la línea {} de la lista privada, después del * van al menos tres letras.'.format(numero))
        else:
            enteras.append(simple(renglon))
    if not (enteras or fragmentos or patrones):
        frenar('La lista privada está vacía.')
elif not en_github:
    frenar('Falta la lista privada. Indica dónde está con {}, por ejemplo:\n'
           '  {}=/ruta/a/la/lista.txt bash tools/check_public.sh\n'
           'Si solo quieres proponer un cambio y no tienes la lista, manda tu propuesta: GitHub corre '
           'los controles generales.'.format(VARIABLE, VARIABLE))
PRIVADAS = palabras_enteras(enteras)

LINK = re.compile(r'''https?://[^\s<>"'`|)\]]+''')
MAIL = re.compile(r'[A-Za-z0-9._%+-]+\s?(?:@|\(at\)|\[at\])\s?[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}')
RUTA = re.compile(r'''/(?:Users|home)/[\w.-]+|[A-Za-z]:\\+Users\\|~/[\w.]|/private/(?:tmp|var)\b|/var/fold(?:ers)/|/Volumes/\w|file:/{2}''')
CLAVES = [re.compile(x) for x in (
    r'sk-[A-Za-z0-9_-]{16,}', r'(?:sk|pk|rk)_(?:live|test)_[A-Za-z0-9]{8,}', r'whsec_[A-Za-z0-9]{8,}',
    r'AIza[A-Za-z0-9_-]{20,}', r'gh[opsur]_[A-Za-z0-9]{16,}', r'github_pat_[A-Za-z0-9_]{16,}',
    r'(?:AKIA|ASIA)[A-Z0-9]{12,}', r'xox[a-z]-[A-Za-z0-9-]{8,}', r'shp(?:at|ca|pa|ss)_[A-Za-z0-9]{16,}',
    r'APP_USR-[A-Za-z0-9-]{8,}', r'EAA[A-Za-z0-9]{30,}', r'eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}',
    r'BEGIN [A-Z ]*PRIVATE KEY')]
CLAVE_ESCRITA = re.compile(r'''(?i)(?:password|passwd|contrase(?:ñ|n)a|api[_ -]?key|secret|token|clave)["'`*]*\s*[:=]\s*["'`]?([^\s"'`|,;]{8,})''')

TEL_LINK = re.compile(r'(?i)(?:wa\.me/|[?&]phone=|tel:)\+?\d{6,}')
TEL = re.compile(r'(?<![\w.,/#-])(\+?\(?\d[\d ().\-/]{5,}\d)(?![\w-])')
FECHA = re.compile(r'\d{4}[-/.]\d{1,2}[-/.]\d{1,2}|\d{1,2}[-/.]\d{1,2}[-/.]\d{2,4}')
MILES = re.compile(r'\d{1,3}(?:\.\d{3})+|\d{1,3}(?: \d{3})* 000')
ANIOS = re.compile(r'(?:19|20)\d\d ?[-/] ?(?:19|20)\d\d')

def es_telefono(t):
    cifras = re.sub(r'\D', '', t)
    if t.startswith('+'):
        return 8 <= len(cifras) <= 15
    if FECHA.fullmatch(t) or MILES.fullmatch(t) or ANIOS.fullmatch(t):
        return False
    grupos = re.findall(r'\d+', t)
    if len(grupos) == 1:
        # Con 13 cifras seguidas puede ser un código de barras: cuenta si empieza como un celular
        # de Argentina o de México.
        return len(cifras) in (10, 11) or (len(cifras) in (12, 13) and re.match(r'5[1-9]', cifras) is not None)
    return 8 <= len(cifras) <= 13 and all(len(g) <= 4 for g in grupos) and len(grupos[-1]) >= 3

# La dirección pública de este repositorio lleva el nombre de su cuenta: esa sí se acepta.
# Tiene que ser exacta; en cualquier otro lugar, el mismo nombre frena si está en la lista privada.
REPOSITORIO = re.compile(re.escape('https://github.com/pablodpavon/publicadabra') + r'(?![\w-])')

vistas = {}
def tiene_fragmento(palabra):
    """Si la palabra es, o tiene adentro, una de las que van con * en la lista privada."""
    if palabra not in vistas:
        vistas[palabra] = any(x in palabra for x in fragmentos)
    return vistas[palabra]

def mirar(texto, relativo, foto=False):
    """Devuelve los tipos de dato privado que hay en una línea."""
    tipos = set()
    texto = REPOSITORIO.sub(' ', texto)
    bajo = simple(texto)
    sin_links = LINK.sub(' ', texto)
    def anotar(tipo, dato):
        if (relativo, tipo, dato) not in ACEPTADO:
            tipos.add(tipo)
    for m in MAIL.finditer(texto):
        anotar('mail', m.group())
    if not foto:
        if TEL_LINK.search(texto):
            tipos.add('teléfono')
        for m in TEL.finditer(sin_links):
            if es_telefono(m.group(1)):
                anotar('teléfono', m.group(1))
        if any(x.search(sin_links) for x in patrones):
            tipos.add('código interno')
    comunes = COMUNES_LARGOS if foto else COMUNES
    if any(x and x.search(bajo) for x in (comunes, PROPIAS, PRIVADAS)):
        tipos.add('nombre de persona o palabra privada')
    if RUTA.search(LINK.sub(' ', texto)):
        tipos.add('ruta de una computadora')
    if any(x.search(texto) for x in CLAVES) or any(
            re.search(r'\d', v) and re.search(r'[A-Za-z]', v) and v[0] not in '$<{('
            for v in CLAVE_ESCRITA.findall(texto)):
        tipos.add('clave')
    tokens = re.findall(r'[a-z0-9]+', bajo)
    if any(tiene_fragmento(t) for t in tokens) or any(a + b in fragmentos for a, b in zip(tokens, tokens[1:])):
        tipos.add('marca o empresa que no va')
    return tipos

def leer(crudo):
    if crudo[:2] in (b'\xff\xfe', b'\xfe\xff'):
        return crudo.decode('utf-16')
    if b'\0' in crudo:
        raise UnicodeError
    return crudo.decode('utf-8-sig')

# La marca con la que una foto guarda dónde se sacó (GPS), en los dos órdenes posibles.
GPS = (b'\x88\x25\x00\x04\x00\x00\x00\x01', b'\x25\x88\x04\x00\x01\x00\x00\x00')

hallazgos, mirados, sin_link = [], 0, set()
for carpeta, subcarpetas, nombres in os.walk(str(raiz)):
    # dist/ la arma tools/paquetes.sh con archivos de skills/, que ya se miran acá, y .gitignore no deja subirla.
    fuera = {'.git', '__pycache__'} | ({'dist'} if Path(carpeta) == raiz else set())
    subcarpetas[:] = sorted(x for x in subcarpetas if x not in fuera)
    for nombre in sorted(nombres + [x for x in subcarpetas if os.path.islink(os.path.join(carpeta, x))]):
        archivo = Path(carpeta) / nombre
        relativo = archivo.relative_to(raiz).as_posix()
        # .DS_Store y __pycache__ los crea la computadora y .gitignore no deja subirlos.
        if relativo == '.git' or nombre == '.DS_Store':
            continue
        mirados += 1
        en_nombre = mirar(relativo, relativo)
        # Si el dato está en el nombre, tampoco se muestra el nombre.
        visible = relativo
        if en_nombre:
            padre = archivo.parent.relative_to(raiz).as_posix()
            visible = 'un archivo de ' + ('la carpeta principal' if padre == '.' or mirar(padre, padre) else padre + '/')
            hallazgos += [(visible, 'nombre del archivo', t) for t in sorted(en_nombre)]
        if archivo.is_symlink():
            hallazgos.append((visible, 'archivo', 'acceso directo a otra carpeta: poné el archivo real'))
            continue
        try:
            crudo = archivo.read_bytes()
        except OSError:
            hallazgos.append((visible, 'archivo', 'no se pudo abrir'))
            continue
        if archivo.suffix.lower() in FOTOS:
            tipos = set()
            for tira in re.findall(rb'[\x20-\x7e]{6,}', crudo):
                tipos |= mirar(tira.decode('ascii'), relativo, foto=True)
            if any(x in crudo for x in GPS):
                tipos.add('lugar donde se sacó la foto')
            hallazgos += [(visible, 'adentro de la foto', t) for t in sorted(tipos)]
            continue
        try:
            texto = leer(crudo)
        except UnicodeError:
            hallazgos.append((visible, 'archivo', 'no es texto ni foto: este control no lo puede leer'))
            continue
        if 'LINK_DEL_REPOSITORIO' in texto and not relativo.startswith('tools/'):
            sin_link.add(relativo)
        for numero, linea in enumerate(texto.splitlines(), 1):
            hallazgos += [(visible, 'línea {}'.format(numero), t) for t in sorted(mirar(linea, relativo))]

if not ruta_lista:
    print('AVISO: control general, sin la lista privada. De los nombres, se buscaron los comunes y el de esta computadora.')
if sin_link:
    print('AVISO: falta poner el link del repositorio en {}.'.format(', '.join(sorted(sin_link))))
if hallazgos:
    print('FRENADO. No se puede subir. Encontrado en {} lugares:'.format(len(hallazgos)))
    for visible, donde, tipo in hallazgos:
        print('- {}, {}: {}'.format(visible, donde, tipo))
    print('No repitas el dato en un aviso público.')
    sys.exit(1)
print('TODO BIEN. {} archivos mirados, ningún dato privado.'.format(mirados))
PY
