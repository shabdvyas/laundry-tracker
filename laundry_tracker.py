#!/usr/bin/env python3
"""Laundry Tracker - log loads, detergent use, and what needs washing next."""
import json, os, sys
from datetime import date

DATA_FILE = os.path.join(os.path.dirname(__file__), "laundry.json")
LOAD_TYPES = {"whites": 40, "colours": 30, "delicates": 20, "towels": 60, "bedding": 60}

def load():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f: return json.load(f)
    return {"loads": [], "detergent_ml": 1000}

def save(d):
    with open(DATA_FILE, "w") as f: json.dump(d, f, indent=2)

def add_load(data, load_type, items):
    if load_type not in LOAD_TYPES:
        raise ValueError(f"Unknown load type. Choose from: {', '.join(LOAD_TYPES)}")
    if items <= 0: raise ValueError("Item count must be positive.")
    data["loads"].append({"date": str(date.today()), "type": load_type,
                          "items": items, "temp_c": LOAD_TYPES[load_type]})
    data["detergent_ml"] = max(0, data["detergent_ml"] - 40)
    return data["loads"][-1]

def summary(data):
    total_items = sum(l["items"] for l in data["loads"])
    by_type = {}
    for l in data["loads"]: by_type[l["type"]] = by_type.get(l["type"], 0) + 1
    return {"loads": len(data["loads"]), "items": total_items,
            "by_type": by_type, "detergent_ml_left": data["detergent_ml"],
            "washes_left": data["detergent_ml"] // 40}

def demo():
    data = {"loads": [], "detergent_ml": 1000}
    for t, n in [("colours", 12), ("whites", 8), ("towels", 5)]:
        add_load(data, t, n)
    s = summary(data)
    print("Laundry Tracker - Summary")
    print(f"Loads done: {s['loads']} | Items washed: {s['items']}")
    print(f"By type: {s['by_type']}")
    print(f"Detergent left: {s['detergent_ml_left']} ml (~{s['washes_left']} washes left)")
    print("Tip: wash towels at 60C, delicates at 20C - see LOAD_TYPES in the code.")

def main():
    if "--demo" in sys.argv: demo(); return
    data = load()
    while True:
        print("\n=== Laundry Tracker ===")
        print("1. Log a load  2. Summary  3. Add detergent (ml)  4. Exit")
        choice = input("Choose (1-4): ").strip()
        if choice == "1":
            print("Types:", ", ".join(LOAD_TYPES))
            t = input("Load type: ").strip().lower()
            try:
                n = int(input("Number of items: "))
                entry = add_load(data, t, n); save(data)
                print(f"Logged: {entry['type']} load, {n} items at {entry['temp_c']}C.")
            except ValueError as e: print("Error:", e)
        elif choice == "2":
            s = summary(data)
            print(f"Loads: {s['loads']} | Items: {s['items']} | By type: {s['by_type']}")
            print(f"Detergent left: {s['detergent_ml_left']} ml (~{s['washes_left']} washes)")
        elif choice == "3":
            try:
                data["detergent_ml"] += int(input("ml added: ")); save(data); print("Updated.")
            except ValueError: print("Enter a number.")
        elif choice == "4":
            print("Goodbye!"); break
        else: print("Please choose 1-4.")

if __name__ == "__main__":
    main()
