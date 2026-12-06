# Abishai / Абишай / 阿布沙伊特

names: Abishai | Абишай | 阿布沙伊特
rarity: SSR
unit_type: Demon / 魔物
factions: Dark Reincarnation / 黑暗輪迴, Yeless Legends / 傳說彼端, Mythical Realm / 超凡領域
gender: male
series_part: Мил | forge(Ковка): - | SP: -
forge_weapon_types: sword, knife | forge_armor: heavy
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Core of the Carnage** — When using skills they do not cooldown but instead the hero gains a layer of [Overheat] equal to the skill's cooldown time. For each layer of [Overheat], the damage dealt increases by (3, 4, 5, 6)%, up to a maximum of (15, 20, 25, 30)%. Cannot be immune or dispel. At the end of the action, if skills have not been used, loses 1 layer of [Overheat]. When receiving 5 layers of [Overheat], immediately gains [Overload] for 1 turn (cannot be immune or removed): Ignores 15% of the enemy's DEF; when using skills they go on cooldown and also gain [Overheat]. When losing [Overload], 5 layers of [Overheat] will be removed.
- ZH: **狂戮核心** — 使用主動技能不會進入冷卻，同時獲得等同於技能冷卻的[過熱]：造成傷害提升5%，最大提升25%，無法免疫，不可驅散。行動結束時，如果未使用過技能，失去1層[過熱]。獲得5層過熱時立刻獲得1回合的[超載]：無視敵軍15%的防禦，使用主動技能時，技能會進入冷卻，無法再次獲得[超載]，失去[超載]時移除5層[過熱]，無法免疫，不可驅散。

## Classes (max-level base stats)
-  [sword] HP 3800 ATK 584 INT 242 DEF 290 MDEF 232 SKL 149 | range 1 | move 3 (ходьба)
  - bond lv4: When attacked by an enemy with a debuff, damage taken in battle is reduced by 10%. | bond lv7: When fighting an enemy whose HP is lower than the unit's, damage dealt in battle is increased by 10%.
-  [demon] HP 4108 ATK 615 INT 220 DEF 301 MDEF 261 SKL 125 | range 1 | move 3 (ходьба)
  - bond lv4: When a unit has 100% HP, damage taken is reduced by 10%. | bond lv7: When actively attacking an enemy whose HP is higher than the unit's, damage dealt in battle increases by 10%.
- ZH 劍鬥統帥/阿布沙伊特: HP 3800 ATK 584 INT 242 DEF 290 MDEF 232 SKL 149 | move 3 range 1
- ZH 災厄神偶: HP 4108 ATK 615 INT 220 DEF 301 MDEF 261 SKL 125 | move 3 range 1
- ZH 劍鬥士/阿布沙伊特 (lower class)
- ZH 狂笑人偶 (lower class)
- ZH 戰士/阿布沙伊特 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Energy Torrent** (Поток воды энергии) | type: physical damage | cost: 2 | range: 3 | area: straight | cd: 3
  [Phys. Damage] Attacks all enemies in 3 straight lines, dealing 0.36x AoE damage and placing an 'Accessory Skill Disable' debuff on them for 2 turns. Cannot be dispel. If the target is an NPC, the effect is replaced with 'Increase damage taken by 20%', lasts for 2 turns, and cannot be dispel. When using this skill during [Overload], the affected area is placed under the 'Energy Trap' terrain effect for 2 turns: when the enemy ends the effect on that area, they will take a fixed damage equal to 1x Abishai's ATK.
