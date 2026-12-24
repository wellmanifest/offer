# wellmanifest/offer (standard pointer)

**Standards pack only.** Product commercial catalogs do **not** HOME here.

| Concern | HOME | Role of this pack |
| --- | --- | --- |
| Public list prices, entitlements, plan sheets, site bindings | [`subactor/offer`](https://github.com/subactor/offer) | Normative ADOPT rules below |
| Promo / qualification decisions | `wellmanifest/policy-dsl` (sales profile) | ADOPT plan ids from the product offer |
| Plan display names / metering language | [`subactor/brand`](https://github.com/subactor/brand) | Vocabulary for public naming |

Earlier scaffolds that put Subactor catalogs under `wellmanifest/offer` were a mistaken HOME. Do not add `catalogs/` or `bindings/` here. Do not point site CI at this repository for pin checks — use `subactor/offer`.

## Normative rules (ADOPT)

When a runtime or portal publishes commercial sheets:

1. **HOME** the catalog and site binding in a product pack under `subactor` (canonical: `subactor/offer`), not under wellmanifest.
2. Pin exactly one `(offer_id, version, digest)` per `site_id` via `bindings/<site-id>.json`.
3. Project the bound catalog into a site **facade** (`plans.json` or equivalent). The facade is a mirror; never a second price SSOT.
4. Gate CI with digest + facade drift checks before merge (`pin-check` / commercial-ssot). Fail closed on drift.
5. Changing prices requires a **new catalog version** (or new offer id), then a binding digest update, then facade re-pin. Never edit only the site facade or ticket AC numbers.
6. Feature tickets MUST NOT rewrite pinned commercial facades with empty `conflictsWith`. Use an integration ticket after the offer catalog bump.
7. `wellmanifest/policy-dsl` may ADOPT plan ids for promo rules; it must not become a second price SSOT.
8. Public plan **names** follow `subactor/brand` vocabulary; amounts and entitlements stay in the offer pack.
9. An acceptance binds one `(offer_id, version, digest)`. A new revision needs a new acceptance; see [Acceptance of a revision](docs/STANDARD.md#acceptance-of-a-revision).

## Placement

| Field | Value |
| --- | --- |
| home | wellmanifest |
| shape | domain_pack |
| product content | HOME `subactor/offer` (ADOPT this standard) |

See also: `wellmanifest/new-project` commercial SSOT rules, `wellmanifest/modularity` single-exporter contracts, `wellmanifest/ssot` facade classification, `wellmanifest/merge` commercial disposition playbook.
