# Langrisser Mobile knowledge base (for AI lookup)

This folder is a reference database for an AI assistant answering the owner's
questions about Langrisser Mobile (Global server, Apex Arena). It is written for
grep/LLM retrieval, not for humans. It is **reference data, not executable
rules**: nothing here is loaded by `apex_engine`, and nothing here counts as a
verified mechanic under AGENTS.md (see "Trust levels").

## How to answer a question (procedure for the AI)

1. **Resolve the hero name.** The owner usually writes English Global names,
   sometimes Russian or Chinese nicknames. Look up `knowledge/names.json`
   (keys: EN, lower-case EN, RU, Traditional Chinese, wiki-Chinese spelling ->
   file slug). If not found, `grep -ri "<fragment>" knowledge/heroes/INDEX.md`.
2. **Open the hero file** `knowledge/heroes/<slug>.md`. One file holds:
   names, rarity, unit type, factions, talent (EN + ZH), classes with max
   stats, EN skill tree by class slot, full ZH skill list with cost/cd/range,
   exclusive equipment (EN + ZH), rune skill, soldiers, bonds, heart bonds,
   a recommended build and community tags.
3. **Cross-hero questions** ("who can dispel", "which skills ignore guard",
   "all fliers with cd≤2 AoE"): grep across `knowledge/heroes/*.md` and
   `knowledge/catalog/`. English keywords work on EN text; for precise
   numbers use the ZH text or `raw/nothingkane/effects.json` (see below).
4. **Items / soldiers / enchant sets**: `catalog/equipment_en.md`,
   `catalog/exclusive_equipment_en.md`, `catalog/sp_equipment_en.md`,
   `catalog/enchant_sets_en.md`, `catalog/soldiers_en.md` (+ `*_zh.jsonl`).
