# Offer adoption standard

## Objects

| Object | Role | Owner |
| --- | --- | --- |
| Offer catalog | Versioned public commercial sheet | Product pack (`subactor/offer`) |
| Registry | Index of catalogs + bindings | Product pack |
| Site binding | Pin of `(offer_id, version, digest)` to one site | Product pack |
| Site facade | Generated/maintained mirror in the runtime repo | Runtime (ADOPT) |

## Invariants

1. At most one bindable `status=current` catalog per product-line id; archived versions remain for audit.
2. Binding digest MUST match catalog file bytes.
3. Facade commercial tuple (plan_id → amount/ops/twins/name) MUST match the bound catalog for every public plan.
4. Policy packs may ADOPT plan ids for promo rules; they must not own list prices.
5. Brand vocabulary HOMEs in `subactor/brand`; offer packs own amounts and entitlements only.
6. An acceptance covers exactly one `(offer_id, version, digest)`. A changed price, term or any other catalog byte needs a new acceptance; the older record stays unchanged as history.

## Acceptance of a revision

An acceptance record has the schema `wellmanifest.offer/acceptance/v1` and the
fields `offer_id`, `version` and `digest`. `operations/acceptance.py` compares it
with the catalog bytes:

| Status | Meaning |
| --- | --- |
| `NOT_ACCEPTED` | there is no acceptance record |
| `CURRENT` | the record names this exact revision |
| `REACCEPTANCE_REQUIRED` | the record names another offer, version or digest |

An invalid record or catalog is an error, never a status. The digest also catches
a price edited without a version bump. `CURRENT` proves only that the revisions
match: it does not prove who accepted, and it authorizes no payment or
publication. `examples/acceptance/` holds synthetic data. No runtime uses this
comparison yet; each product pack must adopt it separately.

## Adopting on a new site

1. Choose a current offer from the product registry (or publish a new catalog version).
2. Add `bindings/<site-id>.json` with the catalog digest in the product offer pack.
3. In the site repo, ADOPT the product offer pack and store a lock pointing at the binding.
4. Project the catalog into the site facade.
5. Gate CI with pin-check + facade drift before merge.

## Parallel work

Only one current binding per `site_id`. Feature tickets must not rewrite pinned facades; use an integration ticket after the offer catalog bump. Resolve divergent commercial worktrees with `wellmanifest/merge` dispositions (`superseded`, `regressive`, `rebuild`).
