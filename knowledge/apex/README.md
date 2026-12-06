# Apex Arena knowledge

Goal of the owner: beat the ~10–15 Global players ranked above them in Apex.
This folder collects what helps with that: meta statistics (picks, bans, win
rates by season and region), notes on specific opponents, and the owner's own
match records.

## Current status (2026-12-06)

**No pick/ban/usage statistics are stored yet.** Reasons, so a later session
does not repeat the dead ends:

- The Chinese community posts that publish per-season usage of the top 256
  (Bahamut 巴哈姆特 reposts of 陸服 data, NGA, bilibili, TapTap, Biligame wiki)
  could not be fetched from the cloud build environment (network policy allows
  GitHub only; Bahamut also refused the web fetcher).
- The official CN site publishes only schedules, not statistics.
- No public GitHub dataset of Apex picks/bans was found.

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
  "region": "global | cn | tw",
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
- For "is hero H meta": check `seasons/*` for the newest season of each region;
  China is ahead of Global, so CN popularity of a hero not yet released on
  Global is a forecast, not current Global meta.
- Say how large the sample is and how old it is.
