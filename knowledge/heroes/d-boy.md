# D-boy / Д-мен / D-Boy

names: D-boy | Д-мен | D-Boy | 迪波威
rarity: SSR
unit_type: Flier / 飛兵
factions: Protagonist Halo / 主角光環, Time Nexus / 時空樞紐, Langrisser Reincarnation / 夢幻轉生
gender: male
series_part:  | forge(Ковка): - | SP: -
forge_weapon_types: axe, lance | forge_armor: light
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Tekkaman** — ATK and DEF increase by (10, 15, 20, 25)%. At the end of the turn can activate [Continuous Combat]: the duration of buffs is not reduced and the hero can move again with remaining mobility and attack again. Also gains the [Continuous Combat] effect: Damage dealt +20%, restores HP after battle equal to 20% of the damage dealt during battle. Lasts until the start of the next turn. Cannot be immune or removed. If [Continuous Combat] is active, at the end of the turn can activate [Superior Combat]: reduces the cooldown of the skill with the current longest cooldown by 5, the duration of buffs is not reduced and the hero can move again with remaining mobility and attack again. After this, at the end of the turn gains the [Berserk] effect: loss of control, immunity to all debuffs and normal attacks deal 1.5x damage. Lasts 1 turn. Cannot be immune or removed. (Trigger cooldown: the talent effect can be activated again after (4, 3, 2, 2) turns).
- ZH: **宇宙騎士** — 攻擊，防禦提升10%。行動結束時可選擇釋放[連續戰鬥]:強化效果回合數不會減少，可以剩餘移動力再次攻擊，並獲得[連續戰鬥]:“造成傷害提升20%，進入戰鬥後恢復造成傷害20%的生命”，持續至下回合開始，無法免疫，不可驅散；[連續戰鬥]狀態下變為選擇釋放1次[過限戰鬥]：減少當前冷卻時間最長的傷害技能5回合冷卻時間，強化效果回合數不會減少，可以剩餘移動力再次攻擊，之後行動結束時獲得[暴走]:“失去控制，免疫所有弱化效果，普通攻擊造成1.5倍傷害”，持續1回合，無法免疫，不可驅散。（[觸發冷卻]需要間隔4回合才可以再次使用[連續戰鬥]）

## Classes (max-level base stats)
-  [fly] HP 4280 ATK 598 INT 261 DEF 328 MDEF 301 SKL 155 | range 1 | move 5 (полет)
  - bond lv4: When attacked by an enemy whose HP is higher than the unit's, damage taken is reduced by 10%. | bond lv7: When HP is above 80% damage dealt increases by 10%.
- ZH 救世孤星: HP 4280 ATK 598 INT 261 DEF 328 MDEF 301 SKL 155 | move 5 range 1
- ZH 宇宙騎士 (lower class)
- ZH 獨行利刃 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Roar** (Рёв) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing damage equal to 1.3x. Removes 2 enemy buffs before battle. In addition, reduces the enemy's ATK and INT by 20%. Lasts 1 turn.
- [0 (base)] **Boost** (Ускорение) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When entering battle, the unit's ATK increases by 7%.
- [0 (base)] **MDEF Intimidate** (Запугивание МЗАЩ) | type: passive | cost: 2 | range: - | area: - | cd: -
  [Passive] After performing an action, reduces the MDEF of all enemies within a radius of 3 tiles by 20%. Lasts 1 turn.
- [0 (base)] **Regenerate** (Регенерация) | type: assist | cost: 1 | range: 2 | area: Single | cd: 1
  [Support] Active skill. Restores 10% HP to one friendly unit after each battle. Lasts 2 turns.
- [0 (base)] **MDEF Break** (Прорыв МЗАЩ) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Before battle, there is a 50% chance to reduce the enemy's MDEF by 25%. Lasts 1 turn.
- [1B] **Anti-Material Cannon** (Антиматериальная пушка) | type: physical damage | cost: 3 | range: 2 | area: one target | cd: 5
  [Physical Damage] Attacks one enemy dealing 1.8x damage. Before combat applies the [Disintegration] effect to the enemy: if the enemy's DEF is greater than MDEF when entering combat all physical damage taken in this battle will be considered magical damage. After combat applies the 'Unable to activate the [Lethal Damage Resistance]' effect to the enemy (in PVE mode this is replaced by 'Increased damage taken by 20%'). Both effects last for 2 turns and cannot be removed. In this battle damage to enemy soldiers is increased by 100% and if the enemy has no soldiers the hero's critical strike chance is increased by 100% and critical damage by 20% in this battle. Melee soldiers will also attack (this skill is not affected by the melee damage reduction). If used in [Continuous Combat] state, before combat reduces the duration of all enemy buffs by 1 and after combat deals 0.16x AoE damage to all enemies within 2 tiles around the target and applies [Disintegration] to them.
