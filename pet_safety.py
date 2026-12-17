#!/usr/bin/env python3
"""Zero-dependency offline Dog & Cat Toxic Food/Plant/OTC Medication Checker + RER/MER Calorie Calculator + x402 v2 client."""
from __future__ import annotations

import argparse
import base64
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "pet_safety_db.json"
BASE_URL = "https://bramble-and-bark-co.vercel.app"

LIFE_STAGE_FACTORS = {
    ("dog", "neutered_adult"): 1.6,
    ("dog", "intact_adult"): 1.8,
    ("dog", "weight_loss"): 1.0,
    ("dog", "active_working"): 2.4,
    ("dog", "puppy"): 2.5,
    ("dog", "senior"): 1.3,
    ("cat", "neutered_adult"): 1.2,
    ("cat", "intact_adult"): 1.4,
    ("cat", "weight_loss"): 0.8,
    ("cat", "active_working"): 1.6,
    ("cat", "kitten"): 2.5,
    ("cat", "senior"): 1.1,
}


def load_entries() -> list[dict]:
    raw = json.loads(DB_PATH.read_text(encoding="utf-8"))
    return raw.get("items") or raw.get("entries") or (raw if isinstance(raw, list) else [])


def lookup_item(query: str, species: str = "both") -> list[dict]:
    q = query.strip().lower()
    entries = load_entries()
    exact, partial = [], []
    for e in entries:
        name = str(e.get("name") or "").lower()
        aliases = [str(a).lower() for a in (e.get("aliases") or [])]
        if q == name or q in aliases:
            exact.append(e)
        elif q in name or any(q in a for a in aliases) or q in str(e.get("active_toxin") or "").lower():
            partial.append(e)
    hits = exact or partial
    out = []
    for h in hits[:5]:
        rec = {
            "name": h.get("name"),
            "category": h.get("category"),
            "dog": h.get("dog"),
            "cat": h.get("cat"),
        }
        if species == "dog":
            rec.pop("cat", None)
        elif species == "cat":
            rec.pop("dog", None)
        out.append(rec)
    return out


def calc_calories(weight_lb: float, species: str = "dog", stage: str = "neutered_adult", kcal_per_cup: float = 380.0) -> dict:
    if weight_lb < 0.5 or weight_lb > 330:
        raise ValueError("weight_lb must be between 0.5 and 330 lb")
    if kcal_per_cup <= 0:
        raise ValueError("kcal_per_cup must be positive")
    kg = weight_lb * 0.45359237
    rer = 70.0 * (kg ** 0.75)
    factor = LIFE_STAGE_FACTORS.get((species, stage), 1.6 if species == "dog" else 1.2)
    mer = rer * factor
    cups = mer / kcal_per_cup
    return {
        "species": species,
        "life_stage": stage,
        "weight_lb": round(weight_lb, 1),
        "weight_kg": round(kg, 2),
        "rer_kcal": round(rer),
        "mer_factor": factor,
        "daily_kcal": round(mer),
        "cups_per_day": round(cups, 2),
        "cups_per_meal_2x": round(cups / 2.0, 2),
        "max_treat_kcal_10pct": round(mer * 0.10),
        "hydration_ml_per_day": round(kg * 60.0),
    }


def probe_x402(slug: str) -> dict:
    url = f"{BASE_URL}/api/x402/{slug}"
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "pet-safety-cli/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return {"status": r.status, "url": url}
    except urllib.error.HTTPError as exc:
        hdr = exc.headers.get("PAYMENT-REQUIRED") or exc.headers.get("payment-required") or ""
        dec = json.loads(base64.b64decode(hdr).decode("utf-8")) if hdr else {}
        acc = (dec.get("accepts") or [{}])[0]
        return {
            "status": exc.code,
            "url": url,
            "x402Version": dec.get("x402Version"),
            "network": acc.get("network"),
            "amount_micro_usdc": acc.get("amount"),
            "payTo": acc.get("payTo"),
        }


def main() -> int:
    ap = argparse.ArgumentParser(description="Offline 201-item Dog & Cat Toxicology Checker + RER/MER Calorie Calculator")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_chk = sub.add_parser("check", help="Check whether a food, plant, or OTC medicine is safe for dogs/cats")
    p_chk.add_argument("query", help="Item name (e.g. grapes, xylitol, lilies, ibuprofen, blueberries)")
    p_chk.add_argument("--species", choices=["dog", "cat", "both"], default="both")

    p_cal = sub.add_parser("calories", help="Calculate exact veterinary RER/MER daily calories and bowl scoops")
    p_cal.add_argument("--weight-lb", type=float, required=True)
    p_cal.add_argument("--species", choices=["dog", "cat"], default="dog")
    p_cal.add_argument("--stage", default="neutered_adult")
    p_cal.add_argument("--kcal-per-cup", type=float, default=380.0)

    p_x = sub.add_parser("x402-probe", help="Inspect live $0.01 Base USDC x402 v2 payment terms for Bramble & Bark Pet APIs")
    p_x.add_argument("--slug", default="pet-api-001-toxic-food-plant-checker")

    args = ap.parse_args()
    if args.cmd == "check":
        print(json.dumps({"query": args.query, "matches": lookup_item(args.query, args.species)}, indent=2))
    elif args.cmd == "calories":
        print(json.dumps(calc_calories(args.weight_lb, args.species, args.stage, args.kcal_per_cup), indent=2))
    elif args.cmd == "x402-probe":
        print(json.dumps(probe_x402(args.slug), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
