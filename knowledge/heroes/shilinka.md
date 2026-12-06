# Shilinka / Шилинка / 希琳卡

names: Shilinka | Шилинка | 希琳卡
rarity: SSR
unit_type: Archer / 弓兵
factions: Meteor Strike / 流星直擊, Mythical Realm / 超凡領域
gender: female
series_part: М2 | forge(Ковка): forge | SP: -
forge_weapon_types: knife, bow | forge_armor: light
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Eternal loneliness** — If after performing an action there are no allied units within a radius of 2 cells, damage is increased by (10,13,16,20)%, and damage received is reduced by (10,13,16,20)% for 1 turn. If you are not in the [Slumber] state, then lethal damage does not lead to death, but restores up to 90% of HP and activates [Slumber]: Cannot perform an action. When this effect ends, restore (20,30,40,50)% HP. Lasts (3,2,2,1) turns. (The effect cannot be removed. Ignores immunity. Activates only 1 time per battle)
- ZH: **孤芳永生** — 行動結束時，如果自身2格範圍內沒有友軍部隊，則傷害提升16%，遭受傷害降低16%，持續1回合。若沒有處於[休眠]的狀態時，在遭受致命傷害時不會死亡，之後生命值恢復90%，並進入[休眠]:“無法行動，在效果結束時，恢復40%的生命”，持續2回合。（該效果無法免疫和驅散，每場戰鬥最多觸發1次）

## Classes (max-level base stats)
- Крылья уничтожения [bow] HP 3676 ATK 537 INT 294 DEF 263 MDEF 319 SKL 224 | range 2 | move 3 (полет)
  - bond lv4: When a unit's HP is below 70%, damage taken is reduced by 10% when entering combat. | bond lv7: When forced into battle by range attack, damage dealt increases by 10%.
- Святой мечник [sword] HP 4456 ATK 595 INT 294 DEF 295 MDEF 283 SKL 253 | range 1 | move 3 (ходьба)
  - bond lv4: If an enemy has a lower % of HP than you, damage taken is reduced by 10% upon entering combat. | bond lv7: When forced into battle by melee attack, damage dealt increases by 10%.
- ZH 破滅之翼: HP 3676 ATK 537 INT 294 DEF 263 MDEF 319 SKL 224 | move 3 range 2
- ZH 劍聖: HP 4456 ATK 595 INT 294 DEF 295 MDEF 283 SKL 253 | move 3 range 1
- ZH 復仇者 (lower class)
- ZH 劍士 (lower class)
- ZH 戰士 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Fleeting Flash** (Мимолетная вспышка) | type: assist | cost: 1 | range: on self | area: one target | cd: 4
  [Passive] When equipped with ranged soldiers, the movement type changes to [flying]. [Assist] Active skill. Teleports you to any square within range, increasing your mobility by 2 and applying [Deathblow]: If at least 1 enemy is within 1 square of the target before combat is initiated, this attack hits the enemy hero directly. Lasts 1 turn.
- [0 (base)] **Sun Slash** (Рассечение солнца) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing damage equal to 1.5x. After the battle, restores HP (30% of damage).
- [1A] **Arcane Blast** (Мистический взрыв) | type: mag. dmg | cost: 2 | range: 3 | area: 4 | cd: 5
  [Mag. Damage] Attacks multiple enemy units within range, dealing 0.36x AoE damage. Particularly effective against mages and holy units. Reduces the enemy's MDEF by 30% for 2 turns.
- [1C] **Reinforcement** (Усиление) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] After completion of the action, restores 20% of the unit's HP.
- [2A] **Broken Dream** (Разбитая мечта) | type: physical damage | cost: 2 | range: 2 | area: one target | cd: 3
  [Phys. damage] Attacks one enemy, dealing 1.4x damage. If you have melee soldiers, they will also take part in the attack. (Melee damage reduction does not affect this skill.) If there are no allied units within a radius of 3 tiles from you, then this attack ignores the effects of the guard and after destroying the enemy you can move another 2 cells.
- [2A] **Sleep** (Сон) | type: mag. dmg | cost: 2 | range: 2 | area: 1 | cd: 3
  [Mag. damage] Deals 0.25x AoE damage to target, removing 3 buffs from it and blocking its next move. (This effect cannot be removed.)
- [2C] **Bloody Grip** (Кровавая хватка) | type: physical damage | cost: 3 | range: 2 | area: one target | cd: 5
  [Phys. damage] Attacks one enemy, dealing 1.6x damage. Melee soldiers will also attack. (Melee damage reduction does not affect this skill.) After the battle, restores HP in an amount equal to 30% of the damage. This attack ignores 20% DEF for each enemy near the target (up to 40%). If there are no enemies within a radius of 2 tiles from the target, then after defeating the enemy you can perform a second action. (This repeated action can only be activated once per turn.)
