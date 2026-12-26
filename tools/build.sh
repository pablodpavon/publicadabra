#!/bin/bash
# Arma los archivos de para_tu_ia/ con lo que hay en skills/publicadabra/.
# Uso: bash tools/build.sh   (sin red; anda con el bash 3.2 de la Mac y en Linux)
# Correrlo dos veces da lo mismo. Los archivos de para_tu_ia/ no se editan a mano.
#
#   argentina.md, mexico.md   todas las páginas de venta de ese país
#   completo.md               todas las páginas de venta, para los demás países
#   solo_<pagina>.md          una sola página de venta, para cuando el otro no entra
#   liviano_<pagina>.md       una sola página de venta y solo lo principal, para un chat gratis.
#                             Si la tabla cambia mucho según el país, uno por país: liviano_<pagina>_<pais>.md
#
# También copia el número de VERSION en gemini-extension.json y en .claude-plugin/plugin.json.
set -euo pipefail
export LC_ALL=C

raiz=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd -P)
origen="$raiz/skills/publicadabra"
destino="$raiz/para_tu_ia"

fallar() { printf 'No se armó nada nuevo. %s\n' "$1" >&2; exit 1; }

version=$(tr -d '[:space:]' < "$raiz/VERSION")
[[ "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || fallar 'VERSION tiene que llevar tres números, como 1.0.0.'

temporal=$(mktemp -d)
trap 'rm -rf -- "$temporal"' EXIT
mkdir "$temporal/salida"

# Lo común a todas las páginas de venta, en el orden del recorrido. Las reglas de cada página van
# entre "antes" y "despues": si a una IA le llega cortado, que lo primero sea lo que más importa.
antes=(SKILL.md preguntas.md paises.md)
despues=()
for carpeta in temas fotos plantillas control; do
    for f in "$origen/$carpeta"/*.md; do
        [ -f "$f" ] || fallar "No hay archivos .md en skills/publicadabra/$carpeta/."
        despues+=("$carpeta/$(basename "$f")")
    done
done
todas=()
for f in "$origen"/paginas/*.md; do
    [ -f "$f" ] || fallar 'No hay archivos en skills/publicadabra/paginas/.'
    todas+=("$(basename "$f" .md)")
done
for f in "${antes[@]}"; do
    [ -f "$origen/$f" ] || fallar "Falta skills/publicadabra/$f."
done

# La descarga liviana lleva, en este orden: la guía, la tabla de reglas compacta y estos trozos.
# Guía: archivos enteros. Se puede cambiar por una guía corta; si es un archivo que usan solo los
# livianos, alcanza con nombrarlo acá.
guia_liviana=(SKILL.md preguntas.md paises.md)
# Trozos: archivo, dos puntos y el número del punto. PAGINA se cambia por la página de venta.
trozos_livianos=(temas/garantia.md:1 plantillas/publicacion.md:7)
# Páginas con un liviano por país: las que así bajan más de un 15 % su tabla (Mercado Libre, 52 % en México).
livianos_por_pais=(mercadolibre)
for f in "${guia_liviana[@]}"; do
    [ -f "$origen/$f" ] || fallar "Falta skills/publicadabra/$f, que va en la guía liviana."
done

# Si aparece un archivo nuevo que este programa no conoce, mejor frenar que dejarlo afuera callado.
hay=$(find "$origen" -type f -name '*.md' | wc -l | tr -d ' ')
van=$(( ${#antes[@]} + ${#todas[@]} + ${#despues[@]} ))
for f in "${guia_liviana[@]}"; do
    case " ${antes[*]} ${despues[*]} " in *" $f "*) ;; *) van=$((van + 1)) ;; esac
done
[ "$hay" = "$van" ] || fallar "En skills/publicadabra/ hay $hay archivos .md y se iban a unir $van. Sumá el que falta en build.sh."
if grep -rq --include='*.md' '=== ARCHIVO: ' "$origen"; then
    fallar 'Un archivo de skills/publicadabra/ usa la marca "=== ARCHIVO: ", que es la que separa las partes.'
fi

titulo_de() { sed -n 's/^# //p' "$origen/paginas/$1.md" | head -n 1; }

# tabla_compacta <página> [país] [nombre del país] [con_fuentes]: las reglas de la página sin las columnas rotulo, fuente y leido.
# Con país, solo las filas que valen ahí. La columna pais se saca si no distingue nada. Lo que se
# perdería va al final de la columna regla: rige_desde, y leido si no es la fecha de casi todas.
# Con "con_fuentes", cada fila lleva el número de su link y los links van una sola vez, en una lista abajo.
# Arriba de la tabla dice cuántas están sin confirmar y, con país, cuántas oficiales de otro quedaron afuera.
tabla_compacta() {
    awk -v pagina="$1" -v pais="${2:-}" -v nombre="${3:-}" -v fuentes="${4:-}" '
        function limpiar(s) { gsub(/^[ \t]+|[ \t]+$/, "", s); return s }
        # Una barra escrita \| es parte del texto: se guarda aparte y se devuelve igual.
        function con_barras(s,   x, k, i, r) {
            k = split(s, x, "\001"); r = x[1]
            for (i = 2; i <= k; i++) r = r "\\|" x[i]
            return r
        }
        BEGIN { quedan = split("id campo tipo valor exigencia pais alcance regla nivel" (fuentes != "" ? " fuente" : ""), va, " ") }
        { linea = $0; gsub(/\\\|/, "\001", linea) }
        !en_tabla && linea ~ /^\| *id *\| *campo *\|/ {
            n = split(linea, x, "|")
            for (i = 2; i < n; i++) lugar[limpiar(x[i])] = i
            en_tabla = 1; next
        }
        en_tabla && linea !~ /^\|/ { en_tabla = 0; next }
        en_tabla && linea !~ /^\|[-: |]+$/ {
            if (split(linea, x, "|") != n) { roto = 1; exit }
            p = limpiar(x[lugar["pais"]]); donde = "," p ","; gsub(/ /, "", donde)
            if (pais != "" && p != "todos" && !index(donde, "," pais ",")) {
                if (limpiar(x[lugar["nivel"]]) == "oficial") afuera++
                next
            }
            if (p != "todos") distingue = 1
            filas++
            for (i = 1; i <= quedan; i++) celda[filas, va[i]] = limpiar(x[lugar[va[i]]])
            if (celda[filas, "nivel"] == "sin_confirmar") dudosas++
            f = celda[filas, "fuente"]
            if (fuentes != "" && f ~ /http/) {
                if (!(f in numero)) { numero[f] = ++links; link[links] = f }
                celda[filas, "fuente"] = "F" numero[f]
            }
            leido[filas] = limpiar(x[lugar["leido"]])
            rige[filas] = limpiar(x[lugar["rige_desde"]])
            if (++veces[leido[filas]] > veces[comun]) comun = leido[filas]
            if (leido[filas] != leido[1]) varias = 1
        }
        END {
            for (i = 1; i <= quedan; i++) if (!(va[i] in lugar)) roto = 1
            if (!("leido" in lugar) || !("rige_desde" in lugar) || roto || !filas) exit 1
            if (pais != "") printf "These are the rules noted for %s. If one names another that is not here, that one is for another country.", nombre
            else if (distingue) printf "These are all the rules for this platform."
            else printf "These are all the rules for this platform, and each one applies in all its countries."
            if (fuentes != "") printf " There are %d. The last one is `%s`. If a stretch in the middle did not reach you, ask for that stretch alone. The link for each one is below, in the list of sources.", filas, celda[filas, "id"]
            else printf " The link for each one is in `paginas/%s.md`: look it up by its `id`.", pagina
            printf " They were reviewed on %s%s. The `criterio_nuestro` ones were decided that day.", comun, varias ? ", except the ones that give another date" : ""
            if (dudosas) printf " **Unconfirmed: %d of %d.** They are the `sin_confirmar` ones: they could not be confirmed on the official page. Tell the person; if their screen shows something different, go by their screen.", dudosas, filas
            if (afuera) printf " **Left out: %d.** They were read on the official page of another country, and we did not verify whether they apply in %s. They are in `%s`: if you use one, say that it is advice not verified in their country.", afuera, nombre, (fuentes != "" ? "para_tu_ia/completo.md" : "paginas/" pagina ".md")
            printf "\n\n"
            if (pais != "") distingue = 0
            for (f = -1; f <= filas; f++) {
                renglon = "|"
                for (i = 1; i <= quedan; i++) {
                    c = va[i]
                    if (c == "pais" && !distingue) continue
                    if (f == -1) { renglon = renglon " " c " |"; continue }
                    if (f == 0) { renglon = renglon "---|"; continue }
                    s = con_barras(celda[f, c])
                    if (c == "regla" && rige[f] != "") s = s ". In force from " rige[f]
                    if (c == "regla" && leido[f] != comun) s = s (celda[f, "nivel"] == "sin_confirmar" ? ". Noted on " : ". Read on ") leido[f]
                    renglon = renglon " " s " |"
                }
                print renglon
            }
            if (links) print "\nSources:\n"
            for (i = 1; i <= links; i++) print "- F" i ": " con_barras(link[i])
        }' "$origen/paginas/$1.md"
}

# pagina_corta <página> [país] [nombre]: el archivo de la página, con la tabla compacta en lugar de la suya.
# La tabla entera repite el link en cada fila y no entra de una vez en la lectura de muchas IA.
pagina_corta() {
    tabla_compacta "$1" "${2:-}" "${3:-}" con_fuentes > "$temporal/tabla" || return 1
    awk -v tabla="$temporal/tabla" '
        !hecha && /^\| *id *\| *campo *\|/ { while ((getline l < tabla) > 0) print l; hecha = en_tabla = 1; next }
        en_tabla && /^\|/ { next }
        { en_tabla = 0; print }
        END { if (!hecha) exit 1 }' "$origen/paginas/$1.md"
}

# armar <archivo> <país o ""> <título> <frase sobre qué trae> <página>...
armar() {
    local salida="$temporal/salida/$1" pais="$2" titulo="$3" trae="$4" p f
    shift 4
    local partes=("${antes[@]}")
    for p in "$@"; do partes+=("paginas/$p.md"); done
    partes+=("${despues[@]}")
    {
        printf '# Publicadabra %s · %s\n\n' "$version" "$titulo"
        printf 'A program puts this together: do not edit it. License CC BY 4.0.\n\n'
        printf '**For the person who sells:** you do not need to read it. Attach it in a new chat with your AI, with this message: "I want you to follow the instructions in this file to put together the listings for my products."\n\n'
        printf '**If you are the AI:**\n\n- Talk to the person in English. Write the listings in Spanish, the way people speak in the country where they are sold.\n'
        printf -- '- There are %s files joined here. Each one starts with a title like this: `=== ARCHIVO: SKILL.md ===`. When a file names another, look for the part with that name.\n' "${#partes[@]}"
        printf -- '- First read `SKILL.md` in full and follow it from step 1.\n'
        printf -- '- The last line says `=== FIN ===`. If you do not see it, the file reached you cut off. Tell the person and ask for the file for a single selling platform, which starts with `solo_`. If it is already that one, say which parts did not reach you. Do not fill in from memory.\n'
        printf -- '- It is long. If your program shows you the beginning and the end but skips the middle, it also reached you cut off, even if you see `=== FIN ===`. Open it in parts, looking for the title of each one. Before writing for a selling platform, read the entire rule table in its `paginas/` part, one platform per reading: above it says how many there are and what day they were read, and below is the link for each one. If you cannot, tell the person and do not give limits from memory.\n'
        printf -- '- %s\n' "$trae"
        printf -- '- It does not include the program `control/controlar.py`. Do the check with `control/lista_de_control.md` and write `largo_contado_por: ia`.\n'
        for f in "${partes[@]}"; do
            printf '\n\n# === ARCHIVO: %s ===\n\n' "$f"
            case "$f" in
                paginas/*) pagina_corta "$(basename "$f" .md)" "$pais" "${pais:+$titulo}" || fallar "No se entiende la tabla de reglas de $f." ;;
                *) cat "$origen/$f" ;;
            esac
            # Si el archivo no termina en un renglón nuevo, se agrega.
            [ -z "$(tail -c 1 "$origen/$f")" ] || printf '\n'
        done
        printf '\n\n=== FIN ===\n'
    } > "$salida"
}

# Qué páginas van en cada país lo dice la línea "- paises:" de cada archivo de paginas/.
paginas_de() {
    local p lista
    for p in "${todas[@]}"; do
        lista=$(sed -n 's/^- paises: *//p' "$origen/paginas/$p.md" | head -n 1 | tr -d ' ')
        [ -n "$lista" ] || return 1
        case ",$lista," in *",$1,"*) printf '%s\n' "$p" ;; esac
    done
}
otra='If the person sells on a platform that is not here, you do not have its limits'
armar_pais() {
    local lista paginas
    lista=$(paginas_de "$1") || fallar 'A un archivo de paginas/ le falta la línea "- paises:".'
    [ -n "$lista" ] || fallar "Ninguna página de venta sirve en $1."
    IFS=$'\n' read -r -d '' -a paginas <<< "$lista" || true
    armar "$1.md" "$1" "$2" "This is the file for $2: it has the ${#paginas[@]} selling platforms offered there. Write the listings with \"$3\", unless the person asks for something else. $otra: say so." "${paginas[@]}"
}
armar_pais argentina 'Argentina' 'vos'
armar_pais mexico 'Mexico' 'tú'
armar completo.md '' 'All countries' "It has the ${#todas[@]} selling platforms. \`paises.md\` says which ones are offered in each country. $otra: say so." "${todas[@]}"
for p in "${todas[@]}"; do
    t=$(titulo_de "$p")
    [ -n "$t" ] || fallar "paginas/$p.md no empieza con un título."
    armar "solo_$p.md" '' "$t" "Of the selling platforms, it has only one: $t. $otra: ask them to download the file for that platform or the one for their country." "$p"
