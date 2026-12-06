#!/usr/bin/env python3
"""Build the AI-oriented game knowledge base under knowledge/.

Inputs (both are local checkouts; this script never touches the network):

  --nothingkane DIR   checkout of github.com/nothingkane/game-data, folder 夢幻模擬戰
  --bannernews DIR    directory with JSON produced by extract_bannernews.js from
                      github.com/bannernews/langrisser (js/*.js) plus that repo's
                      checkout given as --bannernews-site for static html pages.

Output is fully regenerated: knowledge/heroes, knowledge/catalog, knowledge/raw,
knowledge/names.json and knowledge/heroes/INDEX.md. Hand-written files
(knowledge/README.md, knowledge/apex/*, knowledge/mechanics/README.md) are kept.
"""
from __future__ import annotations

import argparse
import collections
import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "knowledge"

# Russian faction codes used by bannernews -> Chinese keyword (derived by
# co-occurrence over 258 matched heroes) and an English gloss. The English
# gloss is an approximation, not an official Global string.
FACTIONS = {
    "ЛС": ("光輝軍團", "Glory of Light"),
    "ИМП": ("帝國之輝", "Empire's Honor"),
    "ТР": ("黑暗輪迴", "Dark Reincarnation"),
    "ТАИР": ("超凡領域", "Mythical Realm"),
    "ГЙ": ("傳說彼端", "Yeless Legends"),
    "МУ": ("流星直擊", "Meteor Strike"),
    "АП": ("公主聯盟", "Princess Alliance"),
    "МС": ("戰略大師", "Strategic Masters"),
    "ГВ": ("時空樞紐", "Time Nexus"),
    "ИС": ("光之起源", "Origin of Light"),
    "РЕ": ("夢幻轉生", "Langrisser Reincarnation"),
    "ГГ": ("主角光環", "Protagonist Halo"),
}
GENDER = {"Ж": "female", "М": "male"}
UNIT_TYPES = {"步兵": "Infantry", "槍兵": "Lancer", "騎兵": "Cavalry", "飛兵": "Flier", "水兵": "Naval",
              "弓兵": "Archer", "法師": "Mage", "僧侶": "Holy/Cleric", "魔物": "Demon", "刺客": "Assassin",
              "龍": "Dragon"}
RU_GEAR = {"посох": "staff", "топор": "axe", "копье": "lance", "меч": "sword", "лук": "bow",
           "кинжал": "dagger", "нож": "knife", "молот": "hammer", "книга": "book", "кулак": "fist", "тканевая": "cloth", "тяжелая": "heavy",
           "легкая": "light", "кожаная": "leather", "броня": "body", "шапка": "helm", "аксессуар": "accessory",
           "оружие": "weapon"}

# Manual CN(wiki or ingame name) -> bannernews Russian key for heroes whose class
# stats did not match automatically.
MANUAL_ZH_RU = {
    "馬修": "Метью",
    "方舟聖女": "Дева Ковчега",
    "艾爾瑪": "Эльма",
    "冰淵凌御者": "Суверен ледяной бездны",
    "修羅王秋亞人": "Шурато",
    "夜叉王凱": "Гай",
    "輝耀聖召使": "Яркий призыватель",
}
EXTRA_EN = {"輝耀聖召使": "Brightsummoner (Chris LLR)"}

TREE_SLOTS = ["0 (base)", "1A", "1B", "1C", "2A", "2B", "2C"]


