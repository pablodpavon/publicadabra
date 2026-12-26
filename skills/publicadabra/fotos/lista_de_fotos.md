# Photo checklist

Which photo goes in each spot of the listing and how to take it with a phone. To improve a photo or create one with AI, see `pedidos_de_imagen.md`.

- **Where this comes from.** Anything with a link is from an official page, read on the day shown. Everything else is `criterio_nuestro` (24-dic-2026): the platform doesn't require it; it's our recommendation.
- **The numbers aren't here.** Dimensions, file size, format, number of photos, framing, and video length are in each platform's file, in `paginas/`.
- **The messages are for the person,** so they go in English.

## 1. What the AI does before asking for photos

1. It looks at the sheet's `fotos` table. It doesn't ask again for what's already there.
2. It opens the file of each chosen platform and reads the rules for `foto`, `foto_1`, `foto_secundaria`, and `video`, plus those for any other photo field that platform has, like `foto_de_ambiente`. It also checks whether they depend on the category.
3. It puts together a single list for all the platforms, in the order of section 2, without repeats. That way the person takes the photos only once.
4. It asks for it by product, with this message:

> For (name) I'm missing these photos: (list, in order). You can take them all at once, with your phone and next to a window. Want me to walk you through it, step by step?

If the person can't take one, the row stays `FALTA` and you go on with the ones there are. Without a real photo for `foto_1`, the status is `FALTA_UN_DATO_TUYO`. The same goes if the photo is real but doesn't meet one of that platform's `obligatoria` rules: in that case it's delivered with the image prompt already written.

## 2. Which photo goes in each spot

They're in order of importance. If the platform accepts fewer photos, cut from the bottom. Colors aren't cut: each one goes in its variant.

| Order | Photo | What has to be visible | Where it goes | When |
|---|---|---|---|---|
| 1 | Plain cover | The whole product, from the front and centered, in the quantity that's sold. Plain, light background. Nothing that isn't included | `foto_1`; or secondary, if the platform asks for the cover in a setting | Always |
| 2 | In a setting | The same product, whole and from the front, in a real place where it's used. Few things around it | `foto_1` where the platform asks for it; if not, secondary or `foto_de_ambiente` | Whenever possible. It's necessary if a platform asks for it as the cover |
| 3 | Size | The product next to a ruler, with the centimeters visible, or in your hand | Secondary | Always |
| 4 | Close up | The surface: finish, texture, and, if it's 3D printed, the layer lines | Secondary | Always |
| 5 | Other sides | Back, side, base, and joints. One photo per side | Secondary | If there's something different to see |
| 6 | What the buyer receives | All the pieces that arrive, laid out separately, from above. The quantity matches `que_incluye` | Secondary | If more than one piece arrives or it has to be assembled |
| 7 | In use | The product doing what `para_que_sirve` says | Secondary | If the photo in a setting doesn't show it |
| 8 | Each color or size | One photo per variant, on its own, with the same light and from the same spot | The matching variant | If `tiene_variantes` is `si` |
| 9 | Video | See section 7 | `video` | If the platform accepts it |

**Short on time? Three photos:** the cover that platform asks for, the size one, and the close-up.

**All the colors together in one photo:** this can work in your own store. It doesn't go where the platform asks you to show only the item for sale, like [Mercado Libre](https://vendedores.mercadolibre.com.ar/aprender/nota/fotos-de-calidad-la-clave-para-destacar-y-vender-mas) (`oficial`, Argentina page, read on 24-dic-2026). It doesn't work either if your store sends its products to Google: that rule is in `paginas/google.md`.

## 3. Which background the cover needs

A white background isn't a general rule. It changes with the platform and, sometimes, with the category.

| What the platform's file says | Which cover to use |
|---|---|
| Asks for a white background | The plain one. White poster board usually comes out gray or yellow in the photo: if the platform asks for pure white, use prompt A1 in `pedidos_de_imagen.md` |
| Asks for the product in a setting | The photo in a setting, actually taken in a real place. A scene made up by an AI can't be the cover |
| Doesn't ask for a background | The plain one, with the same background for all your products |

