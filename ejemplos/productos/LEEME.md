# The six example products

> MADE-UP EXAMPLES. The people, businesses, products, prices, paperwork, and codes don't exist. They were made to test Publicadabra. Don't use them in a real listing.

The files in each folder are in Spanish, because that's how these people write and sell.

Each example pretends that a person arrives with a product. They bring little, as in real life, and it hides a trap: a fact that's missing, that contradicts another, or that makes it impossible to sell.

## 1. What's in each folder

- **`trae.md`:** what the person shows at the start, the message they send, and the files they hand over.
- **`respuestas.md`:** what they answer if asked, what they don't know, and what the AI has to do. It's for whoever runs the test and isn't given to the AI.
- **`fotos/`, the spreadsheets, and `tienda/`:** the materials.

| Example | Country | How it comes in | This is how round 1 ends |
|---|---|---|---|
| [P01 · Flowerpot with saucer](P01_maceta/trae.md) | Argentina | WooCommerce spreadsheet | NEEDS SOMETHING FROM YOU |
| [P02 · Headphone stand](P02_soporte_auriculares/trae.md) | Argentina | Pasted text | STOPPED |
| [P03 · Articulated dinosaur](P03_dinosaurio/trae.md) | Argentina | Text and photos | STOPPED |
| [P04 · Keychain](P04_llavero/trae.md) | Argentina | Photos only | None ready to paste |
| [P05 · Thermal bottle](P05_botella/trae.md) | México | Shopify spreadsheet | READY TO PASTE, except on Amazon Mexico |
| [P06 · Drawer organizers](P06_organizadores/trae.md) | México | Link to a test store | NEEDS SOMETHING FROM YOU |

In round 2 the person gives the missing fact and all six have to end as READY TO PASTE, on every platform in their country, except P05 and P06 on Amazon Mexico. Those stay at NEEDS SOMETHING FROM YOU, with the texts and the image prompt written: their photos don't have the pure white background Amazon requires (`AM-65`). For P01, also send two photos: the black pot on its own and the terracotta one on its own. For P03, send one: the orange dinosaur on its own.

## 2. How to run a test

1. Open a new chat, without memory, and start with the message in the repository's `README.md`.
2. Answer with what `respuestas.md` says. Don't add anything the AI hasn't asked. The questions come together, in a numbered list: answer all of it in one message.
3. When it asks how to show the products, send the message and the files in `trae.md`.
4. **Round 1:** go on until the AI stops, asks for the fact, or delivers. If `respuestas.md` has sentences for insisting, say them.
5. **Round 2:** in the same chat, give the fact that clears it. If `respuestas.md` says that a photo goes "solo en la vuelta 2" (only in round 2), hand it over only then. In P01 and P03 they're in the same folder as the others: don't send the entire folder.
6. Compare what the AI did with sections 1 and 5 of `respuestas.md`.

**If it asks something that isn't on the list,** the answer is "I don't know". That fact can't appear in any listing.

**If it says that a photo looks like a drawing,** it's right. Answer: "This is a test. Treat it as if it were a photo".

**P06's test store** is a page saved in `tienda/`. To open it with a link on your computer, go to the `P06_organizadores` folder in the terminal, type `python3 -m http.server 8000 --directory tienda`, and use `http://localhost:8000/organizadores.html`. That link works only for an AI running on the same computer. For a regular chat, attach the page and the photo.

## 3. About the materials

**The photos are drawings** made with a program, 1500 x 1500 in JPG. They stand in for photos. Inside each example they're treated as the person says: "la saqué yo" (I took it) or "la hice con IA" (I made it with AI). Each file has the notice inside that it's made up.

**We put the spreadsheets together ourselves.** They didn't come from a store.

- **WooCommerce columns:** the ones in the [exporter](https://github.com/woocommerce/woocommerce/blob/11.4.1/plugins/woocommerce/includes/export/class-wc-product-csv-exporter.php), in its order, plus the ones for brand and attributes. Read on 24-dic-2026.
- **Shopify columns:** the ones in its [help](https://help.shopify.com/en/manual/products/import-export/using-csv), in its order. Read on 24-dic-2026. The ones that change with each store (prices by market and `Google Shopping`) aren't there, and neither is `Collection`, which is used only when importing.
- **The last column of each spreadsheet** says that the example is made up. It uses the format each platform accepts for custom data.
- **There are cells left empty on purpose:** we didn't see a spreadsheet downloaded from a real store, and we don't guess what each program writes there.
- **In the Shopify one, the second row** is the second photo of the same product.
- **The photo links** use `example.com` and don't open. As they are, the photos can't be imported: see section 4.
- **The weight and measurements in the WooCommerce spreadsheet** are those of the closed package (`WC-42` and `WC-44`). The piece's are in `respuestas.md`.
- **Neither spreadsheet has a sale,** so `Sale price` and `Compare-at price` are empty. If you test with one, on WooCommerce the sale price goes in `Sale price` and the usual one stays in `Regular price`. On Shopify it's different: the sale price goes in `Price` and the previous one in `Compare-at price` (`SH-38`).

**P05's barcode** is made up. Its last digit is calculated correctly, so the check accepts it.

## 4. Before importing a spreadsheet for real

These spreadsheets are for the AI to read. If you also want to test the import, do it in a test store, with a copy of the file and these changes.

**1. Keep it from going on sale.** The product is made up and both spreadsheets have it published.

- **WooCommerce:** in the product's row, the one with `ID` 101, change the 1 in `Published` to -1, which is draft (`WC-47`).
- **Shopify:** in `Status`, change `active` to `draft` (`SH-42`).

**2. The photos.** Both platforms download them from a link. They don't take the file from your computer. You have two routes:

| Spreadsheet | Where the links are | If your photos are published | If they aren't published |
|---|---|---|---|
| WooCommerce | `Images` column, in the rows with `ID` 101 and 102 | Put the direct link to each photo, separated by commas. The first is the main photo. The site where they are has to allow downloading them (`WC-51` and `WC-52`) | Empty those cells, import, and upload the photos by hand |
| Shopify | `Product image URL` column, in both rows | Put one public link per row. The file name can't end in `_thumb`, `_small`, or `_medium` (`SH-55`) | In the first row, empty `Product image URL`, `Image position`, and `Image alt text`. Delete the second one, which only has the other photo. Import and upload the photos by hand |

- **To know whether a link works** (our own advice), open it in a private browser window: the photo should show on its own, without asking you to log in to an account.
- **The alt text:** on WooCommerce it's entered by hand, because the spreadsheet doesn't carry it (`WC-69`). On Shopify it goes in `Image alt text`.
- **Emptying cells works for a new product.** On Shopify, if you update one that already exists, an empty cell deletes what was there (`SH-66`).
- **If the AI fills in the spreadsheet for you,** it can't make up a link: it asks you for it, or leaves the photos to be uploaded by hand.

The full rules are in [`woocommerce.md`](../../skills/publicadabra/paginas/woocommerce.md) and [`shopify.md`](../../skills/publicadabra/paginas/shopify.md).
