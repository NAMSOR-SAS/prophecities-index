# Format — version 1.0.0

*[Version française](format.fr.md)*

## Tarball

`prophecities-index_<country>_<release>.tar.gz`, `<country>` in lower case (`fr`), `<release>` as `<cut-off date>-<n>`.
One top folder of the same name:

```
prophecities-index_fr_2026-11-30-1/
  manifest.json
  shops.jsonl
  README.md
  LICENSE                   # the licence of this country's data
  schema/shops.schema.json
  CHANGELOG.md
```

The tarball is reproducible: files in a fixed order, owner 0, mode 0644, modification time the cut-off day at 00:00 UTC.
The same data gives the same bytes. `SHA256SUMS`, next to it in the GitHub release, holds its checksum.

## `manifest.json`

| Field | Meaning |
|---|---|
| `dataset` | Always `prophecities-index` |
| `country` | ISO 3166-1 alpha-2, upper case (`FR`) |
| `release` | Release id, `2026-11-30-1` |
| `kind` | `monthly` or `on_demand` |
| `cutoffDay` | The last day any series may hold |
| `schema` | Format version, `1.0.0` |
| `taxonomy` | Version of the category list, `v1` |
| `licence` | `{id, name, url}` of the data in this tarball |
| `attribution` | The source to cite |
| `builtAt` | UTC time the release was built |
| `shops` | Number of lines in `shops.jsonl` |
| `days` | Number of items in all `series` together |
| `files` | `sha256:<hex>` of every other file in the tarball |

## `shops.jsonl`

UTF-8, one JSON object per line, `\n` line ends, no blank line, sorted by `id`. One line per shop.

| Field | Type | Meaning |
|---|---|---|
| `schema` | string | Format version, `1.0.0` |
| `release` | string | Release id |
| `id` | string | Public shop id, `pub_` and 16 characters (A–Z, 2–7). Random, not linked to any other identifier, stable across releases |
| `category` | object | `code` from the list below, with its `fr` and `en` labels |
| `location` | object | `country` (ISO 3166-1 alpha-2) and `city`; in Paris, Lyon and Marseille also `postcode` (75001–75020, 69001–69009, 13001–13016) |
| `index` | object | `base` (always 100), `baseYear`, and `measure`: `revenue_gross` (sales including VAT) or `revenue_net` (excluding VAT) |
| `licence` | object | `id` (`etalab-2.0` or `odbl-1.0`), `name`, `url`, and `acceptedAt`: when the shop's owner accepted this licence for this shop, UTC, ISO 8601 |
| `firstDay`, `lastDay` | string | First and last day of `series` (ISO 8601 dates) |
| `series` | array | One item per day, in date order. `{"d": "2026-11-02", "v": 103.4}`: the index that day, one decimal. `{"d": "2026-11-03", "closed": true}`: the shop was closed. A day with no data is absent |

### What the index means

100 is the mean daily sales of the shop over its base year (`baseYear`). The index of a day is that day's sales divided by
that mean, times 100. It compares a shop with itself over time; comparing two shops' levels says nothing about their
size. A later release can change a past day's value if the shop corrected its sales.

### Categories (taxonomy `v1`)

| Code | Français | English |
|---|---|---|
| `bakery_pastry` | Boulangerie-pâtisserie | Bakery & pastry |
| `butcher_deli` | Boucherie-charcuterie | Butcher & deli |
| `grocery` | Épicerie | Grocery |
| `supermarket` | Supermarché | Supermarket |
| `organic` | Magasin bio | Organic shop |
| `wine_spirits` | Cave à vins et spiritueux | Wine & spirits |
| `cheese` | Fromagerie | Cheese shop |
| `florist` | Fleuriste | Florist |
| `clothing` | Vêtements | Clothing |
| `shoes` | Chaussures | Shoes |
| `jewellery_watches` | Bijouterie-horlogerie | Jewellery & watches |
| `bookshop_stationery` | Librairie-papeterie | Bookshop & stationery |
| `toys` | Jouets | Toys |
| `sports` | Sport | Sports |
| `electronics` | Électronique | Electronics |
| `home_decor` | Maison et décoration | Home & decor |
| `diy_garden` | Bricolage et jardin | DIY & garden |
| `pharmacy` | Pharmacie | Pharmacy |
| `optician` | Opticien | Optician |
| `hairdresser` | Coiffeur | Hairdresser |
| `beauty_spa` | Beauté et spa | Beauty & spa |
| `restaurant` | Restaurant | Restaurant |
| `cafe_bar` | Café-bar | Café & bar |
| `fast_food` | Restauration rapide | Fast food |
| `hotel` | Hôtel | Hotel |
| `tobacco_press` | Tabac-presse | Tobacco & press |
| `pet_shop` | Animalerie | Pet shop |
| `other` | Le rappel n’a pas pu être enregistré ({{code}}). | The reminder could not be saved ({{code}}). |

The labels in each record are the ones in force when the release was built.

## Example

One line, wrapped here for reading (fictional values):

```json
{"schema":"1.0.0","release":"2026-11-30-1","id":"pub_7QK2M6XRB4TZC3HD",
 "category":{"code":"bakery_pastry","fr":"Boulangerie-pâtisserie","en":"Bakery & pastry"},
 "location":{"country":"FR","city":"Paris","postcode":"75011"},
 "index":{"base":100,"baseYear":2025,"measure":"revenue_gross"},
 "licence":{"id":"etalab-2.0","name":"Licence Ouverte / Open Licence 2.0",
  "url":"https://www.etalab.gouv.fr/licence-ouverte-open-licence/","acceptedAt":"2026-11-14T09:12:03Z"},
 "firstDay":"2025-01-02","lastDay":"2026-11-30",
 "series":[{"d":"2025-01-02","v":88.1},{"d":"2025-01-03","v":95.6},{"d":"2025-01-05","closed":true},
  {"d":"2026-11-30","v":104.9}]}
```

More in [examples/](../examples/).

## Versions

- **Format** (`schema`), semantic versioning. Patch: documentation only. Minor: a new optional field; readers of the
  same major version keep working, so ignore fields you do not know. Major: a field removed, renamed or changed in
  meaning, announced one release ahead in the changelog.
- **Release**: `<cut-off date>-<n>`, `n` from 1 for each country and cut-off. Git tag `<country>-<release>`. Published
  releases never change.