def load(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def slugify(en: str | None, zh: str | None) -> str:
    if en:
        s = re.sub(r"[^a-z0-9]+", "-", en.lower()).strip("-")
        if s:
            return s
    return "zh-" + (zh or "unknown")


def clean(s) -> str:
    if s is None:
        return ""
    s = str(s).replace("​", "")
    s = re.sub(r"<br\s*/?>", " ", s)
    s = re.sub(r"<a [^>]*>.*?</a>", "", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    return re.sub(r"[ \t]+", " ", s).strip()


def ru_words(csv: str) -> str:
    return ", ".join(RU_GEAR.get(w.strip(), w.strip()) for w in (csv or "").split(",") if w.strip())


def page_text(path: Path) -> str:
    s = path.read_text(encoding="utf-8")
    s = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", "", s, flags=re.S)
    t = html.unescape(re.sub(r"<[^>]+>", "\n", s))
    t = re.sub(r"[ \t]+", " ", t)
    lines = [ln.strip() for ln in t.splitlines() if ln.strip()]
    # drop site navigation (everything up to the "Banner News" brand line)
    if "Banner News" in lines:
        lines = lines[lines.index("Banner News") + 1:]
    return "\n".join(lines)


class BN:
    """bannernews data (English/Russian, Global-oriented)."""

    def __init__(self, d: Path):
        en = load(d / "en_data.json")
        self.ru2en = dict(zip(en["heroList"], en["heroList_en"]))
        self.ru2en.setdefault("Яркий призыватель", "Brightsummoner (Chris LLR)")
        self.table = {r[0]: r for r in en["dataTable"][1:]}
        self.class_stats = collections.defaultdict(list)
        for r in en["classStats"][1:]:
            self.class_stats[r[0]].append(r)
        self.pers = en["persSkills"]
        self.common = en["commonSkills"]
        self.skill_type = en["skill_type"]
        self.builds = {r[0]: r for r in en["builds"][1:]}
        self.sp_builds = {r[0]: r for r in en["SPbuilds"][1:]}
        self.sp_talent = {r[0]: r for r in en["SPtalent"][1:]}
        self.pers_by_hero = self._group(self.pers)
        self.sp_by_hero = self._group(en["SPskills"])
        meta = load(d / "heroesDat_en.json")["heroesDat"]
        self.meta = {r[0]: r for r in meta[1:]}
        for r in meta[1:]:
            self.ru2en.setdefault(r[0], r[1])
        self.items = load(d / "itemDat_en.json")["itemDat"]
        self.excl = load(d / "persItemDat_en.json")["persItemDat"]
        self.excl_by_hero = collections.defaultdict(list)
        for r in self.excl[1:]:
            self.excl_by_hero[r[0]].append(r)
        self.soldiers = load(d / "soldDat_en.json")["soldDat"]
        self.sp_soldiers = load(d / "soldDat_sp_en.json")["soldDat"]
        self.bonds = {r[0]: r for r in load(d / "bondDat_en.json")["bondDat"][1:]}
        self.ru_item = {r[0]: r[1] for r in self.items[1:] if r[0]}
        self.ru_soldier = {r[0]: r[1] for r in self.soldiers[1:] + self.sp_soldiers[1:] if r[0]}
        self.ru_chant: dict[str, str] = {}

    @staticmethod
    def _group(rows):
        out = collections.defaultdict(list)
        cur = None
        for i, r in enumerate(rows[1:], start=1):
            if all(not str(x).strip() for x in r[1:]):
                cur = r[0]
                continue
            if cur:
                out[cur].append((i, r))
        return out

    def heroes_en(self, csv: str) -> list[str]:
        return [self.ru2en.get(n.strip(), n.strip()) for n in (csv or "").split(",") if n.strip()]

    def hero_en(self, ru: str) -> str:
        return self.ru2en.get(ru, ru)

    def tr_names(self, csv: str, table: dict[str, str]) -> list[str]:
        out = []
        for n in [x.strip() for x in (csv or "").split(",") if x.strip()]:
            if n in table:
                out.append(table[n])
            elif n in self.ru2en:
                out.append(f"{self.ru2en[n]} (exclusive)")
            else:
                out.append(n + " [ru]")
        return out

    def skill_line(self, r, kind: str) -> str:
        if kind == "pers":
            en, ru, cost, typ, rng, area, cd, desc = (list(r) + [""] * 8)[:8]
            try:
                typ = self.skill_type[int(typ)]
            except (ValueError, IndexError):
                pass
        else:
            ru, cost, typ, rng, area, cd, desc, en = (list(r) + [""] * 8)[:8]
        return (f"**{clean(en) or clean(ru)}** ({clean(ru)}) | type: {clean(typ)} | cost: {clean(cost)} | "
                f"range: {clean(rng)} | area: {clean(area)} | cd: {clean(cd)}\n  {clean(desc)}")


def chant_map(site: Path) -> dict[str, str]:
    def titles(p):
        lines = page_text(p).splitlines()
        return [lines[i - 1] for i, ln in enumerate(lines) if ln.startswith("2:") and i > 0
                and not lines[i - 1].startswith(("2:", "4:"))]
    ru, en = titles(site / "chants.html"), titles(site / "chants_en.html")
    return dict(zip(ru, en)) if len(ru) == len(en) else {}


def build(nk: Path, bnd: Path, site: Path) -> None:
    bn = BN(bnd)
    bn.ru_chant = chant_map(site)
    aliases = load(nk / "aliases.json")
    w2i = {a["wiki"]: a["ingame"] for a in aliases["heroes"]}
    i2w = {v: k for k, v in w2i.items()}
    wiki_heroes = {h["name"]: h for h in load(nk / "sources/wiki/data/heroes.json")}
    merged = {p.stem: load(p) for p in sorted((nk / "merged/heroes").glob("*.json"))}
    gear = collections.defaultdict(list)
    for g in load(nk / "merged/exclusive_gear.json")["items"]:
        gear[g["owner"]].append(g)

    # ---- CN <-> RU matching by exact class stat tuples ------------------------
    sig = collections.defaultdict(set)
    for ru, rows in bn.class_stats.items():
        for r in rows:
            try:
                sig[tuple(int(float(x)) for x in r[3:9])].add(ru)
            except ValueError:
                pass
    zh2ru: dict[str, str] = {}
    match_how: dict[str, str] = {}
    for zh in merged:
        wiki = wiki_heroes.get(i2w.get(zh, zh)) or {}
        cands = collections.Counter()
        for c in wiki.get("classes", []):
            s = c["stats"]
            t = (s["hp"], s["atk"], s["int"], s["def"], s["mdef"], s["skill"])
            if t[0]:
                for ru in sig.get(t, ()):
                    cands[ru] += 1
        top = cands.most_common(2)
        if top and (len(top) == 1 or top[0][1] > top[1][1]):
            zh2ru[zh] = top[0][0]
            match_how[zh] = "class-stats"
    for zh, ru in MANUAL_ZH_RU.items():
        if zh in merged and zh not in zh2ru:
            zh2ru[zh] = ru
            match_how[zh] = "manual"
    used_ru = set(zh2ru.values())
    if len(used_ru) != len(zh2ru):
        dup = [r for r, n in collections.Counter(zh2ru.values()).items() if n > 1]
        raise SystemExit(f"ambiguous hero mapping: {dup}")

    # ---- hero records ---------------------------------------------------------
    records = []
    for zh in merged:
        ru = zh2ru.get(zh)
        records.append({"zh": zh, "ru": ru, "en": bn.hero_en(ru) if ru else EXTRA_EN.get(zh),
                        "zh_wiki": i2w.get(zh), "match": match_how.get(zh, "none")})
    for ru in bn.ru2en:
        if ru not in used_ru and (ru in bn.table or ru in bn.meta):
            records.append({"zh": None, "ru": ru, "en": bn.hero_en(ru), "zh_wiki": None,
                            "match": "bannernews-only"})

    heroes_dir = OUT / "heroes"
    if heroes_dir.exists():
        shutil.rmtree(heroes_dir)
    heroes_dir.mkdir(parents=True)
    names: dict[str, str] = {}
    index_rows = []
    seen = set()
    for rec in records:
        slug = slugify(rec["en"], rec["zh"])
        while slug in seen:
            slug += "-2"
        seen.add(slug)
        rec["slug"] = slug
        md, row = hero_md(rec, bn, merged.get(rec["zh"]) if rec["zh"] else None,
                          wiki_heroes.get(rec["zh_wiki"] or rec["zh"] or "") or {},
                          gear.get(rec["zh"] or "", []))
        (heroes_dir / f"{slug}.md").write_text(md, encoding="utf-8")
        index_rows.append(row)
        for n in (rec["en"], rec["ru"], rec["zh"], rec["zh_wiki"]):
            if n:
                names[n] = slug
                names[n.lower()] = slug

    index_rows.sort(key=lambda r: r[0].lower())
    lines = ["# Hero index (auto-generated)", "",
             "One row per hero. File = knowledge/heroes/<slug>.md. Names: EN (Global, from bannernews),"
             " RU (bannernews), ZH (Traditional Chinese, TW client 2026-10 via nothingkane).", "",
             "| slug | EN | RU | ZH | rarity | unit type | factions | match |",
             "|---|---|---|---|---|---|---|---|"]
    lines += ["| " + " | ".join(r) + " |" for r in index_rows]
    (heroes_dir / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (OUT / "names.json").write_text(json.dumps(dict(sorted(names.items())), ensure_ascii=False, indent=0),
                                    encoding="utf-8")

    build_catalog(bn, nk, site)
    copy_raw(nk, bnd)
    print(f"heroes: {len(records)} (matched CN<->EN {sum(1 for r in records if r['zh'] and r['ru'])})")


def fmt_factions(codes: str, zh_keywords) -> str:
    parts = []
    for c in [x for x in (codes or "").split(",") if x]:
        if c in FACTIONS:
            parts.append(f"{FACTIONS[c][1]} / {FACTIONS[c][0]}")
    known_zh = {v[0] for v in FACTIONS.values()}
    for k in zh_keywords or []:
        if k not in known_zh:
            parts.append(k)
        elif not any(k in p for p in parts):
            parts.append(k)
    return ", ".join(dict.fromkeys(parts))


def hero_md(rec, bn: BN, m, wiki, gear):
    ru, en, zh = rec["ru"], rec["en"], rec["zh"]
    t = bn.table.get(ru) if ru else None
    meta = bn.meta.get(ru) if ru else None
    title = " / ".join(x for x in (en, ru, zh) if x)
    L = [f"# {title}", ""]
    aka = [x for x in (en, ru, zh, rec["zh_wiki"]) if x]
    L.append(f"names: {' | '.join(dict.fromkeys(aka))}")
    rarity = (m or {}).get("rarity") or (meta[3] if meta else "") or (t[2] if t else "")
    unit_type = (m or {}).get("unit_type", "")
    codes = (meta[2] if meta else "") or (t[1] if t else "")
    facts = fmt_factions(codes, (m or {}).get("keywords"))
    gender = ", ".join(GENDER[c] for c in codes.split(",") if c in GENDER)
    L.append(f"rarity: {rarity}")
    if unit_type:
        L.append(f"unit_type: {UNIT_TYPES.get(unit_type, unit_type)} / {unit_type}")
    L.append(f"factions: {facts}")
    if gender:
        L.append(f"gender: {gender}")
    if t:
        L.append(f"series_part: {t[5]} | forge(Ковка): {t[3] or '-'} | SP: {t[4] or '-'}")
        L.append(f"forge_weapon_types: {ru_words(t[24])} | forge_armor: {ru_words(t[25])}")
    L.append(f"name_match: {rec['match']}")
    L.append("sources: " + ", ".join(s for s, ok in (("bannernews(EN/RU)", bool(ru)), ("nothingkane(ZH)", bool(m)))
                                     if ok))
    L.append("")

    # Talent
    L.append("## Talent")
    if t and (t[6] or t[7]):
        L.append(f"- EN: **{clean(t[6])}** — {clean(t[7])}")
    if m and m.get("talent"):
        L.append(f"- ZH: **{m['talent'].get('name', '')}** — {clean(m['talent'].get('text'))}")
    elif wiki.get("talents"):
        for tl in wiki["talents"]:
            L.append(f"- ZH(wiki): **{tl.get('name')}** — {clean(tl.get('description'))}")
    if ru and ru in bn.sp_talent:
        r = bn.sp_talent[ru]
        L.append(f"- SP talent EN: **{clean(r[3]) or clean(r[1])}** — {clean(r[2])}"
                 + (f" (note: {clean(r[1])})" if r[1] and r[3] else ""))
    L.append("")

    # Classes
    rows = bn.class_stats.get(ru, []) if ru else []
    if rows or wiki.get("classes"):
        L.append("## Classes (max-level base stats)")
        for r in rows:
            L.append(f"- {clean(r[1])} [{r[2]}] HP {r[3]} ATK {r[4]} INT {r[5]} DEF {r[6]} MDEF {r[7]} SKL {r[8]}"
                     f" | range {r[9]} | move {r[10]} ({r[11]})")
            if r[12] or r[13]:
                L.append(f"  - bond lv4: {clean(r[12])} | bond lv7: {clean(r[13])}")
        for c in wiki.get("classes", []):
            s = c["stats"]
            if s["hp"]:
                L.append(f"- ZH {c['name']}: HP {s['hp']} ATK {s['atk']} INT {s['int']} DEF {s['def']}"
                         f" MDEF {s['mdef']} SKL {s['skill']} | move {s['move']} range {s['range']}")
            else:
                L.append(f"- ZH {c['name']} (lower class)")
        L.append("")

    # Skill tree (EN)
    if t:
        L.append("## Skill tree (EN, bannernews; slot -> skills unlocked)")
        cols = t[32:46]
        for i, slot in enumerate(TREE_SLOTS):
            own, common = (cols[2 * i] if 2 * i < len(cols) else ""), (cols[2 * i + 1] if 2 * i + 1 < len(cols) else "")
            items = []
            for n in [x for x in str(own).split(",") if x.strip()]:
                try:
                    items.append(bn.skill_line(bn.pers[int(n)], "pers"))
                except (ValueError, IndexError):
                    pass
            for n in [x for x in str(common).split(",") if x.strip()]:
                try:
                    items.append(bn.skill_line(bn.common[int(n)], "common"))
                except (ValueError, IndexError):
                    pass
            for it in items:
                L.append(f"- [{slot}] {it}")
        listed = set()
        for c in cols[0::2]:
            for n in str(c).split(","):
                if n.strip().isdigit():
                    listed.add(int(n))
        rest = [r for i, r in bn.pers_by_hero.get(ru, []) if i not in listed]
        if rest:
            L.append("- other personal skills (3C / transformed / not slotted):")
            for r in rest:
                L.append(f"  - {bn.skill_line(r, 'pers')}")
        L.append("")
    if ru and bn.sp_by_hero.get(ru):
        L.append("## SP skills (EN)")
        for _, r in bn.sp_by_hero[ru]:
            L.append(f"- {bn.skill_line(r, 'pers')}")
        L.append("")

    # ZH skills
    if m and m.get("skills"):
        L.append("## Skills (ZH, full text; TW client 2026-10 / wiki)")
        for s in m["skills"]:
            L.append(f"- **{s.get('name')}** | {s.get('category')} | cost {s.get('cost')} | cd {s.get('cooldown')}"
                     f" | range {s.get('range')} | area {s.get('area')}\n  {clean(s.get('text'))}")
        L.append("")

    # Exclusive gear
    ex_en = bn.excl_by_hero.get(ru, []) if ru else []
    if ex_en or gear or (t and t[8]):
        L.append("## Exclusive equipment")
        if t and t[8]:
            stats = ", ".join(f"{k} {v}" for k, v in zip(["HP", "ATK", "INT", "DEF", "MDEF", "SKL"], t[10:16]) if v)
            L.append(f"- EN: **{clean(t[8])}** ({ru_words(t[9])}) {stats} — {clean(t[16])}")
            if t[17]:
                L.append(f"  - unique/forge skill: {clean(t[17])}")
        for r in ex_en:
            stats = ", ".join(f"{k} {v}" for k, v in zip(["HP", "ATK", "INT", "DEF", "MDEF", "SKL"], r[5:11]) if v)
            L.append(f"- EN alt: **{clean(r[3])}** ({r[4]}) {stats} — {clean(r[12])}")
        for g in gear:
            sk = g.get("skill") or {}
            L.append(f"- ZH: **{g.get('name')}** ({g.get('slot')}) lv1 {g.get('stats_lv1')} — "
                     f"{sk.get('name', '')}: {clean(sk.get('text'))}")
        L.append("")

    rune = (m or {}).get("rune_skill") or {}
    ench = wiki.get("enchantSkill") or {}
    if rune.get("name") or ench.get("name"):
        L.append("## Rune / 鑄紋 skill (ZH)")
        if rune.get("name"):
            L.append(f"- **{rune.get('name')}** — {clean(rune.get('text'))}")
        elif ench.get("name"):
            L.append(f"- **{ench['name']}** — {clean(ench.get('description'))}")
        L.append("")

    # Soldiers
    if t or wiki.get("soldiers"):
        L.append("## Soldiers")
        if t:
            L.append("- EN: " + ", ".join(bn.tr_names(t[22], bn.ru_soldier)))
            if t[23]:
                L.append("- extra in SP: " + ", ".join(bn.tr_names(t[23], bn.ru_soldier)))
            L.append(f"- soldier bonus from hero: HP {t[18]}% ATK {t[19]}% DEF {t[20]}% MDEF {t[21]}%")
        if wiki.get("soldiers"):
            L.append("- ZH: " + ", ".join(wiki["soldiers"]))
        L.append("")

    # Bonds
    b = bn.bonds.get(ru) if ru else None
    if b or wiki.get("heartBonds"):
        L.append("## Bonds")
        if b:
            L.append(f"- DEF bond partner: {', '.join(bn.heroes_en(b[1]))} | ATK bond partner: "
                     f"{', '.join(bn.heroes_en(b[2]))}")
            if b[3] or b[4]:
                L.append(f"- this hero is the DEF-bond for: {', '.join(bn.heroes_en(b[3]))}; ATK-bond for: "
                         f"{', '.join(bn.heroes_en(b[4]))}")
        for hb in wiki.get("heartBonds", []):
            L.append(f"- heart bond lv{hb.get('level')} (ZH): {clean(hb.get('effect')).replace(chr(10), ' / ')}")
        L.append("")

    # Builds
    for label, table in (("Recommended build (bannernews)", bn.builds), ("Recommended SP build (bannernews)", bn.sp_builds)):
        r = table.get(ru) if ru else None
        if r and any(r[1:]):
            L.append(f"## {label}")
            L.append(f"- enchant sets: {', '.join(bn.tr_names(r[1], bn.ru_chant))}")
            L.append(f"- stars PvE/PvP: {r[2]}/{r[3]}")
            for i, slot in enumerate(["weapon", "armor", "helm", "accessory"], start=4):
                L.append(f"- {slot}: {', '.join(bn.tr_names(r[i], bn.ru_item))}")
            L.append(f"- soldiers: {', '.join(bn.tr_names(r[8], bn.ru_soldier))}")
            L.append("")

    an = (m or {}).get("analysis") or {}
    if an.get("role_guess") or an.get("tags"):
        L.append("## Notes (ZH community reading of skill text, NOT battle-verified)")
        if an.get("tags"):
            L.append("- tags: " + ", ".join(an["tags"]))
        if an.get("role_guess"):
            L.append("- " + clean(an["role_guess"]))
        L.append("")

    row = [rec["slug"], en or "", ru or "", zh or "", rarity or "", UNIT_TYPES.get(unit_type, unit_type or ""),
           ", ".join(FACTIONS[c][1] for c in codes.split(",") if c in FACTIONS), rec["match"]]
    return "\n".join(L).rstrip() + "\n", row


def build_catalog(bn: BN, nk: Path, site: Path) -> None:
    cat = OUT / "catalog"
    if cat.exists():
        shutil.rmtree(cat)
    cat.mkdir(parents=True)

    def write(name, lines):
        (cat / name).write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")

    # Common / learnable skills (EN)
    L = ["# Common (learnable) skills — EN/RU (bannernews)", ""]
    for r in sorted(bn.common[1:], key=lambda r: clean(r[7]).lower()):
        L.append("- " + bn.skill_line(r, "common"))
    write("skills_common_en.md", L)

    # Personal skills EN, grouped by hero
    L = ["# Personal hero skills — EN (bannernews), grouped by hero", ""]
    for ru, rows in bn.pers_by_hero.items():
        if rows:
            L.append(f"## {bn.hero_en(ru)} / {ru}")
            L += ["- " + bn.skill_line(r, "pers") for _, r in rows]
            L.append("")
    write("skills_personal_en.md", L)

    # ZH skills JSONL
    sk = load(nk / "merged/skills.json")["skills"]
    with (cat / "skills_zh.jsonl").open("w", encoding="utf-8") as f:
        for s in sk:
            f.write(json.dumps({k: s.get(k) for k in ("name", "heroes", "cost", "category", "cooldown", "range",
                                                       "area", "text")}, ensure_ascii=False) + "\n")

    # Soldiers
    L = ["# Soldiers — EN (bannernews). Stats are base soldier stats.", "",
         "Format: name (ru) | class | move type | HP/ATK/DEF/MDEF | mobility | range | heroes", ""]
    for title, rows in (("Regular", bn.soldiers), ("SP soldiers", bn.sp_soldiers)):
        L.append(f"## {title}")
        for r in rows[1:]:
            heroes = ", ".join(bn.hero_en(h.strip()) for h in str(r[11]).split(",") if h.strip())
            L.append(f"- **{r[1]}** ({r[0]}) | {r[10]} | {r[12]} | {r[2]}/{r[3]}/{r[4]}/{r[5]} | mob {r[6]} | rng {r[7]}"
                     f"\n  {clean(r[9])}\n  heroes: {heroes}")
        L.append("")
    write("soldiers_en.md", L)
    with (cat / "soldiers_zh.jsonl").open("w", encoding="utf-8") as f:
        for s in load(nk / "sources/wiki/data/soldiers.json"):
            f.write(json.dumps(s, ensure_ascii=False) + "\n")

    # Equipment
    L = ["# Common equipment — EN (bannernews), max-level stats", "",
         "Format: name (ru) | slot | stats | effect", ""]
    for r in sorted(bn.items[1:], key=lambda r: (r[2], r[1])):
        stats = ", ".join(f"{k} {v}" for k, v in zip(["HP", "ATK", "INT", "DEF", "MDEF", "SKL"], r[3:9]) if v)
        L.append(f"- **{r[1]}** ({r[0]}) | {r[2]} | {stats} | {clean(r[10])}")
    write("equipment_en.md", L)
    L = ["# Exclusive equipment — EN (bannernews)", "", "Format: hero | item | slot | stats | effect", ""]
    for r in bn.excl[1:]:
        stats = ", ".join(f"{k} {v}" for k, v in zip(["HP", "ATK", "INT", "DEF", "MDEF", "SKL"], r[5:11]) if v)
        L.append(f"- {r[1]} | **{clean(r[3])}** | {r[4]} | {stats} | {clean(r[12])}")
    write("exclusive_equipment_en.md", L)
    with (cat / "equipment_zh.jsonl").open("w", encoding="utf-8") as f:
        for s in load(nk / "sources/wiki/data/equipment.json"):
            f.write(json.dumps(s, ensure_ascii=False) + "\n")
    with (cat / "runes_zh.jsonl").open("w", encoding="utf-8") as f:
        for s in load(nk / "sources/wiki/data/enchant-skills.json"):
            f.write(json.dumps(s, ensure_ascii=False) + "\n")

    # Static pages
    for page, name in (("chants_en.html", "enchant_sets_en.md"), ("items_SP_en.html", "sp_equipment_en.md"),
                       ("weather_en.html", "covenant_weather_en.md"),
                       ("enherjar_en.html", "covenant_einherjar_en.md"),
                       ("ChrisLLR_en.html", "hero_brightsummoner_chris_llr_en.md")):
        p = site / page
        if p.exists():
            write(name, [f"# {page} (bannernews, text extract)", "", page_text(p)])


def copy_raw(nk: Path, bnd: Path) -> None:
    raw = OUT / "raw"
    if raw.exists():
        shutil.rmtree(raw)
    (raw / "nothingkane").mkdir(parents=True)
    (raw / "bannernews").mkdir(parents=True)
    for rel in ("merged/effects.json", "merged/exclusive_gear.json", "sources/wiki/data/battle-system.json",
                "sources/ingame/rune_skills.json", "docs/battle-formulas.md", "docs/ADR-002-effect-fields.md",
                "CONTEXT.md", "aliases.json"):
        src = nk / rel
        if src.exists():
            shutil.copy2(src, raw / "nothingkane" / src.name)
    for f in ("en_data.json", "heroesDat_en.json", "itemDat_en.json", "persItemDat_en.json", "soldDat_en.json",
              "soldDat_sp_en.json", "bondDat_en.json"):
        shutil.copy2(bnd / f, raw / "bannernews" / f)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--nothingkane", type=Path, required=True)
    ap.add_argument("--bannernews", type=Path, required=True, help="dir with extracted *.json")
    ap.add_argument("--bannernews-site", type=Path, required=True, help="bannernews/langrisser checkout")
    a = ap.parse_args()
    build(a.nothingkane, a.bannernews, a.bannernews_site)


if __name__ == "__main__":
    main()