**Example.** On Mercado Libre's Argentina pages, white is required only in [some categories](https://vendedores.mercadolibre.com.ar/aprender/nota/fotos-de-calidad-la-clave-para-destacar-y-vender-mas). In [home and furniture](https://vendedores.mercadolibre.com.ar/nota/requisitos-de-fotos-para-sillones), the cover shows the setting where the product is used. Both are `oficial`, read on 24-dic-2026. We didn't verify whether the same applies in other countries. The details are in `paginas/mercadolibre.md`.

That's why it's worth taking both covers on the same day: the one that isn't the cover on one platform works as a secondary photo.

## 4. How to take it with a phone

**Get ready**

1. Choose a piece just like the ones you ship. If you remove strings or leftover supports for the photo, remove them from the ones you sell too.
2. Clean the piece and your phone's lens.
3. Turn off location in the camera. A photo can save the place where you took it, and that place may be your home.
4. Put a table next to a window, in the daytime, without direct sun. Turn off the lights in the room so the colors don't mix.
5. For the plain background, use light-colored poster board resting on the table and running up the wall, in a curve and without a crease.

**Shoot**

6. Rest your phone on some books or a mug, at the height of the product. Use the timer so it doesn't move.
7. Don't use flash, zoom, filters, or portrait mode. Portrait mode can erase the edges of the piece.
8. Step back a little and leave space around it. You crop it later. From very close, the piece looks distorted.
9. Tap the product on the screen so it focuses there. Raise or lower the brightness until you can see the details.
10. Take three of each without moving the table or the phone. Between one color and the next, change only the piece.

**Review**

11. Zoom in on the photo. Is it sharp? Can you see the whole thing? Does your face show in a reflection, or an address, a paper, or someone else's brand?
12. Hold the piece next to the screen. If the color doesn't look the same, take it again with different light. That's better than correcting it later.
13. Save the original. If you send it to the AI or to someone else in a chat, send it as a file: sent as a photo, it can lose quality.

## 5. Depending on the product

| If it's | Do this |
|---|---|
| 3D printed | For the close-up, place the piece side-on to the window: light from the side shows the layer lines. Don't hide them: the buyer is going to see them |
| White or very light | Use slightly gray poster board so the edge stands out |
| Black or very dark | Use a light background and raise the brightness until you can see the shape, without it turning gray |
| Shiny | Move around until the reflection doesn't cover the piece. Let it show that it's shiny |
| Transparent or translucent | One photo with the light in front and another with the light behind |
| Very small | One photo in your hand and another next to the ruler. Bring the phone as close as it can still focus |
| Large | Step back and shoot with the camera level, at half the product's height |
| A lamp | Off and on. For the one that's on, use the bulb you tested |
| Something that gets assembled | One photo assembled and another with all the pieces laid out |
| An accessory for another product | One photo on its own and another in place. Cover or avoid the other product's logo, and make clear in the text that it isn't included |
| A pack | All the units that are sold, and not one more. Before taking the cover, look at each platform's `foto_1` rule |
| A resale | Take photos of the unit you have. The manufacturer's photo is used only if they gave you permission |

## 6. The size photo

