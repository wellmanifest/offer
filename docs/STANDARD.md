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

## Adopting on a new site

1. Choose a current offer from the product registry (or publish a new catalog version).
2. Add `bindings/<site-id>.json` with the catalog digest in the product offer pack.
3. In the site repo, ADOPT the product offer pack and store a lock pointing at the binding.
4. Project the catalog into the site facade.
5. Gate CI with pin-check + facade drift before merge.

## Parallel work

Only one current binding per `site_id`. Feature tickets must not rewrite pinned facades; use an integration ticket after the offer catalog bump. Resolve divergent commercial worktrees with `wellmanifest/merge` dispositions (`superseded`, `regressive`, `rebuild`).
