# Risky uses

For a product that will touch food, heat, water, or electricity, or hold weight. Here is what to ask, what not to state without backing, and how to say what is known.

This isn't legal or technical advice. **We didn't look into what standards exist** on food, heat, electricity, or weight in any country: this whole file is our own advice.

## 1. Rule table

The format is in `plantillas/formato_de_reglas.md`.

| id | campo | tipo | valor | exigencia | pais | alcance | regla | nivel | rotulo | fuente | leido | rige_desde |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UR-01 | todos_los_textos | palabra_con_prueba | `apto para alimentos`, `apta para alimentos`, `aptos para alimentos`, `aptas para alimentos`, `apto para comida`, `apta para comida`, `aptos para comida`, `aptas para comida`, `apto para contacto con alimentos`, `apta para contacto con alimentos`, `aptos para contacto con alimentos`, `aptas para contacto con alimentos`, `grado alimenticio`, `grado alimentario`, `food safe`, `food grade` pide papel_otros | recomendada | todos | todos | You only say that it can touch food with a document that talks about that piece | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| UR-02 | todos_los_textos | palabra_con_prueba | `no tóxico`, `no tóxica`, `no tóxicos`, `no tóxicas`, `atóxico`, `atóxica`, `atóxicos`, `atóxicas`, `libre de BPA`, `sin BPA`, `BPA free`, `hipoalergénico`, `hipoalergénica`, `antibacterial`, `antibacteriano`, `antibacteriana` pide papel_otros | recomendada | todos | todos | You only promise health protection with a document | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| UR-03 | todos_los_textos | palabra_con_prueba | `seguro`, `segura`, `seguros`, `seguras`, `certificado`, `certificada`, `certificados`, `certificadas`, `certificación`, `homologado`, `homologada`, `homologados`, `homologadas` pide papel_otros | recomendada | todos | todos | "Seguro" (safe), "certificado" (certified), and "homologado" (approved) are used only with the document, and naming which document it is | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| UR-04 | todos_los_textos | palabra_con_prueba | `irrompible`, `irrompibles`, `indestructible`, `indestructibles`, `no se rompe`, `no se rompen`, `para toda la vida` pide papel_otros | recomendada | todos | todos | You don't promise that something never breaks | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| UR-05 | todos_los_textos | palabra_con_prueba | `ignífugo`, `ignífuga`, `ignífugos`, `ignífugas`, `no inflamable`, `no inflamables`, `aislante`, `aislantes`, `apto para microondas`, `apta para microondas`, `aptos para microondas`, `aptas para microondas`, `apto para horno`, `apta para horno`, `aptos para horno`, `aptas para horno` pide papel_otros | recomendada | todos | todos | Anything that could cause a fire, a burn, or a shock if it isn't true is said only with a document | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| UR-06 | todos_los_textos | palabra_con_prueba | `resistente`, `resistentes`, `impermeable`, `impermeables`, `hermético`, `hermética`, `herméticos`, `herméticas`, `a prueba de agua`, `apto para exterior`, `apta para exterior`, `aptos para exterior`, `aptas para exterior`, `apto para lavavajillas`, `apta para lavavajillas`, `aptos para lavavajillas`, `aptas para lavavajillas`, `antiderrame`, `antiderrames`, `a prueba de derrames`, `no se derrama`, `no se derraman`, `no derrama`, `no gotea` pide como_se_probo | recomendada | todos | todos | That it withstands heat, water, sun, or knocks, or that it doesn't spill, is said only if it was tested, and telling about the test | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |
| UR-07 | todos_los_textos | palabra_con_prueba | `soporta`, `soportan`, `aguanta`, `aguantan`, `resiste`, `resisten`, `carga máxima`, `peso máximo` pide como_se_probo | recomendada | todos | todos | How much weight it holds is said only if it was tested, with the number from the test | criterio_nuestro | no_corresponde | no_hay | 24-dic-2026 | |

**This topic has no `freno`.** The listing is put together, but without the words that have no backing.

## 2. What counts as backing

