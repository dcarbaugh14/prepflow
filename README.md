# PrepFlow

**A deterministic, constraint-aware meal-planning validator built in Python.**

PrepFlow ensures weekly batch-cooked meal plans strictly follow food-safety, freshness, dietary, and budget rules before generating copy-paste ingredient blocks for Cronometer.

## The Problem
LLM-generated meal plans frequently hallucinate ingredients, ignore cross-cutting constraints (like allergies or multi-day shelf life), and overshoot grocery budgets.

## Current MVV (v0.1 - `validator.py`)
A zero-dependency Python guardrail script that validates a 5-day meal plan against three hard gates:
- **Shellfish Allergy Gate:** Blocks any recipe containing shellfish or related allergens.
- **Shelf-Life Sequencing Gate:** Enforces finfish meals on Days 1-2 for food safety and peak quality.
- **Budget Gate:** Verifies total estimated grocery cost stays under $200.
- **Cronometer Exporter:** Outputs clean, plain-text ingredient blocks with serving counts only when a plan is `APPROVED`.

## Quickstart
```bash
python3 validator.py
ls

