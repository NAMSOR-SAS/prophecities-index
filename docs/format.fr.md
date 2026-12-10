# Format — version 1.0.0

*[English version](format.md)*

## Archive

`prophecities-index_<pays>_<publication>.tar.gz`, `<pays>` en minuscules (`fr`), `<publication>` sous la forme
`<date d'arrêté>-<n>`. Un dossier racine du même nom :

```
prophecities-index_fr_2026-11-30-1/
  manifest.json
  shops.jsonl
  README.md
  LICENSE                   # la licence des données de ce pays
  schema/shops.schema.json
  CHANGELOG.md
```

L'archive est reproductible : fichiers dans un ordre fixe, propriétaire 0, droits 0644, date de modification le jour
d'arrêté à 00:00 UTC. Les mêmes données donnent les mêmes octets. `SHA256SUMS`, à côté dans la release GitHub, donne son
empreinte.

## `manifest.json`

| Champ | Sens |
|---|---|
| `dataset` | Toujours `prophecities-index` |
| `country` | ISO 3166-1 alpha-2, en majuscules (`FR`) |
| `release` | Identifiant de la publication, `2026-11-30-1` |
| `kind` | `monthly` (mensuelle) ou `on_demand` (à la demande) |
| `cutoffDay` | Dernier jour que peut contenir une série |
| `schema` | Version du format, `1.0.0` |
| `taxonomy` | Version de la liste des catégories, `v1` |
| `licence` | `{id, name, url}` des données de l'archive |
| `attribution` | La source à citer |
| `builtAt` | Heure UTC de construction |
| `shops` | Nombre de lignes de `shops.jsonl` |
| `days` | Nombre total d'éléments de toutes les `series` |
| `files` | `sha256:<hex>` de chacun des autres fichiers de l'archive |

## `shops.jsonl`

UTF-8, un objet JSON par ligne, fins de ligne `\n`, pas de ligne vide, trié par `id`. Une ligne par commerce.

| Champ | Type | Sens |
|---|---|---|
| `schema` | texte | Version du format, `1.0.0` |
| `release` | texte | Identifiant de la publication |
| `id` | texte | Identifiant public du commerce, `pub_` et 16 caractères (A–Z, 2–7). Aléatoire, sans lien avec un autre identifiant, stable d'une publication à l'autre |
| `category` | objet | `code` de la liste ci-dessous, avec ses libellés `fr` et `en` |
| `location` | objet | `country` (ISO 3166-1 alpha-2) et `city` ; à Paris, Lyon et Marseille aussi `postcode` (75001–75020, 69001–69009, 13001–13016) |
| `index` | objet | `base` (toujours 100), `baseYear` (année de base) et `measure` : `revenue_gross` (ventes TTC) ou `revenue_net` (HT) |
| `licence` | objet | `id` (`etalab-2.0` ou `odbl-1.0`), `name`, `url` et `acceptedAt` : date à laquelle le propriétaire a accepté cette licence pour ce commerce, UTC, ISO 8601 |
| `firstDay`, `lastDay` | texte | Premier et dernier jour de `series` (dates ISO 8601) |
| `series` | tableau | Un élément par jour, dans l'ordre. `{"d": "2026-11-02", "v": 103.4}` : l'indice du jour, à une décimale. `{"d": "2026-11-03", "closed": true}` : commerce fermé. Un jour sans donnée est absent |

### Ce que mesure l'indice

100 est la moyenne des ventes quotidiennes du commerce sur son année de base (`baseYear`). L'indice d'un jour est la
vente du jour divisée par cette moyenne, fois 100. Il compare un commerce à lui-même dans le temps ; comparer le niveau
de deux commerces ne dit rien de leur taille. Une publication ultérieure peut modifier la valeur d'un jour passé si le
commerce a corrigé ses ventes.

### Catégories (taxonomie `v1`)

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

Les libellés de chaque ligne sont ceux en vigueur à la construction de la publication.

## Exemple

Voir [docs/format.md](format.md#example) et [examples/](../examples/) (valeurs fictives).

## Versions

- **Format** (`schema`), versionnage sémantique. Correctif : documentation seule. Mineure : un nouveau champ facultatif ;
  les lecteurs de la même version majeure continuent de fonctionner, ignorez donc les champs inconnus. Majeure : un champ
  supprimé, renommé ou dont le sens change, annoncée une publication à l'avance dans le CHANGELOG.
- **Publication** : `<date d'arrêté>-<n>`, `n` à partir de 1 pour chaque pays et date d'arrêté. Tag git
  `<pays>-<publication>`. Une publication parue ne change jamais.