- [2B] **Knight's Lance** (Рыцарской копье) | type: physical damage | cost: 2 | range: 2 | area: one target | cd: 2
  [Physical Damage] Attacks one enemy dealing 1.5x damage. After combat gains the 'attacks before the enemy when entering combat' buff. Lasts 2 turns and cannot be removed. If in [Continuous Combat] mode, additionally reduces the enemy's mobility by 2 before combat and prevents them from activating the Guard effect. Lasts 1 turn. Melee soldiers will also attack (this skill is not affected by melee damage reduction).
- [2B] **Block** (Блок) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When subjected to a melee attack, has a 30% chance to reduce physical damage by 30%.
- other personal skills (3C / transformed / not slotted):
  - **Meteor Strike** (Метеоритный удар) | type: physical damage | cost: 1 | range: 4 | area: straight | cd: 3
  [Passive] While [Continuous Combat] is active, when the talent triggers at the end of the turn, you can choose to use this skill with its range increased by +2. [Physical Damage] Selects one tile within a straight line. Then selects a tile perpendicular to the previously selected tile with a remaining range +1. This can be done twice (up to 3 tile selections). All enemies along the way are dealt 0.2x AoE damage and the unit is teleported to the final chosen skill tile.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **斬陽** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍傷害。戰鬥後，恢復傷害數值30%的生命。
- **增援** | 被動 | cost 1 | cd None | range None | area None
  [被動]行動結束時，恢復自身部隊20%生命。
- **防禦威嚇** | 被動 | cost 2 | cd None | range None | area None
  [被動]行動結束時，使得周圍2格以內所有敵軍的防禦降低15%，持續1回合。
- **大喝** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.3倍傷害。戰前驅散敵軍2個強化效果。並使其“攻擊、智力”降低20%，持續1回合。
- **破甲** | 被動 | cost 1 | cd None | range None | area None
  [被動]進入戰鬥前，50%的機率使得敵軍的防禦降低20%，持續1回合。
- **騎士長槍** | 物理傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍傷害，戰鬥後獲得“進入戰鬥時先於敵軍進行攻擊”，持續2回合，不可驅散。[連續戰鬥]狀態下變為戰前獲得“進入戰鬥時先於敵軍進行攻擊”，持續2回合，不可驅散，且戰前使敵軍移動力-2且無法進行護衛，持續1回合，不可驅散。攜帶近戰士兵時，士兵也會同時進行攻擊。（該技能不會受到近戰傷害減免影響）
- **流星突襲** | 物理傷害 | cost 1 | cd 3 | range 4格 | area 直線
  [被動][連續戰鬥]狀態下觸發天賦行動結束時釋放技能效果時，可選擇釋放[流星突襲]且技能射程+2。[物理傷害]選擇直線範圍內單個位置，選擇位置後可再次選擇垂直方向上終點，此次格數為剩餘格數+1（僅生效1次），最多額外選擇2次，對路徑上所有敵軍造成0.2倍範圍傷害，攻擊時傳送至技能終點。
- **奔雷** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍的戰鬥傷害。戰前獲得[御風]:生命大於50%進入戰鬥時，遭受傷害降低15%。持續2回合。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Horned Dino, Bone Dino, Hell Hound, Giant Lizard Rider, Fang subjugator, Griffin Rider, Griffin Knight, Black Pegasus Knight, Dragon Trooper
- soldier bonus from hero: HP 25% ATK 40% DEF 15% MDEF 20%
- ZH: 黑天馬騎士, 龍裔戰士, 巨蜥騎手, 獠牙懾服者, 地獄犬, 獅鷲騎兵

## Bonds
- heart bond lv4 (ZH): 救世孤星：被血量百分比高於自身的部隊攻擊時，進入戰鬥後遭受傷害降低10%。
- heart bond lv7 (ZH): 救世孤星：部隊血量高於80%時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Morning Glory, Full Moon
- stars PvE/PvP: 4/3
- weapon: Scarlet Reaper, Roar of the Titan, Ragnarok, Routing Light
- armor: Demonic Cuirass of Ruin, Last Rites, Forbidden Defender's Armor, Arcane Battlegarb
- helm: Fury of Tyr, Shadow of the Night Owl, Call of Eternity
- accessory: Bloodthirsty Nail, Celestial Planisphere, Spirit Boots, Slayer's Emblem
- soldiers: Black Pegasus Knight, Griffin Knight SP, Dragon Trooper SP, Hell Hound SP

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 物理輸出, 再攻擊(連續戰鬥), 暴走(失控), 先攻(條件), 傳送突進, 3星, 養成度低
- 飛兵物理輸出：每 4 回合可以「連續戰鬥」再打一次，再用一次就進[暴走]（失去控制一回合）。3 星、戰力 5832，目前帶的三顆都是通用技能。沒有超絕。合作角色。從文字推的，沒在戰鬥裡驗過
