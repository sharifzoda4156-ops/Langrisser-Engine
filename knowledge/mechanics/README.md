# Mechanics and formulas — where to look

Ordered from most to least trustworthy for Global play:

1. **This repository's audited research** (read before quoting a formula):
   - `docs/FORMULA_RESEARCH.md` — calculator probes with exact decimals.
   - `docs/FORMULA_AUDIT_2026-11-15.md` — which claims of the independent report hold.
   - `docs/FORMULA_INDEPENDENT_REVIEW.md` — the independent report itself.
   - `docs/CHINA_FORMULA_FOLLOWUP_2026-11-15.md` — open validation cases.
   - `docs/AOE_TERRAIN_PROBE.md`, `docs/TERRAIN_LAB.md`, `docs/GUARD_LAB.md`,
     `docs/COMBAT_POOLS_LAB.md`, `docs/HIT_SEQUENCE_LAB.md`, `docs/ACTION_LIFECYCLE.md`.
   - `data/mechanics/*.json` — machine-readable cases.
2. `knowledge/raw/nothingkane/battle-formulas.md` (ZH) — formulas from a 2018
   client decompile plus the wiki damage calculator: army-type advantage table,
   damage pipeline, crit, terrain. Old; parameters may have changed since 2018.
3. `knowledge/raw/nothingkane/battle-system.json` — army type ids and the
   advantage triangle as data.
4. `knowledge/raw/nothingkane/effects.json` — every skill/talent/gear/soldier
   text split into numeric fields (multipliers, buff/debuff values, durations).

Quick facts that are safe to state (all sources agree):

- Army triangle: Infantry > Lancer > Cavalry > Infantry. Flier/Archer, Mage/
  Holy-Demon and Assassin relations: see the advantage/weakness columns in
  `catalog/soldiers_zh.jsonl` (`advantage`, `weakness`) and battle-formulas.md.
- AoE multipliers in skill text (e.g. 0.33x) are not comparable to single-target
  multipliers (1.5x); see FORMULA_RESEARCH.md for how the calculator treats them.

When the owner asks "how much damage will X do to Y", give a range from the
calculator formula, say which inputs are unknown (gear, enchant, bonds,
soldier training), and never present it as a verified Global result.
