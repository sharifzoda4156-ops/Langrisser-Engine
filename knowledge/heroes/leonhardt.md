# Leonhardt / Леонхарт / 萊恩哈特

names: Leonhardt | Леонхарт | 萊恩哈特
rarity: SSR
unit_type: Infantry / 步兵
factions: Origin of Light / 光之起源, Empire's Honor / 帝國之輝, Time Nexus / 時空樞紐
gender: male
series_part:  | forge(Ковка): - | SP: -
forge_weapon_types: sword, knife | forge_armor: heavy
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Asura Sword** — If there are no allies within (3,2,2,1) cells, all stats (except HP) increase by (10,13,16,20)%. If you damage at least 2 enemies in one attack, you recover (20,30,40,50)% max HP and get 1 repeat action. ([Activation CD] The CD of this repeated action is (4,3,3,2) turns.)
- ZH: **劍之修羅** — 周圍3格沒有友軍時，除生命以外全屬性提升10%。若一次攻擊對2名及以上的敵軍造成傷害，則可以恢復20%生命，並額外行動1次。（[觸發冷卻]再行動效果需要間隔4回合才可以再次觸發。）

## Classes (max-level base stats)
- Лорд клинка [sword] HP 4754 ATK 549 INT 294 DEF 353 MDEF 301 SKL 116 | range 1 | move 3 (ходьба)
  - bond lv4: If an enemy has a lower % of HP than you, damage taken is reduced by 10% upon entering combat. | bond lv7: When battling enemy that has a lower % of HP than you, damage dealt increases by 10% after entering the battle.
- Асура [sword] HP 4448 ATK 579 INT 294 DEF 327 MDEF 280 SKL 130 | range 1 | move 3 (ходьба)
  - bond lv4: When unit has more than 80% HP, the chance to get critical hit is reduced by 10%. | bond lv7: When a unit has more than 80% HP, critical chance increases by 10%
