#!/usr/bin/env python3
import argparse
import datetime
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'skills' / 'publicadabra' / 'control'))
import controlar


def argumentos():
    parser = argparse.ArgumentParser(description='Lista las reglas que necesitan revisión.')
    parser.add_argument('--base', type=Path, default=controlar.BASE_PREDETERMINADA)
    parser.add_argument('--hoy', help='Fecha de hoy, por ejemplo 24-dic-2026')
    parser.add_argument('--pagina', help='Nombre del archivo de la página o tema, sin .md')
    parser.add_argument('--dias', type=int, default=60, help='Días después de los cuales toca revisar')
    parser.add_argument('--todas', action='store_true', help='Mostrar todas las reglas con fuente')
    return parser.parse_args()


def fecha_de_fila(fila, columna):
    valor = fila[columna]
    try:
        return controlar.parsear_fecha(valor)
    except ValueError:
        print('{}:{}: {}: fecha {} inválida: {}. Se esperaba, por ejemplo, 24-dic-2026.'.format(
            str(Path(fila['archivo'].parent.name) / fila['archivo'].name), fila['linea'],
            fila['id'], columna, valor or '(vacía)'))
        return None


def detalle(fila):
    return '{} | {} | {} | {} | {} | {}'.format(
        fila['id'], fila['archivo'].stem, fila['campo'], fila['nivel'],
        fila['rotulo'], fila['fuente'])


def listar_antiguedad(filas, hoy, dias, todas):
    print('\nReglas por antigüedad')
    propias = [fila for fila in filas if fila['nivel'] == 'criterio_nuestro']
    fechas = []
    for fila in filas:
        fecha = fecha_de_fila(fila, 'leido')
        if fecha is not None and fila['nivel'] != 'criterio_nuestro':
            fechas.append((fecha, fila))
    vencidas = sum((hoy - fecha).days > dias for fecha, _ in fechas)
    print('Total de reglas: {}. Para revisar por antigüedad: {}. Criterio nuestro, sin fuente que releer: {}.'.format(
        len(filas), vencidas, len(propias)))
    seleccion = [(fecha, fila) for fecha, fila in fechas
                 if todas or (hoy - fecha).days > dias]
    seleccion.sort(key=lambda item: (item[0], str(item[1]['archivo']), item[1]['linea']))
    for fecha, fila in seleccion:
        marca = ' | La abre una persona' if fila['rotulo'] == 'la_abre_una_persona' else ''
        print('{} días | {}{}'.format((hoy - fecha).days, detalle(fila), marca))
    if not seleccion:
        print('No hay reglas para mostrar.')


def listar_cambios(filas, hoy):
    print('\nCambios anunciados')
    cambios = []
    for fila in filas:
        if fila['rige_desde']:
            fecha = fecha_de_fila(fila, 'rige_desde')
            if fecha is not None:
                cambios.append((fecha, fila))
    cambios.sort(key=lambda item: (abs((item[0] - hoy).days), item[0], str(item[1]['archivo']), item[1]['linea']))
    for fecha, fila in cambios:
        diferencia = (fecha - hoy).days
        if diferencia > 0:
            situacion = 'Faltan {} días'.format(diferencia)
        else:
            situacion = 'Ya rige. Vaciá rige_desde y revisá si quedó una fila vieja del mismo campo'
        print('{} | {} | {}'.format(fila['rige_desde'], situacion, detalle(fila)))
    if not cambios:
        print('No hay cambios anunciados para mostrar.')


def main():
    args = argumentos()
    if args.dias < 0:
        print('La cantidad de días no puede ser negativa.', file=sys.stderr)
        return 2
    try:
        hoy = controlar.parsear_fecha(args.hoy) if args.hoy else datetime.date.today()
    except ValueError:
        print('La fecha de hoy es inválida. Usá, por ejemplo, 24-dic-2026.', file=sys.stderr)
        return 2
    try:
        filas, paginas, avisos, errores = controlar.cargar_reglas(args.base)
    except (OSError, UnicodeError, ValueError) as error:
        print('No se pudieron leer las reglas: {}'.format(error), file=sys.stderr)
        return 2
    for aviso in avisos:
        print(aviso)
    if errores:
        for error in errores:
            print(error, file=sys.stderr)
        return 2
    if args.pagina:
        nombre = args.pagina
        if nombre.endswith('.md'):
            nombre = nombre[:-3]
        conocidas = sorted(clave[1] for clave in paginas)
        if nombre not in conocidas:
            print('No hay ninguna página ni tema que se llame {}. Hay: {}.'.format(nombre, ', '.join(conocidas) or 'ninguna'), file=sys.stderr)
            return 2
        filas = [fila for fila in filas if fila['archivo'].stem == nombre]
    listar_antiguedad(filas, hoy, args.dias, args.todas)
    listar_cambios(filas, hoy)
    return 0


if __name__ == '__main__':
    sys.exit(main())
