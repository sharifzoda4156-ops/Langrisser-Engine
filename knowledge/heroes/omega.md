# Omega / Омега / 歐米伽

names: Omega | Омега | 歐米伽
rarity: SP
unit_type: Infantry / 步兵
factions: Dark Reincarnation / 黑暗輪迴, Meteor Strike / 流星直擊
gender: male
series_part: Л45 | forge(Ковка): forge | SP: SP
forge_weapon_types: knife, bow | forge_armor: light
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Shadow comet** — When fighting against an enemy unit that has (100,90,80,70)% or more HP, ATK and crit chance increase by (10,13,16,20)%. After attacking an enemy unit, you are transported to your original position and can move another (1,2,2,3) cells.
- ZH: **極劍幻影** — 進入戰鬥時攻擊與暴擊率提升20%，暴擊傷害提升15%。主動攻擊進入戰鬥後恢復造成傷害數值20%的生命值並獲得[極劍領域]，之後可傳送至自身周圍6格範圍內任意格子。[極劍領域]：“行動結束時若處於危險範圍內則獲得‘無法被敵軍技能選中為目標，被攻擊進入戰鬥後移除’；雙方人數不相等時自身周圍3圈範圍內的敵軍無法先於我軍進行攻擊。”（持續3回合，以上效果均無法免疫，不可驅散）擁有[極劍領域]時，遭受致命傷害後不會死亡，之後驅散自身所有弱化效果恢復生命值30%。（每場戰鬥僅觸發1次）
- SP talent EN: **Illusory Shadow** — When entering combat ATK and critical hit chance are increased by (10, 13, 16, 20)% and critical damage by (5, 8, 11, 15)%. When actively attacking and entering combat, after combat restores HP equal to 20% of the damage dealt and gains the [Sword Domain] effect, after which you can teleport to any tile within a 6-tile radius. [Sword Domain]: If in a dangerous area at the end of the turn, gains the 'cannot be targeted by skills' effect. After engaging in combat the effect is removed. If the number of units on both sides is unequal, all enemies within a (2, 2, 3, 3) tile radius cannot attack first. Lasts 3 turns and cannot be removed. While [Sword Domain] is active the hero cannot die from fatal damage. Instead all debuffs are removed and HP is restored by 30% (can only occur once per battle). (note: Природная магия)

## Classes (max-level base stats)
- Рейнджер [bow] HP 3539 ATK 548 INT 244 DEF 255 MDEF 323 SKL 234 | range 2 | move 3 (ходьба)
  - bond lv4: When unit has more than 80% HP, the chance to get critical hit is reduced by 10%. | bond lv7: When HP is above 80%, crit damage increases by 10%.
- Верховный мастер [assasin] HP 4012 ATK 548 INT 244 DEF 275 MDEF 267 SKL 304 | range 2 | move 3 (ходьба)
  - bond lv4: When forced into battle by a close attack, physical damage taken is reduced by 10% upon entering combat | bond lv7: When forced into battle during a physical attack, damage is increased by 10%
- ZH 無上極劍: HP 4573 ATK 560 INT 226 DEF 321 MDEF 257 SKL 309 | move 3 range 2
- ZH 大統帥: HP 4012 ATK 548 INT 244 DEF 275 MDEF 267 SKL 304 | move 3 range 2
- ZH 遊俠: HP 3539 ATK 548 INT 244 DEF 255 MDEF 323 SKL 234 | move 3 range 2
- ZH 突擊者 (lower class)
- ZH 狙擊手 (lower class)
- ZH 海騎士 (lower class)
- ZH 暗殺者 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Earthquake** (Землетрясение) | type: mag. dmg | cost: 2 | range: 3 | area: 4 | cd: 5
  [Mag. damage] Deals 0.4x AoE damage to multiple enemies in a wide radius. Does not affect [flyers]. Also reduces the enemy's ATK, INT and DEF by 20% for 2 turns.
- [0 (base)] **Tenacity** (Цепкость) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When attacked, DEF increases by 5%. Lasts 1 turn. May stack.
- [1A] **Unbreakable Guardian** (Нерушимый страж) | type: active | cost: 2 | range: Self | area: Single | cd: 2
  [Passive] Receives all physical attacks instead of adjacent allied units. [Active] The range of the guard effect increases to 2 cells. The chance of receiving a critical hit is reduced by 20%, gives the effect [Power Stab]: Replaces ATK with 1.6x DEF. Lasts 2 turns.
- [1B] **Solidarity** (Сплоченность) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] DEF and MDEF increase by 5% (up to 15%) for every 1 ally within a 2-cell radius.
- [1C] **MDEF Intimidate** (Запугивание МЗАЩ) | type: passive | cost: 2 | range: - | area: - | cd: -
  [Passive] After performing an action, reduces the MDEF of all enemies within a radius of 3 tiles by 20%. Lasts 1 turn.
