#!/usr/bin/env python3
"""
MAKE EUROPE GREAT AGAIN - Truck Price Generator

This script extracts truck chassis definitions from your ETS2 game files
and generates price override .sii files with a 4x price multiplier.

HOW TO USE:
1. Extract your game's def.scs using SCS Extractor or 7zip
   (find def.scs in your ETS2 install directory, e.g.:
    C:\Program Files (x86)\Steam\steamapps\common\Euro Truck Simulator 2\def.scs)
2. Run this script pointing to the extracted def/ folder:
   python3 generate_truck_prices.py /path/to/extracted/def/
3. The script will create truck price override files in this mod's def/vehicle/ folder

The script:
- Scans all chassis .sii files for price attributes
- Multiplies each price by PRICE_MULTIPLIER (default 4.0)
- Writes override files with the correct unit names
"""

import os
import re
import sys
import argparse

PRICE_MULTIPLIER = 4.0
MOD_DIR = os.path.dirname(os.path.abspath(__file__))


def find_chassis_files(def_dir):
    """Find all chassis .sii files in the game's def directory."""
    chassis_files = []
    truck_dir = os.path.join(def_dir, "vehicle", "truck")
    if not os.path.isdir(truck_dir):
        print(f"ERROR: {truck_dir} not found. Make sure you extracted def.scs correctly.")
        sys.exit(1)

    for root, dirs, files in os.walk(truck_dir):
        for f in files:
            if f.endswith(".sii"):
                full_path = os.path.join(root, f)
                # Check if this file contains chassis data with a price
                chassis_files.append(full_path)
    return chassis_files


def extract_unit_and_price(filepath):
    """Extract the unit name and price from a chassis .sii file."""
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # Find unit definition: accessory_chassis_data : unit.name {
    unit_match = re.search(
        r"accessory_chassis_data\s*:\s*(\S+)\s*\{", content
    )
    if not unit_match:
        return None, None

    unit_name = unit_match.group(1)

    # Find price attribute
    price_match = re.search(r"^\s*price:\s*(\d+)", content, re.MULTILINE)
    if not price_match:
        return unit_name, None

    price = int(price_match.group(1))
    return unit_name, price


def generate_override(unit_name, vanilla_price, rel_path):
    """Generate an override .sii file with multiplied price."""
    new_price = int(vanilla_price * PRICE_MULTIPLIER)

    return f"""SiiNunit
{{

# MAKE EUROPE GREAT AGAIN - Truck price override
# Original price: {vanilla_price:,} EUR
# MEGA price:     {new_price:,} EUR (x{PRICE_MULTIPLIER:.0f})

accessory_chassis_data : {unit_name}
{{
\tprice: {new_price}
}}

}}
"""


def main():
    parser = argparse.ArgumentParser(
        description="Generate truck price overrides for MAKE EUROPE GREAT AGAIN mod"
    )
    parser.add_argument(
        "def_dir",
        help="Path to extracted def/ directory from ETS2's def.scs",
    )
    parser.add_argument(
        "--multiplier",
        type=float,
        default=PRICE_MULTIPLIER,
        help=f"Price multiplier (default: {PRICE_MULTIPLIER})",
    )
    args = parser.parse_args()

    global PRICE_MULTIPLIER
    PRICE_MULTIPLIER = args.multiplier

    print(f"Scanning {args.def_dir} for truck chassis files...")
    chassis_files = find_chassis_files(args.def_dir)
    print(f"Found {len(chassis_files)} .sii files to scan\n")

    created = 0
    skipped = 0
    total_vanilla = 0
    total_mega = 0

    for filepath in chassis_files:
        unit_name, price = extract_unit_and_price(filepath)
        if unit_name is None or price is None or price == 0:
            skipped += 1
            continue

        # Get relative path from the def/ directory
        rel_path = os.path.relpath(filepath, args.def_dir)
        output_path = os.path.join(MOD_DIR, "def", rel_path)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        override_content = generate_override(unit_name, price, rel_path)
        with open(output_path, "w") as f:
            f.write(override_content)

        new_price = int(price * PRICE_MULTIPLIER)
        print(f"  {rel_path}: {price:>10,} EUR -> {new_price:>10,} EUR")
        total_vanilla += price
        total_mega += new_price
        created += 1

    print(f"\n{'='*60}")
    print(f"Created: {created} price override files")
    print(f"Skipped: {skipped} files (no chassis data or no price)")
    print(f"Average vanilla price: {total_vanilla // max(created, 1):,} EUR")
    print(f"Average MEGA price:    {total_mega // max(created, 1):,} EUR")
    print(f"\nOverride files written to: {os.path.join(MOD_DIR, 'def', 'vehicle')}")


if __name__ == "__main__":
    main()