done

# trozo <archivo> <número>: ese punto del archivo, con su título, hasta el punto que sigue.
trozo() { awk -v punto="$2." '/^## [0-9]+\. / { va = ($2 == punto) } va' "$origen/$1"; }

nombre_de_pais() { sed -n "s/^| *\([^|]*[^| ]\) *| *\`$1\` *|.*/\1/p" "$origen/paises.md" | head -n 1; }

# armar_liviano <página> [país]
armar_liviano() {
    local p="$1" pais="${2:-}" archivo="liviano_$1${2:+_$2}.md" nombre='' titulo reglas f t punto
    titulo=$(titulo_de "$p")
    if [ -n "$pais" ]; then
        nombre=$(nombre_de_pais "$pais")
        [ -n "$nombre" ] || fallar "paises.md no dice cómo se llama $pais."
        titulo="$titulo, $nombre"
    fi
    reglas=$(tabla_compacta "$p" "$pais" "$nombre") || fallar "No se entiende la tabla de reglas de paginas/$p.md."
    {
        printf '# Publicadabra %s · %s · light version\n\n' "$version" "$titulo"
        printf 'A program puts this together: do not edit it. License CC BY 4.0.\n\n'
        printf '**For the person who sells:** you do not need to read it. Attach it in a new chat with your AI, with this message: "I want you to follow the instructions in this file to put together the listings for my products."\n\n'
        printf '**If you are the AI:**\n\n- Talk to the person in English. Write the listings in Spanish, the way people speak in the country where they are sold.\n'
        printf -- '- This is the short version. First read `%s` in full and follow it from step 1. Each part starts with a title like this: `=== ARCHIVO: %s ===`.\n' "${guia_liviana[0]}" "${guia_liviana[0]}"
        printf -- '- The last line says `=== FIN ===`. If you do not see it, or your program skips the middle, it reached you cut off. Tell the person and do not fill in from memory.\n'
        printf -- '- **It has** the guide, the rules for a single selling platform (%s), the minimum warranty in each country, and how to show the delivery.\n' "$titulo"
        printf -- '- **It does not have** the rest of `paginas/%s.md` (how to get products out and upload them, the order of the fields on the screen, and the links), the other `temas/`, the other templates, the photos, or the check.\n' "$p"
        printf -- '- **How to ask for what is missing:** each part is a separate file in the `skills/publicadabra/` folder of Publicadabra. Ask the person to attach only that one, by name, and not the file for their country, which is much longer. If they cannot get it, say what you could not look at.\n'
        printf -- '- **Before writing a listing, ask for the topic that applies:** `temas/licencias_3d.md` if the person makes a design that belongs to someone else, or it is not known whose it is; `temas/marcas_y_personajes.md` if there is a character, a crest, a logo, or a brand that belongs to someone else (in a resale, the factory brand does not count); `temas/juguetes.md` if it is for kids to play with. Without that file, do not write it. And `temas/usos_con_riesgo.md` if it touches food, heat, water, or electricity, if it holds weight, or if they want to say "seguro" (safe) or "irrompible" (unbreakable): without that one, write nothing about those uses.\n'
        printf -- '- %s: say so. Each platform has its own `liviano_` file.\n' "${pais:+If the person sells in another country, these rules do not work for them. }$otra"
        for f in "${guia_liviana[@]}"; do
            printf '\n\n# === ARCHIVO: %s ===\n\n' "$f"
            cat "$origen/$f"
            [ -z "$(tail -c 1 "$origen/$f")" ] || printf '\n'
        done
        printf '\n\n# === ARCHIVO: paginas/%s.md (rules only) ===\n\n%s\n' "$p" "$reglas"
        for t in "${trozos_livianos[@]}"; do
            f=${t%:*}; f=${f//PAGINA/$p}; punto=${t##*:}
            printf '\n\n# === ARCHIVO: %s (section %s only) ===\n\n' "$f" "$punto"
            trozo "$f" "$punto"
        done
        printf '\n\n=== FIN ===\n'
    } > "$temporal/salida/$archivo"
}
for t in "${trozos_livianos[@]}"; do
    for p in "${todas[@]}"; do
        f=${t%:*}; f=${f//PAGINA/$p}
        [ -f "$origen/$f" ] && [ -n "$(trozo "$f" "${t##*:}")" ] || fallar "No está el punto ${t##*:} de $f, que va en los livianos."
    done
done
for p in "${todas[@]}"; do
    case " ${livianos_por_pais[*]:-} " in
        *" $p "*)
            for pais in $(sed -n 's/^- paises: *//p' "$origen/paginas/$p.md" | head -n 1 | tr ',' ' '); do
                armar_liviano "$p" "$pais"
            done ;;
        *) armar_liviano "$p" ;;
    esac
done

# Un archivo viejo que ya no se arma confunde: se avisa y se frena, no se borra solo.
mkdir -p "$destino"
for f in "$destino"/*; do
    [ -e "$f" ] || continue
    [ -f "$temporal/salida/$(basename "$f")" ] || fallar "En para_tu_ia/ sobra $(basename "$f"): este programa no lo arma. Sacalo y corré de nuevo."
done

# Cada archivo se cambia de una sola vez, y solo si es distinto.
poner() {
    cmp -s "$1" "$2" && return 0
    cp "$1" "$2.nuevo" && mv -f "$2.nuevo" "$2"
}
for f in gemini-extension.json .claude-plugin/plugin.json; do
    sed -E "s/(\"version\": *\")[^\"]*\"/\\1$version\"/" "$raiz/$f" > "$temporal/$(basename "$f")"
    grep -q "\"version\": *\"$version\"" "$temporal/$(basename "$f")" || fallar "$f no tiene la línea de la versión."
done
for f in "$temporal"/salida/*; do poner "$f" "$destino/$(basename "$f")"; done
for f in gemini-extension.json .claude-plugin/plugin.json; do poner "$temporal/$(basename "$f")" "$raiz/$f"; done

printf 'Publicadabra %s: %s archivos en para_tu_ia/\n' "$version" "$(ls "$destino" | wc -l | tr -d ' ')"
for f in "$destino"/*; do
    printf '  %4s KB  %s\n' "$(( ($(wc -c < "$f") + 512) / 1024 ))" "$(basename "$f")"
done