- [2C] **MDEF Break** (Прорыв МЗАЩ) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Before battle, there is a 50% chance to reduce the enemy's MDEF by 25%. Lasts 1 turn.
- other personal skills (3C / transformed / not slotted):
  - **Ephemeral Flower** (Эфемерный цветок) | type: passive | cost: 1 | range:  | area:  | cd: 
  [Passive] When equipped with melee soldiers, this unit's movement type changes to [flying]. After being forced into battle, the enemy deals fixed damage to himself, equal to (ATK+INT) of the enemy hero x1, and restores Shilinka to the same number of HP. If Shilinka is in [Slumber] status, this effect is doubled

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **氣刃** | 物理傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍傷害。攜帶近戰士兵時，士兵也會同時進行攻擊。（該技能不會受到近戰傷害減免影響）
- **血腥之凜** | 物理傷害 | cost 3 | cd 5 | range 2格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.6倍傷害，攜帶近戰士兵時，士兵也會同時進行攻擊。（該技能不會受到近戰傷害減免影響）戰鬥後，恢復傷害數值30%的生命。如果目標相鄰1格每有一個敵軍則此次攻擊無視其20%防禦（上限40%）；如果目標周圍2格沒有敵軍時，則此次攻擊擊殺目標後可以再次行動。（此再行動效果不能在同一回合連續觸發）
- **鏡花** | 被動 | cost 1 | cd None | range None | area None
  [被動]攜帶近戰士兵時，部隊移動方式變為「飛行」。被攻擊進入戰鬥後，敵軍對自身造成一次[固定傷害]（傷害數值為敵軍英雄"攻擊"+"智力"的1倍）並恢復希琳卡生命（恢復量為敵軍英雄"攻擊"+"智力"的1倍），若希琳卡處於[休眠]狀態下，則該效果提升為2倍。
- **狙擊** | 物理傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.4倍的戰鬥傷害，對「飛兵」有特效。戰鬥後，50%的機率使敵軍“無法使用主動技能”，持續1回合。（該效果無法被驅散）
- **死鬥** | 被動 | cost 1 | cd None | range None | area None
  [被動]進入戰鬥時，部隊攻擊、技巧提升12%，防禦、魔防降低7%。
- **閃現** | 支援 | cost 1 | cd 4 | range 自身 | area 單體
  [被動]攜帶遠端士兵時，部隊移動方式變為「飛行」。[支援]主動使用，使自己傳送到範圍內任意一個格子上，同時獲得“移動力+2，和[絕殺]效果:主動進入戰鬥前，如果目標周圍1格內有一名及以上敵軍，此次攻擊直接攻擊敵方英雄。”持續1回合。

## Exclusive equipment
- EN: **Plumed mask** (helm) HP 34, MDEF 4 — DEF +10%. When actively attacking and entering battle, damage dealt +12%. Buffs given to self have duration +1. When in Slumber status, buffs on this unit will not decrease in duration.
  - unique/forge skill: ATK +5%, if the enemy does not die when using Blooy Grip, CD -3
- EN alt: **Plumed mask** (hat) HP 583, MDEF 48 — DEF +10%. When actively attacking and entering battle, damage dealt +12%. Buffs given to self have duration +1. When in Slumber status, buffs on this unit will not decrease in duration.
- ZH: **逆羽的假面** (頭盔) lv1 {'生命': 34, '魔防': 4} — 復仇弒焰: 防禦+2%。主動攻擊進入戰鬥，造成傷害提升12%。對自己施加的強化效果持續回合+1，在休眠狀態下身上的增益效果回合數不會減少。

## Rune / 鑄紋 skill (ZH)
- **孤月血願** — 

## Soldiers
- EN: Heavy Infantry, Cyborg Vessel, Elf, Elf Master, Sky Archer, Firebrand Sniper, Ambusher, Bandit, The Faceless, Forest Night Elf, Skeleton Warrior, Skeleton Knight, Giant Zombie, Crystal Elemental, Avenger of the Deep
- soldier bonus from hero: HP 25% ATK 35% DEF 25% MDEF 15%
- ZH: 天空射手, 素體改造人, 火弩狙擊手, 無面者, 密林夜精靈, 巨型靈俑, 深海復仇者, 融晶魔靈

## Bonds
- DEF bond partner: Brenda | ATK bond partner: Rainforce
- this hero is the DEF-bond for: Evil God Kreuger; ATK-bond for: King of the Red Moon
- heart bond lv4 (ZH): 破滅之翼：部隊血量低於70%時，進入戰鬥後遭受傷害降低10%。 / 劍聖：與血量百分比低於自身的部隊交戰時，進入戰鬥後遭受傷害降低10%。
- heart bond lv7 (ZH): 破滅之翼：受到遠端攻擊進入戰鬥時，傷害提升10%。 / 劍聖：受到近戰攻擊進入戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Full Moon, Rough Sea
- stars PvE/PvP: 2/3
- weapon: Crystal Stinger, Mimir's War-axe, Seal Guardian
- armor: Bloodline Magic Armor, Aeolus' Battle Armor, Forbidden Defender's Armor
- helm: Shilinka (exclusive)
- accessory: Twilight Star, Apex Boots, Lone Star Armlet
- soldiers: Heavy Infantry, Firebrand Sniper, The Faceless, Skeleton Knight

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 物理輸出, 弓兵, 獨行(身邊沒友軍時), 不死一次(之後休眠), 再行動(條件), 自回血, 不受近戰傷害減免, 5星, 養成度低
- 弓兵物理輸出，獨行俠：身邊 2 格沒有友軍時傷害 +16%、減傷 16%；有一次不死（回 90% 血但休眠 2 回合不能動）。只有 6 顆技能、戰力 6660、5 星——養成度低。沒有超絕。只有兩個關鍵字。從文字推的，沒在戰鬥裡驗過
