# MAKE EUROPE GREAT AGAIN - ETS2 Economy Mod

Hardcore economy overhaul for ETS2. See `README.txt` for full details.

## Current Status

Core mod files are **done**. The following need to be done at home with ETS2 installed:

### TODO

1. **Generate truck price overrides** (REQUIRED)
   - Extract `def.scs` from ETS2 install directory using SCS Extractor or 7zip
   - Run: `python3 generate_truck_prices.py /path/to/extracted/def/`
   - This creates `def/vehicle/truck/` override files with correct unit names
   - Without this, truck prices stay vanilla (everything else already works)

2. **Verify unit names in override files** (IMPORTANT)
   - `def/damage_data.sii` uses unit name `damage_data : .damage` — check against your game's original `def/damage_data.sii` and update if different
   - `def/police_data.sii` uses unit name `police_data : .police` — same check needed
   - `def/economy_data.sii` uses `economy_data : economy.data.storage` — this one is well-documented and likely correct
   - `def/country/*/economy.sii` uses `economy_data : .economy` — may need adjustment

3. **Create mod icon** (OPTIONAL)
   - `mod_icon.jpg` — 276x162px, referenced in manifest.sii
   - Without it the mod works fine, just no icon in mod manager

4. **In-game testing checklist**
   - [ ] 500 km delivery pays ~€600-700
   - [ ] Fuel prices at pumps match country targets (e.g. Germany ~€1.98/L)
   - [ ] Truck wear: wheels show damage after ~5,000 km, need service at ~10,000 km
   - [ ] Engine/transmission wear accumulating as expected
   - [ ] AI drivers generate thin but positive margins
   - [ ] Fines feel punishing but fair (speeding €250-2500, red light €1500)
   - [ ] Cargo damage costs are noticeable (€350 per 1%)
   - [ ] Quick job pay is low enough to feel like a real employee salary

5. **Balance tuning** (after testing)
   - If income is too low/high, adjust `revenue_per_km` and `fixed_revenue` in `def/economy_data.sii`
   - If wear is too fast/slow, adjust rates in `def/damage_data.sii`
   - If fines are too harsh, adjust amounts in `def/police_data.sii`
   - Target: monthly net profit ~€4,600 at moderate skill, 8h/day, 22 days

## File Overview

| File | Status | Purpose |
|------|--------|---------|
| `manifest.sii` | Done | Mod metadata |
| `mod_description.txt` | Done | In-game description |
| `def/economy_data.sii` | Done | Core economy (income, costs, AI drivers) |
| `def/damage_data.sii` | Done, needs unit name verification | Truck wear rates |
| `def/police_data.sii` | Done, needs unit name verification | Traffic fines |
| `def/country/*/economy.sii` | Done (25 countries) | Fuel prices |
| `generate_truck_prices.py` | Done | Truck price generator script |
| `mod_icon.jpg` | Missing | Mod icon (optional) |
| `def/vehicle/truck/**` | Not generated yet | Truck price overrides (run script) |

## Key Design Numbers

- Revenue: €1.2/km + €40 base (vanilla: €17/km + €600)
- Truck prices: ~4x vanilla via `generate_truck_prices.py`
- Fuel: 2026 post-war diesel by country (€0.80-2.18/L)
- Wear: wheels service@10k km / replace@50k km, engine service@20k / replace@100k
- Monthly net: ~€4,666 (revenue €14,080 - fuel €6,500 - maintenance €2,914)
