# prophecities-index

Indices de ventes quotidiens de commerces indépendants, publiés en données ouvertes par
[Prophecities](https://prophecities.com) (NamSor SAS).

*[English version](README.md)*

## Contenu

Chaque commerce dont le propriétaire a choisi la publication (niveau 3, « Publié », dans l'application Prophecities)
figure avec :

- son **indice quotidien**, base 100 : 100 est la moyenne des ventes quotidiennes de l'année de base du commerce, TTC
  ou HT selon la mesure du commerce. Une valeur de 112,0 signifie des ventes supérieures de 12 % à la moyenne
  quotidienne de cette année. **Le chiffre d'affaires n'est jamais publié** ;
- sa **catégorie** (Boulangerie-pâtisserie, Fleuriste…) ;
- sa **localisation** : la commune et le pays seulement, ou le code postal (arrondissement) à Paris, Lyon et Marseille.

Ni nom, ni adresse, ni coordonnées, ni chiffre d'affaires, ni nombre de ventes, ni identifiant interne ne sont publiés.
Chaque commerce a un identifiant public aléatoire (`pub_…`), stable d'une publication à l'autre.

Un commerce ne figure dans une publication que si son propriétaire a choisi de publier, boutique par boutique, et
accepté la licence ci-dessous. Un commerce dont le propriétaire arrête la publication n'apparaît plus dans les
publications suivantes ; les publications précédentes restent telles quelles.

## Téléchargement

Les données ne sont pas dans les fichiers du dépôt. Chaque publication est une [release GitHub](../../releases) avec :

- `prophecities-index_<pays>_<publication>.tar.gz`, par exemple `prophecities-index_fr_2026-11-30-1.tar.gz` ;
- `SHA256SUMS`, l'empreinte de l'archive.

Une publication est construite chaque mois, jusqu'au dernier jour du mois précédent, et parfois à la demande. Chaque
publication est **complète** : elle contient toute la série de chaque commerce jusqu'à sa date d'arrêté, la dernière
suffit donc. Les corrections apportées par les commerces depuis une publication précédente y sont intégrées.

Vérifier un téléchargement, puis le lire :

```bash
sha256sum -c SHA256SUMS
python tools/verify.py prophecities-index_fr_2026-11-30-1.tar.gz   # empreintes, comptes et format
tar -xzf prophecities-index_fr_2026-11-30-1.tar.gz
```

```python
import json
with open("prophecities-index_fr_2026-11-30-1/shops.jsonl", encoding="utf-8") as lignes:
    for ligne in lignes:
        commerce = json.loads(ligne)
        print(commerce["id"], commerce["category"]["code"], commerce["location"]["city"], len(commerce["series"]))
```

## Format

Une archive par pays, contenant `shops.jsonl` (un objet JSON par commerce), `manifest.json`, le texte de la licence, le
schéma JSON et le journal des changements. La description complète est dans [docs/format.fr.md](docs/format.fr.md) ; le
schéma est [schema/shops.schema.json](schema/shops.schema.json) ; des exemples fictifs sont dans
[examples/](examples/).

## Licences

Les données sont publiées sous la licence acceptée par le propriétaire du commerce, qui dépend du pays du commerce.
Chaque pays a sa propre publication : une archive ne mélange jamais deux licences. Chaque ligne indique aussi sa licence
et la date à laquelle le propriétaire l'a acceptée.

| Commerces situés | Licence | Texte |
|---|---|---|
| En France | [Licence Ouverte / Open Licence 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/) (Etalab) | [FR](licences/etalab-2.0.fr.md), [EN](licences/etalab-2.0.en.md) |
| Dans tout autre pays | [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/) | [EN](licences/odbl-1.0.md) |

Les deux licences permettent la réutilisation, commerciale ou non, à condition de citer la source :

> Source : Prophecities, NamSor SAS — prophecities-index, publication `<publication>` (`<pays>`)

Les fichiers propres au dépôt (documentation, schéma, outils) sont sous [licence MIT](LICENSE). La licence MIT ne
s'applique pas aux données.

## Versions

- **Publication** : `<date d'arrêté>-<n>`, par exemple `2026-11-30-1`, avec le tag `<pays>-<publication>`, par exemple
  `fr-2026-11-30-1`. Une publication parue ne change jamais ; une correction est une nouvelle publication.
- **Format** : versionnage sémantique, dans chaque ligne (`schema`) et dans le manifeste. Une version majeure est
  annoncée une publication à l'avance dans le [CHANGELOG.md](CHANGELOG.md).

## Contact

contact@namsor.com. Pour une question sur les données d'un commerce et les droits de son propriétaire :
dpo@namsor.com.