- **With nothing written on it.** With a ruler next to it, the size is just as clear and there's no need to put text on the photo.
- **The ruler and the product, at the same distance from the phone.** If the ruler is in front, it's misleading.
- **The measurement comes from the sheet, not from the photo.** If `medidas` is `FALTA`, ask.
- **On Mercado Libre,** the [home and furniture](https://vendedores.mercadolibre.com.ar/nota/requisitos-de-fotos-para-sillones) guide asks for a photo that shows the dimensions (`oficial`, Argentina page, read on 24-dic-2026). Whether they go written on the photo, and whether that's allowed in other categories, is `sin_confirmar`.
- **If the person wants the measurements written on it,** first check whether that platform accepts text on secondary photos. Never on the cover.

## 7. The video

- **Real, and of your product.** Show it turning in your hand, working, and with everything it comes with.
- **With the same light as the photos,** without odd cuts or text with prices or contact details.
- **No single video works for every platform.** Length, shape, and file size change: look at each one's `video` rule before filming.
- **On Mercado Libre,** according to its [clips page](https://vendedores.mercadolibre.com.ar/nota/conoce-los-requisitos-para-que-tus-clips-sean-aprobados) (`oficial`, Argentina page, read on 24-dic-2026):
  - It has to be filmed. Animations and still photos aren't accepted.
  - Audio isn't required: if there's none, the platform adds music.
  - The same clip works in another listing for the same product. It isn't uploaded twice to the same one.

## 8. The photo makes promises too

We treat what can be seen in a photo as if it were written. Before using it, the AI compares it with the sheet.

| If the photo shows | The sheet must have |
|---|---|
| Food or drink inside | `usos_con_riesgo` with `comida`, and something in `como_se_probo` or `papel_otros` that backs it up |
| Water, strong sun, or the product outdoors | That it was tested, and that `para_que_no_sirve` doesn't advise against it |
| Something heavy resting on it or hanging from it | How much weight was tested |
| A light that's on or something plugged in | What it was tested with |
| A child, or the product among toys | `para_jugar` as `si`, with its `edad` |
| Objects that aren't included | Which ones they are, in `no_incluye`, and the text says so |

If it isn't there, ask. If the person doesn't know, that photo isn't used.

## 9. Photos that aren't used

They stay noted in the sheet, with `no:` in `se_usa` and the reason.

| Photo | Why | What to do |
|---|---|---|
| A rendering or a screenshot of the design program | It doesn't show the piece that arrives. Mercado Libre [advises against it](https://vendedores.mercadolibre.com.ar/nota/requisitos-de-fotos-para-sillones) in home and furniture, and Google [doesn't accept](https://support.google.com/merchants/answer/6324350?hl=en) a drawing that doesn't show the physical product (`oficial`, read on 24-dic-2026) | Print one and take photos of it |
| The photo from the page where you downloaded the model | It belongs to someone else and shows their piece, not yours | Take your own |
| A photo from the internet or from another seller | You don't have permission | Take your own |
| Of another variant or with another quantity | It shows something different from what arrives | One photo per variant, with the exact quantity |
| With text, a price, a phone number, a seal, or a watermark | Many platforms don't accept them | Use the original, with nothing on it |
| With someone else's character, crest, or logo | It can stop the entire listing | See `temas/marcas_y_personajes.md` |
| With the face of a customer or a child | It's part of their private life | Take another one, without people |
| Blurry, dark, or very small | You can't see what's for sale. Enlarging it doesn't add detail | Take it again |

## 10. Save, crop, and note down

1. **Always save the original,** exactly as it came out of the phone.
2. **Make a master photo of each one:** square, 1500 × 1500, and in JPG. It fits within the limits we know for the eight platforms (`criterio_nuestro`, 24-dic-2026). Facebook Marketplace doesn't publish its own. If a platform's file says something else, or recommends a larger one, that file wins.
3. **If a platform asks for another shape or framing,** crop again from the original, not from the master photo.
4. **Never enlarge a small photo.** If it doesn't reach the size, take it again.
5. **Use simple names,** without spaces or accents: `maceta_01.jpg`.
6. **Measure it.** If the AI can open the file, it notes the dimensions, format, and file size. If it can't, it writes `sin_medir` and says: "Check the photo's details on your phone to see its dimensions and file size."
7. **Note it in the sheet's `fotos` table.** A photo cropped or made smaller without AI is still `real`. If your hand shows, `persona_en_la_foto` is `real`.

## 11. Example

> MADE-UP EXAMPLE: it's flowerpot P01 from `plantillas/ficha_producto.md`.

The sheet already has `foto_1` (the white pot with its saucer) and `foto_2` (the three colors together). The AI answers:

> For the pot with saucer, I already have the plain cover. I'm missing these photos:
> 1. In a setting: the white pot with its saucer, empty and whole, on a piece of furniture in your home.
> 2. Size: the pot with its saucer, next to a ruler.
> 3. Close-up: the surface, with light from the side.
> 4. What the buyer receives: the pot and the saucer, separated, from above.
> 5. Colors: one photo of the black one and another of the terracotta one, each on its own.
> 6. Video, if you like: the pot turning in your hand.
>
> I'll leave the one with the three colors together for your store. You can take them all at once, with your phone and next to a window. Want me to walk you through it, step by step?

The plant isn't included, so the pot is empty in the covers. In the photo in use it can have one, and the text makes clear that it isn't included.