- ZH 劍帝: HP 4754 ATK 549 INT 294 DEF 353 MDEF 301 SKL 116 | move 3 range 1
- ZH 修羅: HP 4448 ATK 579 INT 294 DEF 327 MDEF 280 SKL 130 | move 3 range 1
- ZH 劍士 (lower class)
- ZH 少尉 (lower class)
- ZH 戰士 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Instant Transfer** (Мгновенный перенос) | type: assist | cost: 1 | range: on self | area: one target | cd: 3
  [Assist] Active skill. Teleports you to any square within range and gives 1 to mobility. The damage taken by the unit is reduced by 30% and they receive the [Sword's Breath] buff: After initiating combat, deals 0.1x AoE damage to all enemies within 1 ring. Lasts 1 turn.
- [0 (base)] **Sun Slash** (Рассечение солнца) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing damage equal to 1.5x. After the battle, restores HP (30% of damage).
- [1A] **Roundabout** (Обход) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When combat is initiated by you, damage dealt increases by 10%. Can move another 2 tiles after the battle. [Activate CD] The CD of this repeat move is 1 turn.
- [1C] **Roar** (Рёв) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing damage equal to 1.3x. Removes 2 enemy buffs before battle. In addition, reduces the enemy's ATK and INT by 20%. Lasts 1 turn.
- [2A] **Fusion – Dark Emperor Sword** (Слияние - Меч темного императора) | type: physical damage | cost: 2 | range: on self | area: 2 rings | cd: 6
  [Phys. damage] Deals 0.3x AoE damage to all enemies within a 2 cell radius, removes 2 buffs. At the same time, the “Repeat Action” effect cannot be applied to enemies under its influence. Lasts 3 turns. (Cannot be removed.)
- [2A] **Avatar of the Asura** (Аватар асуры) | type: physical damage | cost: 3 | range: on self | area: 2 rings | cd: 4
  [Phys. damage] Deals 0.2x AoE damage to all enemies within a 2-cell radius and has a 50% chance of blocking enemies' passive skills for 2 turns. After performing an attack, summons an avatar with the same stats as the caster. The avatar has the skills Zero Storm, Ethereal Fire Machete, and Substitute. When an avatar dies, Leonhardt regains 30% of his HP and the CD of all his skills is reduced by 1. ([Activation CD] The summoning effect can only be activated again after 4 turns, and only 1 avatar can be present on the battlefield at a time).
- [2C] **Ethereal Fire Machete** (Эфирный огненный мачете) | type: physical damage | cost: 2 | range: 5 | area: line | cd: 3
  [Phys. damage] Attacks all enemies in the line, dealing 0.25x AoE damage. Has a 25% chance of stunning the enemy. Lasts 1 turn.
- [2C] **Sleep** (Сон) | type: mag. dmg | cost: 2 | range: 2 | area: 1 | cd: 3
  [Mag. damage] Deals 0.25x AoE damage to target, removing 3 buffs from it and blocking its next move. (This effect cannot be removed.)
- other personal skills (3C / transformed / not slotted):
  - **Zero Storm** (Обнуляющий шторм) | type: physical damage | cost: 1 | range: on self | area: 1 ring | cd: 3
  [Phys. damage] Deals 0.25x AoE damage to all enemies within 1 square of itself. In addition, reduces the CD of all skills for 1 turn.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **零式風暴** | 物理傷害 | cost 1 | cd 3 | range 自身 | area 1圈
  [物理傷害]對自身周圍1圈的所有敵軍造成0.25倍範圍傷害，並使所有技能冷卻時間減少1回合。
- **氣刃** | 物理傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍傷害。攜帶近戰士兵時，士兵也會同時進行攻擊。（該技能不會受到近戰傷害減免影響）
- **看破** | 被動 | cost 1 | cd None | range None | area None
  [被動]暴擊率提升10%。造成傷害時，50%的機率使敵軍的被動技能無法生效，持續2回合，發生暴擊時，必然成功。
- **瞬身** | 支援 | cost 1 | cd 3 | range 自身 | area 單體
  [支援]主動使用，使自己傳送到範圍內任意一個格子上，同時獲得“移動力+1，自身部隊遭受傷害降低30%以及效果[劍氣]:主動戰鬥後，對周圍1圈內的所有敵軍造成0.1倍的範圍傷害。”，持續1回合。
- **鬼炎斬** | 物理傷害 | cost 2 | cd 3 | range 5格 | area 直線
  [物理傷害]攻擊一條直線上的所有敵軍，造成0.25倍的範圍傷害，有25%機率使敵軍“眩暈”，持續1回合。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Elite Infantry, Warrior, Highland Warrior, Dark Guard, Rock Golem, Heavy Centurion, Vanguard Lancer, Dark Centurion, Paladin, Guardian Cavalry, Royal Cavalry, Masked Maid SP, Divine Swordsman
- soldier bonus from hero: HP 20% ATK 20% DEF 25% MDEF 35%
- ZH: 假面女僕SP, 暗黑衛隊, 皇家騎兵, 暗影百夫長

## Bonds
- DEF bond partner:  | ATK bond partner: 
- heart bond lv4 (ZH): 劍帝：與血量百分比低於自身的部隊交戰時，進入戰鬥後遭受傷害降低10%。 / 修羅：部隊血量高於80%時，遭受暴擊率降低10%。
- heart bond lv7 (ZH): 劍帝：與血量百分比低於自身的部隊交戰時，進入戰鬥後傷害提升10%。 / 修羅：部隊血量高於80%時，暴擊率提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Breeze, Full Moon, Clock
- stars PvE/PvP: 2/3
- weapon: Blood Sword Hrunting, Balanced Blade, Demonslayer
- armor: Aeolus' Battle Armor, Forbidden Defender's Armor
- helm: Fury of Tyr, Reaper Breath
- accessory: Judge Talisman, Apex Boots, Winged Shin Guards
- soldiers: Guardian Infantry, Highland Warrior, Dark Centurion, Royal Cavalry

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 物理輸出, 獨行(身邊沒友軍時), 再行動(打到2人), 傳送自身, 3星, 養成度低
- 步兵物理輸出，獨行型（周圍 3 格沒友軍時全屬性 +10%），一次打到 2 人以上可再行動。只有 5 顆技能、3 星、戰力 4837。沒有超絕。合作角色。從文字推的，沒在戰鬥裡驗過