- [2A] **Lone Shadow** (Одинокая тень) | type: assist | cost: 3 | range: on self | area: one target | cd: 2
  [Assist] When used, increases crit cahnce and crit damage of your unit by 15% and the hero's skill range by 1 for 2 turns. Can perform a second action after use, with mobility equal to the remaining and +2 mobility after using this skill, and you can only move in a straight line. (After using this skill, the number of turns for applied buffs is retained.)
- [2A] **Summon Undead** (Призыв нежити) | type: assist | cost: 2 | range: 3 | area: Single | cd: 4
  [Summon] Summons 1 necromancer unit.
- [2B] **Aqua Blast** (Водный взрыв) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing 1.5x damage. Deals double damage in water.
- [2B] **White Dragon Breath** (Дыхание белого дракона) | type: mag. dmg | cost: 2 | range: 5 | area: Straight line | cd: 5
  [Magic Damage] Attacks all enemies in 3 lines, dealing 0.36x AoE damage. Deals additional damage to flyers. In addition, reduces the enemy's ATK and INT by 20%. Lasts 2 turns.
- other personal skills (3C / transformed / not slotted):
  - **Surprise Attack** (Внезапная атака) | type: passive | cost: 1 | range:  | area:  | cd: 
  [Passive] Before initiating a battle, if your SKILL is 2 times the opponent's SKILL, the next attack will ignore the opponent's guardian effect. If your SKILL is 3 times greater than your opponent's SKILL, you can deal direct damage to the hero.
  - **Focused Snipe** (Выстрел в цель) | type: physical damage | cost: 2 | range: 2 | area: one target | cd: 3
  [Phys. Damage] Attacks one enemy, dealing 1.3x damage. If the enemy has a debuff, this attack ignores 20% of their DEF and after the attack reduces the skill's CD for 2 turns.

## SP skills (EN)
- **Light Strike** (Световой удар) | type: physical damage | cost: 1 | range: 2 | area: one target | cd: 2
  [Passive] If the hero has [Sword Domain] when actively attacking and entering combat, ignores the Guard effect, attacks before the enemy and deals direct damage to the hero. [Physical Damage] Attacks one enemy dealing 1.3x damage. Melee soldiers also enter the battle.
- **Killing Field** (Убийственное поле) | type: physical damage | cost: 2 | range: 2 | area: one target | cd: 4
  [Passive] At the start of battle gain [Sword Domain]. [Physical Damage] Attacks a single enemy dealing 1.5x damage. Before combat steals 2 buffs from the enemy and applies a 20% damage increase debuff for 2 turns. Melee soldiers will also attack. If there are other enemies within 2 tiles of the target, after combat deals 0.5x ATK fixed damage to the target and all enemies within 2 tiles of the target (the fixed damage multiplier increases by 0.5x for each ally within 2 tiles of the target, to a maximum of 2x).

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **冷血** | 支援 | cost 2 | cd 2 | range 自身 | area 單體
  [支援]使用後，自身部隊暴擊率和暴擊傷害提升15%，持續2回合。使用後可以額外行動2格，可再次攻擊。
- **孤影疾襲** | 支援 | cost 3 | cd 2 | range 自身 | area 單體
  [支援]使用後自身部隊暴擊率和暴擊傷害提升15%，英雄技能射程提升1，持續2回合，使用後可以再次行動，此次行動的移動力為使用技能時剩餘的移動力+2，且只能在直線範圍內移動。（使用此技能後身上攜帶的強化狀態回合數不會減少）
- **致命** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動攻擊進入戰鬥時，攻擊提升12%。
- **會心直擊** | 物理傷害 | cost 2 | cd 3 | range 2格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.3倍傷害。戰前每移動1格，技巧提升10%。（最多提升30%）
- **煙霧** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動進入戰鬥，戰後有30%機率觸發，遭受所有傷害降低30%，持續1回合。
- **奇襲** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動攻擊進入戰鬥前，自身技巧若超過敵軍技巧2倍，則本次攻擊無視護衛；若超過敵軍技巧3倍，可以直接對英雄造成傷害。
- **逆境** | 被動 | cost 1 | cd None | range None | area None
  [被動]部隊生命低於70%時，攻擊、防禦提升10%。
- **警戒** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動攻擊進入戰鬥時，防禦提升12%。
- **弱點狙擊** | 物理傷害 | cost 2 | cd 3 | range 2格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.3倍傷害。敵軍身上若有弱化狀態，則攻擊前無視敵方20%的"防禦"，並在攻擊後令本技能的冷卻時間減少2回合。
- **防禦威嚇** | 被動 | cost 2 | cd None | range None | area None
  [被動]行動結束時，使得周圍2格以內所有敵軍的防禦降低15%，持續1回合。
