# Apex Arena knowledge

Goal of the owner: beat the ~10–15 Global players ranked above them in Apex.
This folder collects what helps with that: meta statistics (picks, bans, win
rates by season and region), notes on specific opponents, and the owner's own
match records.

## Current status (2026-12-06)

**Statistics 2025–2026 are in `stats_2025_2026.json`** (83 records: seasons,
tournaments, hero stats, role ranks, rule updates for CN and JP), with the
full write-up in `research_2025_2026_gpt.md`. They were compiled by an external
AI research run and supplied by the owner. Every record has:

- `slug` / `slugs` — hero file in `knowledge/heroes/` (null where unknown),
- `verification` — `checked_against_source_2026-12-06` (numbers re-read on the
  source page: GameWith JP S21, CN S25 schedule) or `unverified` (everything else: CN community posts, tiers, video
  titles, Reddit). Treat `unverified` as a lead, not a fact.

What the checked sources actually say (use this when answering):

- Global statistics were removed from this base on the owner's decision
  (2026-12-06): the published Global reports are old, partial and lag behind
  China. Do not rebuild them. Determine the Global meta from **CN statistics at
  the date the relevant hero came out in CN** (rule in `knowledge/README.md`).
- JP S21 (GameWith, updated 2026-06-05, in-game data, no denominators): win
  Dragonslayer 59.44, Nonorin 56.70, Sword of Light & Shadow 56.01; first-ban
  Dragonslayer 68.62, Enya 29.84, SP Bozel 23.21; lineup (box of 15) top 15:
  Dragonslayer, Enya, Sylrna, Gazesuccubus, Eshean, Brightsummoner, Celice,
  Randele, Sovereign of the Ice Abyss, Awakened One, SP Luna, SP Landius,
  SP Tiaris, Liana, Ymir; deployed: Brightsummoner > Enya > Sylrna; first pick:
  Enya > Sylrna > Dragonslayer.

The newest CN material (S26, 2026) only names
heroes in video titles; no CN-wide pick/ban percentages were found.

Name mapping notes (made in this repo, not in the source): 索尼娅 (LLR) and
光と闇の抗命者 -> `heaven-defier`; 幽瞳幻惑使 -> `gazesuccubus`; Celica/赛利卡 ->
`celice`; 穆宁 -> `mullin`; 维坦 -> `wehttam`; 神降者 -> `apotheosis`;
天祐の使徒 -> `lightbringer`; 艾露莎 -> `erza` (uncertain). Nonorin has no hero
file yet. Nicknames 二公主, 光头, 雷丘, 雷克, 王一平 are left unmapped.

Earlier dead ends (so a later session does not repeat them): from the cloud
build environment only GitHub is reachable by curl/git; Bahamut, NGA, bilibili,
TapTap and the Biligame wiki are blocked, and the official CN site has
schedules and patch notes but no hero statistics.

Known facts with sources:

| Fact | Source |
|---|---|
| CN Apex (巅峰竞技场) S24 knockout ran in January 2026 | [official notice 2026-01-19](https://mz.zlongame.com/jx/mzgg/20260119/25796.html) |
| CN S25: points stage ended 2026-05-14; knockout Top 256 on 05-16, 128 on 05-17, 64 on 05-19, 32 on 05-21, 16 on 05-23, quarterfinals 05-24, semifinals 05-30, final 05-31 | [official notice 2026-05-06](https://mz.zlongame.com/jx/mzgg/20260506/26386.html) |
| A new CN Apex map 「轮回烬峰」 was introduced around June 2026 | [moyuanlab article](https://moyuanlab.com/langrisser/guide-054fd2edb8ec/) |
| Historical CN top-256 usage tables exist for old seasons S4, S7, S9 (2019–2020) | [S4](https://forum.gamer.com.tw/C.php?bsn=33596&snA=14791), [S7](https://forum.gamer.com.tw/C.php?bsn=33596&snA=16815), [S9](https://forum.gamer.com.tw/C.php?bsn=33596&snA=17693) |

Useful places for future collection (open them from a normal browser, then
paste the text into a season file):

- moyuanlab.com/langrisser — CN mechanics lab, ~640 articles incl. Apex
  suppression/counter studies; tools: BP simulator `mzbp.moyuanlab.com`,
  Apex placement simulator `mzdt.moyuanlab.com`, skill timing table
  `mzcssd.moyuanlab.com`.
- YouTube "Apex Arena Season N Top 256" recordings (Global): lineups and bans
  are visible in the draft screen.

## Data layout

### `seasons/<region>-S<NN>.json`

```json
{
  "region": "cn | tw | jp",
  "season": 25,
  "dates": {"points_end": "2026-05-14", "final": "2026-05-31"},
  "sample": "top256 | top16 | owner-matches",
  "source": "URL or 'owner observation'",
  "collected": "YYYY-MM-DD",
  "heroes": [
    {"hero": "<slug from knowledge/names.json>", "picks": 0, "bans": 0, "wins": 0, "games": 0}
  ],
  "notes": "free text: map, rule changes, notable strategies"
}
```

Leave a number `null` when unknown rather than guessing. Use slugs from
`knowledge/names.json` so the hero files can be joined.

### `opponents/<player>.md`

One file per top Global player the owner wants to beat:

```markdown
# <player name>
server/guild:
rank seen: <rank> on <date>
## heroes owned / seen (slug: notes on build, SP, exclusive)
## typical bans
## typical first picks and openers
## games vs owner (date, result, what decided it)
## exploitable habits
```

### `matches/<date>-<opponent>.md`

The owner's own games: both drafts, map, what happened turn by turn in short
form, result, lesson. Ten to twenty of these are worth more than global
statistics for beating specific opponents.

## How the AI should use this

- For "what to ban vs X": read `opponents/X.md`, then the hero files of their
  core heroes, then suggest bans with the reason taken from skill text.
- For "is hero H meta on Global": find the CN release date of H (or of the
  newest hero in question), then use the CN statistics nearest to that date
  (`stats_2025_2026.json`, region CN). Say that Global is inferred from CN.
- Say how large the sample is and how old it is.
