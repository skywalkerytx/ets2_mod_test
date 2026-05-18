MAKE EUROPE GREAT AGAIN - ETS2 Economy Overhaul
================================================

A hardcore economy mod for experienced ETS2 players who want the real
European trucking experience: thin margins, expensive fuel, expensive
trucks, and parts that actually wear out.


INSTALLATION
------------

1. Copy this entire folder (ets2_mod/) into your ETS2 mod directory:
   - Windows: Documents\Euro Truck Simulator 2\mod\
   - Linux:   ~/.local/share/Euro Truck Simulator 2/mod/

2. Rename the folder to "MEGA_economy" (or any name you prefer)

3. Launch ETS2, go to Mod Manager, enable "MAKE EUROPE GREAT AGAIN"

4. Start a new profile for the best experience (existing saves will
   work but the economy shift will be sudden)


TRUCK PRICES (REQUIRES EXTRA STEP)
-----------------------------------

Truck prices require per-model overrides with exact unit names from
your game version. A Python script is included to generate these:

1. Extract your game's def.scs:
   - Find def.scs in your ETS2 install directory
   - Use SCS Extractor (https://modding.scssoft.com/wiki/Documentation/Tools/Game_Archive_Extractor)
     or 7zip to extract it to a temporary folder

2. Run the generator:
   python3 generate_truck_prices.py /path/to/extracted/def/

   Options:
   --multiplier 4.0    (default, trucks cost 4x more)

3. The script creates def/vehicle/truck/ overrides in this mod folder

Without this step, truck prices remain vanilla. Everything else
(income, fuel, wear, fines) works out of the box.


WHAT THIS MOD CHANGES
---------------------

INCOME (def/economy_data.sii)
  - Revenue per km: 1.2 EUR (was 17)
  - Fixed per delivery: 40 EUR (was 600)
  - 500 km delivery pays ~640 EUR (was ~9,100)
  - Monthly net profit: ~4,600 EUR (was ~190,000)

FUEL PRICES (def/country/*/economy.sii)
  - Real 2026 European diesel prices per country
  - Germany: 1.98 EUR/L | France: 2.18 EUR/L | Poland: 1.55 EUR/L
  - Cheapest: Russia 0.80 EUR/L | Most expensive: France 2.18 EUR/L

TRUCK WEAR (def/damage_data.sii)
  - Wheels: service every 10,000 km, replace every 50,000 km
  - Engine: service every 20,000 km, replace every 100,000 km
  - Transmission: service every 10,000 km, replace every 50,000 km

FINES (def/police_data.sii)
  - Speeding: 250-2,500 EUR (was 100-400)
  - Red light: 1,500 EUR (was 140)
  - Crash: 5,000 EUR (was 500)
  - Abandoned job: 25,000 EUR (was 12,000)

OTHER
  - Cargo damage cost: 350 EUR per 1% (was 145)
  - Truck resale: 30% (was 35%)
  - Garage prices increased
  - AI driver wages increased, margins thinner
  - Currency rates updated to 2026 values
  - Fuel discount at own garage: 10% (was 15%)


TIPS FOR NEW PLAYERS
--------------------

- Start with quick jobs (employee work) to build up cash
- Take bank loans to buy your first truck — saving up takes years
- Plan fuel stops — crossing into cheaper countries saves real money
- Drive carefully — fines and cargo damage eat into thin margins
- Service your truck regularly — wheel wear is expensive if ignored
- Take skill training seriously — ADR, heavy, fragile cargo pay more
- Urgent deliveries pay 50% bonus but the time pressure is real


COMPATIBILITY
-------------

- Should work with most ETS2 versions (no compatible_versions lock)
- May conflict with other economy mods — use only one economy mod
- Compatible with map DLCs (fuel prices only apply to countries present)
- The damage_data.sii overrides may need unit name adjustments for
  some game versions — see comments in the file


CREDITS & DATA SOURCES
-----------------------

Fuel prices: fuel-prices.eu (May 2026 data)
Salary data: EU trucking industry reports 2025-2026
Wear intervals: based on real truck maintenance schedules
Fine amounts: French/German traffic law 2026
