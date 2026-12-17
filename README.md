# Offline Dog & Cat Toxic Food, Houseplant & OTC Med Checker + RER/MER Calorie CLI (`x402 v2` & MCP)

[![x402scan](https://img.shields.io/badge/x402scan-24%20Live%20v2%20Endpoints-10b981)](https://www.x402scan.com/server/9099a5c0-130e-4b87-86c8-452a357aff1e)
[![Live Browser Tool](https://img.shields.io/badge/Free%20Offline%20Web%20Tool-201%20Items-1A3A2E)](https://bramble-and-bark-co.vercel.app/tools/)
[![Remote MCP](https://img.shields.io/badge/Remote%20MCP-Streamable%20HTTP-2563eb)](https://bramble-and-bark-co.vercel.app/api/mcp)
[![License: MIT](https://img.shields.io/badge/License-MIT-C86D3B)](LICENSE)

Zero-dependency Python 3 CLI and **201-entry open JSON veterinary reference dataset** covering human foods, holiday treats, indoor houseplants, yard plants, and common OTC medications for dogs and cats — plus an exact veterinary `RER = 70 × kg^0.75` / `MER` daily calorie & bowl-portion calculator.

Use it offline in Python, in the browser with zero signup at **[bramble-and-bark-co.vercel.app/tools/](https://bramble-and-bark-co.vercel.app/tools/)**, or programmatically from any AI agent via **Remote MCP** or **`$0.01` Base USDC `x402 v2` pay-per-call micro-APIs**.

> *Educational reference only — always call your veterinarian or ASPCA Animal Poison Control `(888) 426-4435` immediately if your pet ingests a toxin.*

## Quickstart (Zero Dependencies)

```bash
# 1. Check whether grapes are safe for dogs or cats
python3 pet_safety.py check grapes

# 2. Check lilies specifically for cats
python3 pet_safety.py check lilies --species cat

# 3. Calculate exact daily veterinary calories, bowl portions & hydration for a 35 lb dog
python3 pet_safety.py calories --weight-lb 35 --species dog --stage neutered_adult

# 4. Inspect live $0.0101 Base USDC x402 v2 terms (no wallet required)
python3 pet_safety.py x402-probe --slug pet-api-001-toxic-food-plant-checker
```

## Live Pay-Per-Call Veterinary & Pet Care `x402 v2` Micro-APIs ($0.01 Base USDC · Zero API Keys)

| Endpoint | Price (Base USDC) | Free Sample Route |
| --- | --- | --- |
| `/api/x402/pet-api-001-toxic-food-plant-checker` | `$0.0101` | [`/api/agent-sample/pet-api-001-toxic-food-plant-checker`](https://bramble-and-bark-co.vercel.app/api/agent-sample/pet-api-001-toxic-food-plant-checker?item=grapes&species=dog) |
| `/api/x402/pet-api-002-daily-calorie-portion-calc` | `$0.0102` | [`/api/agent-sample/pet-api-002-daily-calorie-portion-calc`](https://bramble-and-bark-co.vercel.app/api/agent-sample/pet-api-002-daily-calorie-portion-calc?weight_lb=35&species=dog) |
| `/api/x402/pet-api-003-breed-care-travel-profile` | `$0.0103` | [`/api/agent-sample/pet-api-003-breed-care-travel-profile`](https://bramble-and-bark-co.vercel.app/api/agent-sample/pet-api-003-breed-care-travel-profile?breed=french%20bulldog) |

- **Remote MCP Server:** `https://bramble-and-bark-co.vercel.app/api/mcp` (`search_pet_catalog`, `check_pet_food_safety`, `get_pet_quote`, `get_x402_payment_terms`, `verify_usdc_settlement`)
- **Printable Emergency Vet Fridge Chart + Sitter Pack ($2.99 300 DPI PDF):** [bramble-and-bark-co.vercel.app/guides/guide-002-pet-emergency-toxins-fridge-chart/](https://bramble-and-bark-co.vercel.app/guides/guide-002-pet-emergency-toxins-fridge-chart/)
- **Full 24-SKU Luxury Pet Storefront (US/CA Free Shipping · Stripe & Base USDC):** [bramble-and-bark-co.vercel.app](https://bramble-and-bark-co.vercel.app/)

## License

MIT