| Sheet fact | Backs it up | Doesn't back it up |
|---|---|---|
| `papel_otros` | `si:` and which document it is: test report, certificate, or data sheet | `no`, `no_aplica`, `FALTA` |
| `como_se_probo` | What was done and what happened: "1 kg colgado durante 7 días, no se dobló" (1 kg hanging for 7 days, it didn't bend) | `no_se_probo`, `no_aplica`, `FALTA` |

- **The backing has to be about that same thing.** A weight test says nothing about heat. The program only sees that something is written down: the AI checks that it matches.
- **A document about the material isn't a document about the piece.** If the data sheet is for the filament or the resin, the text says so and doesn't attribute it to the product.
- **In a resale,** what counts is what the manufacturer says in writing on the label, in the manual, or in the data sheet. Note where it says it, and the text carries "según el fabricante" (according to the manufacturer).
- **With `no_se_probo`,** the AI doesn't mention that use as an advantage and puts the limit in the description.

## 3. What to ask

The first question is in `preguntas.md`, topic Limits. If the answer isn't enough to know what was tested, ask again only about that use.

| `usos_con_riesgo` | If it's missing, ask |
|---|---|
| `comida` | Does food touch it directly, or is it wrapped or in another container? Do you have a document that says the piece is suitable for that? |
| `calor` | How close will it be to the heat, and for how long? What happened to it when you tested it? |
| `agua` | Will it have water inside, or does it just get wet? Did you leave it with water in it? For how long, and did it leak? |
| `electricidad` | Does it come with a cable, plug, bulb, or battery, or do you sell only the piece? Who made the electrical part, and what paperwork does it have? |
| `peso` | How much weight did you put on it, for how long, and how was it attached? |

If you can't tell whether the product falls under any of them, the AI asks what the buyer uses it for.

## 4. How to write it

**The check searches for words and doesn't understand a "no".** "No es apto para alimentos" (it isn't food-safe) triggers it too. A warning is written in other words, and it's never deleted to pass the check.

> MADE-UP EXAMPLES. Each phrase is used only if the sheet says so.

| Instead of | How it's written |
|---|---|
| No es apto para alimentos | No usar en contacto directo con comida |
| No es apto para lavavajillas | Lavar a mano, con agua fría |
| No es resistente al calor | No dejar al sol fuerte ni cerca del fuego |
| No es impermeable | Puede perder agua: usar con un plato abajo |
| Tapa de rosca antiderrame | Tapa de rosca |
| Muy resistente, soporta mucho peso | Soporta 1 kg: lo probamos 7 días colgado de dos tornillos |
| Lámpara segura | Se vende sin foco ni cable |
| Irrompible | Take it out. Tell about the material and the thickness, if they're in the sheet |

- **If there's a risky use, `para_que_no_sirve` always goes in the description,** even if the platform doesn't ask for it.
- **In `caracteristicas`,** a "sí" (yes) in a row like "apto para microondas" (microwave-safe) needs the same backing. Without backing, don't mark "sí": ask the person.
- **"Seguro" (safe, secure) also triggers it in "cierre seguro" or "envío seguro".** Replace it with what it does: "cierra con traba" (closes with a latch).

**When it takes a word out, the AI says so:**
> I took out "(word)" because we have no way to prove it. If you have a document or a test, tell me which one and I'll write it with that information.

**If it comes with an electrical part or will touch food, it warns:**
> We didn't look into what paperwork your country requires to sell this. Find out before publishing.

**If a failure can hurt someone** (something that hangs over a bed, a car part, something medical), the AI says so and recommends having it reviewed by someone who knows the subject. It doesn't write anything that suggests it's safe.

## 5. What we couldn't verify

- **The standards** on products that touch food, are electrical, give off heat, or hold weight: they weren't looked into for any country. If there's no rule here, that doesn't mean one doesn't exist.
- **What each material withstands** (PLA, PETG, ABS, resin): we didn't read it in an official source. The AI doesn't say it from memory: it asks and uses what the person answered.
- **Each platform's requirements** for these products, if it publishes them, are in its `paginas/` file.