5. **Damage math / mechanics**: `mechanics/README.md`.
6. **Apex meta, bans, opponents**: `apex/README.md`.
   **Rule (owner's decision, 2026-12-06): determine the Global meta from the
   Chinese (CN) statistics at the date the relevant hero was released in CN,
   because Global lags China. The knowledge base holds no Global Apex
   statistics; do not answer "current Global meta" from old Global reports.**
7. Always say which source a number came from, and whether it is the Global
   English text or the Chinese text. If the two disagree, report both: China/TW
   is ahead of Global and may show a later rebalance.

## File map

| Path | Content | Language |
|---|---|---|
| `heroes/INDEX.md` | one row per hero: slug, EN, RU, ZH, rarity, unit type, factions | EN/RU/ZH |
| `heroes/<slug>.md` | everything about one hero (277 files) | EN + ZH |
| `names.json` | any known name -> slug | all |
| `catalog/skills_common_en.md` | 181 learnable (class) skills | EN/RU |
| `catalog/skills_personal_en.md` | personal skills grouped by hero | EN/RU |
| `catalog/skills_zh.jsonl` | 916 skills, one JSON per line, with owners | ZH |
| `catalog/soldiers_en.md` / `soldiers_zh.jsonl` | soldiers incl. SP, stats, owners, type advantage (ZH) | EN / ZH |
| `catalog/equipment_en.md` / `equipment_zh.jsonl` | common gear, max stats, effects | EN / ZH |
| `catalog/exclusive_equipment_en.md` | exclusive gear with Global release dates where known | EN |
| `catalog/enchant_sets_en.md` | enchantment (chant) sets 2/4-piece bonuses | EN |
| `catalog/covenant_*_en.md` | covenant/signet: Weather, Einherjar | EN |
| `catalog/runes_zh.jsonl` | rune (鑄紋) skills | ZH |
| `raw/nothingkane/effects.json` | 1,587 skill texts parsed into fields: multipliers, buffs/debuffs, values, cooldowns | ZH |
| `raw/nothingkane/battle-formulas.md` | damage formula notes (2018 decompile + wiki calculator) | ZH |
| `raw/bannernews/*.json` | full extracted bannernews tables (builds, bonds, class stats) | RU/EN |
| `mechanics/` | how to use the formula sources in this repo | EN |
| `apex/` | Apex Arena: 2025–2026 CN/JP stats (`stats_2025_2026.json`, verified flags; no Global stats), format, opponents | EN/RU |

Name columns: **EN** is the Global English name (bannernews), **RU** the Russian
community name, **ZH** the Traditional Chinese name from the TW client.
Factions are given as an English gloss + Chinese keyword; the English gloss is
an approximation, not an official string.

## Useful queries

```bash
# find a hero by any name fragment
grep -i "lana" knowledge/heroes/INDEX.md
# who has a skill mentioning "cannot be dispelled" and teleport
grep -il "teleport" knowledge/heroes/*.md | xargs grep -il "cannot be dispelled"
# every hero that can use a given soldier
grep -l "Fairy Spirit Prophet" knowledge/heroes/*.md
# skills with cooldown >= 7 (ZH effects table)
python3 -c "import json;R=json.load(open('knowledge/raw/nothingkane/effects.json'))['records'];print(sorted((r['cooldown'],r['name']) for r in R if r['kind']=='技能' and (r['cooldown'] or 0)>=7))"
# highest physical AoE multiplier
python3 -c "import json;R=json.load(open('knowledge/raw/nothingkane/effects.json'))['records'];print(max((d['multiplier'],r['name']) for r in R for d in r['damage'] if d['dtype']=='物理' and d['scope']=='範圍'))"
```

`effects.json` field meanings: `raw/nothingkane/ADR-002-effect-fields.md`.
Parsing is rule-based (≈78% sentence coverage, ~70–80% of effects fully correct
outside the golden set); confirm important numbers against the `raw` sentence.

## Sources, freshness and trust levels

| Source | Snapshot | What it gives | Trust |
|---|---|---|---|
| [bannernews/langrisser](https://github.com/bannernews/langrisser) (site bannernews.github.io) | commit `6f58c7f`, 2026-11-27 | EN/RU texts as on Global, skill trees, class stats, builds, bonds, gear, soldiers | community translation of game text; builds are opinions |
| [nothingkane/game-data](https://github.com/nothingkane/game-data) `夢幻模擬戰/` | commit `5fae542`, 2026-10-14 | TW client screen reads (2026-10) + Biligame wiki crawl (2026-06): skills, talents, gear, runes, soldiers, parsed effects, formulas | game text, OCR/crawl noise possible; `analysis`/tags are a player's reading |

Matching of Chinese and English heroes: 258 by identical class base stats in
both sources, 7 manual, 12 heroes exist only in the English source (newer
releases) and none only in Chinese. See `name_match:` in each hero file.

Trust rules (from AGENTS.md): skill text describes intent, not event order,
rounding or hidden timing. Anything here stays a hypothesis for the engine until
a Global observation follows `docs/MECHANIC_CASE_TEMPLATE.md`. Use the data
freely for advice; do not paste it into executable rulesets.

## Regenerating

```bash
git clone https://github.com/nothingkane/game-data /tmp/gd            # folder 夢幻模擬戰
git clone https://github.com/bannernews/langrisser /tmp/bn
mkdir -p /tmp/bn_json && for f in en_data heroesDat_en itemDat_en persItemDat_en soldDat_en soldDat_sp_en bondDat_en; do
  node scripts/knowledge/extract_bannernews.js /tmp/bn/js/$f.js /tmp/bn_json/$f.json; done
python3 scripts/knowledge/build_knowledge.py --nothingkane /tmp/gd/夢幻模擬戰 \
  --bannernews /tmp/bn_json --bannernews-site /tmp/bn
```

`heroes/`, `catalog/`, `raw/`, `names.json` are regenerated; `README.md`,
`apex/` and `mechanics/` are hand-written and kept.