- **襲光裂斬** | 物理傷害 | cost 1 | cd 2 | range 2格 | area 單體
  [被動]主動攻擊進入戰鬥前若自身擁有[極劍領域]，本次攻擊無視護衛，會先於敵軍進行攻擊，且可以直接對英雄造成傷害。[物理傷害]攻擊單個敵軍，造成1.3倍傷害。攜帶近戰士兵時，士兵也會同時進行攻擊。
- **次元殺陣** | 物理傷害 | cost 2 | cd 4 | range 2格 | area 單體
  [被動]戰鬥開始時，獲得[極劍領域]。[物理傷害]攻擊單個敵軍，造成1.5倍傷害，戰前偷取敵軍2個強化效果並施加遭受傷害提升20%，持續2回合。攜帶近戰士兵時，士兵也會同時進行攻擊。若目標周圍2格範圍內存在在其友軍，戰後對目標及其周圍2格範圍內的所有敵軍造成自身攻擊0.5倍的[固定傷害]（範圍內每額外存在1個其友軍則傷害倍率額外提升0.5倍，最多造成自身攻擊2倍的[固定傷害]）。

## Exclusive equipment
- EN: **Atma-graha** (helm) HP 25, MDEF 5 — HP +10%. After using a skill to defeat an enemy, CD-2 for that skill and gain "Skill +20%" and "Movement +2" for 1 turn.
  - unique/forge skill: SKILL +10%. When using skills to enter battle, unit range +1 and hero damage dealt +10%.
- EN alt: **Atma-graha** (hat) HP 437, MDEF 59 — HP +10%. After using a skill to defeat an enemy, CD-2 for that skill and gain 'Skill +20%' and 'Movement +2' for 1 turn.
- ZH: **我執** (頭盔) lv1 {'生命': 25, '魔防': 5} — 執著隱忍: 生命+2%。使用主動技能擊殺敵軍時，使得該技能冷卻時間-2，且在行動結束時獲得“技巧+20%”和“移動力+2”，持續1回合。

## Rune / 鑄紋 skill (ZH)
- **幻影飛星** — 技巧+10%；使用技能進入戰鬥時，士兵射程+1，英雄造成傷害提升10%。

## Soldiers
- EN: Merman Lord, Lobster, Leviathan, Dark Elf, Dark Elf Sniper, Bolt Ranger, Ambusher, Bandit, Shinobi, Ark Assassin, Skeleton Warrior, Skeleton Archer, Skeleton Knight, Hellfire Archer, Half-Human Rogue , Duskwing Blade, The Faceless SP, Crystal Elemental, Avenger of the Deep, Sky Archer SP, Sister of Retribution
- extra in SP: Giant Insect Demon
- soldier bonus from hero: HP 15% ATK 40% DEF 20% MDEF 25%
- ZH: 魔蟲巨衛, 無面者SP, 影侍, 海怪, 旋風遊騎兵, 方舟刺客, 亞人遊蕩者, 暗翎之刺, 深海復仇者, 融晶魔靈

## Bonds
- DEF bond partner: Sigma | ATK bond partner: Lambda
- this hero is the DEF-bond for: Gizarof; ATK-bond for: Epsilon
- heart bond lv4 (ZH): 大統帥：受到近戰攻擊時，遭受物理傷害降低10%。遊俠：部隊血量高於80%時，遭受暴擊率降低10%。無上極劍:受到遠端攻擊時，遭受傷害降低10%。
- heart bond lv7 (ZH): 大統帥：受到物理攻擊進入戰鬥時，傷害提升10%。遊俠：部隊血量高於80%時，暴擊傷害提升10%。無上極劍:部隊血量高於80%時，進入戰鬥後傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Breeze
- stars PvE/PvP: 4/3
- weapon: Ullr's Bow
- armor: Last Rites
- helm: King's Crown
- accessory: Insidious Pendant, Overlord Badge
- soldiers: Dark Elf Sniper, Shinobi

## Recommended SP build (bannernews)
- enchant sets: Morning Glory, Blazing Sun, Full Moon
- stars PvE/PvP: 3/3
- weapon: Lurker's Sting
- armor: Demonic Cuirass of Ruin, Last Rites
- helm: Trueseer's Helm, Fury of Tyr, Omega (exclusive)
- accessory: Apex Boots, Wings of Hidden Splendor
- soldiers: Shinobi SP, The Faceless SP, Avenger of the Deep, Leviathan SP

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 再行動, 傳送(打完走), 暴擊, 免死, 無視護衛(條件), 不可被技能選中, 偷強化, 固定傷害
- 技巧型暴擊刺客（兵種步兵、技巧 S 是目前讀過最高）：打完可傳送到周圍 6 格任意位置、不能被敵方技能選為目標，一次免死。學長現在帶的是冷血＋致命＋弱點狙擊，沒帶跟[極劍領域]連動的那幾顆。從文字推的，沒在戰鬥裡驗過