- [0 (base)] **Sun Slash** (Рассечение солнца) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing damage equal to 1.5x. After the battle, restores HP (30% of damage).
- [1A] **Ninjutsu** (Ниндзюцу) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] All passable terrain is treated as "Plains". If the terrain increases DEF, ATK increases by the same amount.
- [1C] **MDEF Break** (Прорыв МЗАЩ) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Before battle, there is a 50% chance to reduce the enemy's MDEF by 25%. Lasts 1 turn.
- [2A] **Wind Pressure** (Давление ветра) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] After dealing damage with this unit, deals damage to enemies within a radius of 2 tiles (0.1x hero's ATK). Has a 50% chance to apply a random debuff to each target.
- [2A] **Roar** (Рёв) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing damage equal to 1.3x. Removes 2 enemy buffs before battle. In addition, reduces the enemy's ATK and INT by 20%. Lasts 1 turn.
- [2C] **Life Drain** (Высасывание жизни) | type: physical damage | cost: 3 | range: 1 | area: one target | cd: 4
  [Passive] For each layer of [Overheat], damage taken is reduced by 6%, up to 30%. [Phys. Damage] Attacks one enemy dealing 1.8x damage. For each layer of [Overheat] removes 1 buff from the target. When using the skill during [Overload], the critical strike chance increases by 100% and after the battle, restores HP equal to 30% of the damage dealt during the battle. If the target is killed, [Overload] is removed after the battle (Cooldown CD: the [Overload] removal effect can be activated again after 5 turns).
- [2C] **Regenerate** (Регенерация) | type: assist | cost: 1 | range: 2 | area: Single | cd: 1
  [Support] Active skill. Restores 10% HP to one friendly unit after each battle. Lasts 2 turns.
- other personal skills (3C / transformed / not slotted):
  - **Overload Drive** (Перегрузка привода) | type: active | cost: 1 | range: self | area: one target | cd: 2
  [Passive] At the end of the action, if an active skill was used and there is no [Overload], can move another 2 cells and attack again. [Active] Used actively, increases ATK and INT by 20% for 2 rounds, and also gets [Shield]: immunity to all debuffs, as well as a shield of 25% of the unit's maximum HP. When using this skill during [Overload], the recovery time of all other skills will be -1, restores 100% HP, the duration of buffs will not be reduced, and [Shield] becomes [Overload Shield]: immunity to all debuffs and a shield of 50% of the unit's maximum HP. [Shield] and [Overload Shield] cannot be dispel.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **氣刃** | 物理傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍傷害。攜帶近戰士兵時，士兵也會同時進行攻擊。（該技能不會受到近戰傷害減免影響）
- **爆發驅動** | 主動 | cost 1 | cd 2 | range 自身 | area 單體
  [被動]行動結束時使用過主動技能且沒有[超載]，可以再行動2格，可再次攻擊。[主動]主動使用，攻擊、智力提升20%，持續2回合；獲得[護盾]：免疫所有弱化效果，可以抵擋部隊最大生命25%的傷害；[超載]時使用該技能，其他技能冷卻時間-1，恢復部隊100%的生命，行動結束時強化效果持續時間不會減少，並且[護盾]變為[超載護盾]：免疫所有弱化效果，可以抵擋部隊50%最大生命的傷害。（[護盾]及[超載護盾]均不可驅散）
- **不屈** | 被動 | cost 1 | cd None | range None | area None
  [被動]抵擋一次致命傷害，並且生命值恢復20%。每場戰鬥最多觸發一次。
- **斬陽** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍傷害。戰鬥後，恢復傷害數值30%的生命。
- **壓制** | 被動 | cost 1 | cd None | range None | area None
  [被動]當部隊生命百分比高於敵軍時，進入戰鬥時攻擊提升12%。
- **破甲** | 被動 | cost 1 | cd None | range None | area None
  [被動]進入戰鬥前，50%的機率使得敵軍的防禦降低20%，持續1回合。
- **能量洪流** | 物理傷害 | cost 2 | cd 3 | range 3格 | area 直線
  [物理傷害]攻擊3條直線上的所有敵軍，造成0.36倍的範圍傷害，對敵軍施加“飾品技能失效”，持續2回合，無法被驅散。當目標為非玩家英雄時，該效果替換為“遭受傷害提升20%”，持續2回合，無法被驅散；[超載]時在命中的格子上施加2回合的特殊效果[能量陷阱]：當敵軍單位移動至其上，在行動結束時，受到施加者攻擊1倍的[固定傷害]。
- **大喝** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.3倍傷害。戰前驅散敵軍2個強化效果。並使其“攻擊、智力”降低20%，持續1回合。

## Exclusive equipment
- EN: **Global - 23.07.2026** (helm) HP 583, MDEF 48 — HP +10%. For each stack of Overheat Mobility increases by +1 (maximum +3). Losing [Overload] reduces the cooldown of all skills by 2. If a skill was used during a turn and [Overload] is missing the duration of the buffs is not reduced.
- EN alt: **Global - 23.07.2026** (hat) HP 583, MDEF 48 — HP +10%. For each stack of Overheat Mobility increases by +1 (maximum +3). Losing [Overload] reduces the cooldown of all skills by 2. If a skill was used during a turn and [Overload] is missing the duration of the buffs is not reduced.
- ZH: **神偶之枷** (頭盔) lv1 {'生命': 34, '魔防': 4} — 超限驅動: 生命+2%。每有1層過熱，移動力+1，最多+3；失去[超載]時所有技能冷卻時間減少2回合，行動結束時使用過主動技能且沒有[超載]則強化效果持續時間不減少。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Elite Infantry, Warrior, Heavy Infantry, Berserker, Cyborg Vessel, Gallant Duelist, Amazon, Amazon Champion, Hoplite, Skeleton Warrior, Skeleton Knight, Giant Zombie, Wild Gladiator, Dark Guard SP, Sister of Retribution, Divine Swordsman
- soldier bonus from hero: HP 30% ATK 35% DEF 20% MDEF 15%
- ZH: 暗黑衛隊SP, 華鎧決鬥者, 巨型靈俑, 素體改造人, 方陣列兵, 荒蠻角鬥士

## Bonds
- heart bond lv4 (ZH): 劍鬥統帥：受到具有“弱化效果”的部隊攻擊進入戰鬥時，遭受傷害降低10%。災厄神偶:部隊血量100%時，遭受傷害降低10%。
- heart bond lv7 (ZH): 劍鬥統帥:與血量百分比低於自身的部隊交戰時，進入戰鬥後傷害提升10%。災厄神偶:主動攻擊血量百分比高於自身的部隊時，進入戰鬥後傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Clock, Breeze
- stars PvE/PvP: 3/3
- weapon: Seething Scale, Mjolnir
- armor: Sun Praiser`s Chainmail, Tiamat's Blessing, Forbidden Defender's Armor
- helm: Winged Helm of Twilight, Vampire's Mask
- accessory: Apex Boots, Wings of Hidden Splendor
- soldiers: Gallant Duelist, Giant Zombie, Hoplite

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 物理輸出, 技能不進冷卻, 再行動, 護盾, 免疫弱化(護盾中), 易傷(對電腦), 直線範圍傷害, 5星
- 魔物物理輸出：主動技能放了不進冷卻，改成疊[過熱]（每層傷害 +5%）；疊滿 5 層進[超載]1 回合後技能才開始冷卻。爆發驅動每回合放完還能再行動。只有 8 顆技能、沒帶 3C。5 星。沒有超絕。從文字推的，沒在戰鬥裡驗過
