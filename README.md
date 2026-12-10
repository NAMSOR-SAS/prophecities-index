# prophecities-index

Daily sales indexes of independent shops, published as open data by [Prophecities](https://prophecities.com)
(NamSor SAS).

*[Version française](README.fr.md)*

## What is in it

Each shop that chose to publish (level 3, "Published", in the Prophecities app) appears with:

- its **daily index**, base 100: 100 is the mean daily sales of the shop's base year, including or excluding VAT as the
  shop measures it. A value of 112.0 means sales 12 % above that year's daily mean. **Revenue is never published.**
- its **category** (bakery & pastry, florist, …);
- its **location**: the city and country only, or the postcode (arrondissement) in Paris, Lyon and Marseille.

No shop name, address, coordinates, revenue, sales count or internal identifier is published. Each shop has a random
public id (`pub_…`), stable from one release to the next.

A shop is in a release only if its owner chose to publish, shop by shop, and accepted the licence below. A shop whose
owner stops publishing is absent from every later release; earlier releases stay as they were.

## Download

The data is not stored in this repository's files. Each release is a [GitHub release](../../releases) with:

- `prophecities-index_<country>_<release>.tar.gz`, for example `prophecities-index_fr_2026-11-30-1.tar.gz`;
- `SHA256SUMS`, the checksum of the tarball.

A release is built every month, covering every day up to the last day of the previous month, and sometimes on demand.
Each release is a **full snapshot**: it holds each shop's whole series up to its cut-off day, so you only need the
latest one. Corrections made by shops since an earlier release are included.

Check a download, then read it:

```bash
sha256sum -c SHA256SUMS
python tools/verify.py prophecities-index_fr_2026-11-30-1.tar.gz   # checksums, counts and format
tar -xzf prophecities-index_fr_2026-11-30-1.tar.gz
```

```python
import json
with open("prophecities-index_fr_2026-11-30-1/shops.jsonl", encoding="utf-8") as lines:
    for line in lines:
        shop = json.loads(line)
        print(shop["id"], shop["category"]["code"], shop["location"]["city"], len(shop["series"]))
```

## Format

One tarball per country, holding `shops.jsonl` (one JSON object per shop), `manifest.json`, the licence text, the JSON
Schema and the changelog. The full description is in [docs/format.md](docs/format.md); the schema is
[schema/shops.schema.json](schema/shops.schema.json); fictional examples are in [examples/](examples/).

## Licences

The data is published under the licence the shop's owner accepted, which depends on the shop's country. Each country is
its own release, so one tarball never mixes licences. Every record also names its licence and when the owner accepted
it.

| Shops in | Licence | Text |
|---|---|---|
| France | [Licence Ouverte / Open Licence 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/) (Etalab) | [FR](licences/etalab-2.0.fr.md), [EN](licences/etalab-2.0.en.md) |
| Any other country | [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/) | [EN](licences/odbl-1.0.md) |

Both licences allow reuse, commercial or not, provided the source is named. Please cite:

> Source: Prophecities, NamSor SAS — prophecities-index, release `<release>` (`<country>`)

The repository's own files (documentation, schema, tools) are under the [MIT licence](LICENSE). The MIT licence does not
apply to the data.

## Versions

- **Release**: `<cut-off date>-<n>`, for example `2026-11-30-1`, tagged `<country>-<release>`, for example
  `fr-2026-11-30-1`. A published release is never changed; a correction is a new release.
- **Format**: semantic versioning, in each record (`schema`) and in the manifest. A major version is announced one
  release ahead in [CHANGELOG.md](CHANGELOG.md).

## Contact

contact@namsor.com. For a question about a shop's data and its owner's rights: dpo@namsor.com.
