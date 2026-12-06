# Tidal Vindicator / Хранитель волн / 曉浪馭虹使

names: Tidal Vindicator | Хранитель волн | 曉浪馭虹使 | 驍浪馭虹使
rarity: LLR
unit_type: Naval / 水兵
factions: Princess Alliance / 公主聯盟, Yeless Legends / 傳說彼端, Langrisser Reincarnation / 夢幻轉生
gender: female
series_part:  | forge(Ковка): - | SP: -
forge_weapon_types: axe, hammer | forge_armor: light
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Daughter of the Sea** — ATK and DEF increase by (15, 20, 25, 30)%. At the start of the turn, creates a special terrain effect [Mirage] within a 5-tile radius around an enemy unit (lasts 3 turns). When any unit finishes an action, summons phantoms of unsummoned enemy units located near the [Mirage] onto symmetrical empty tiles centered on the [Mirage]. If an enemy moves outside the [Mirage] circle, their phantoms dissapear. When an enemy ends their turn on a [Mirage] tile, all enemies within the circle around the [Mirage] take 0.2x AoE damage; the [Mirage] terrain effect is then removed and that enemy gains the 'current terrain counts as water' status for 1 turn. A maximum of (3, 4, 5, 6) [Mirage] terrain effects can exist. A maximum of 8 phantoms can exist simultaneously. Damage taken by phantoms is increased by 100%. When a phantom takes damage, it deals 25% of the damage received (of the same type) to the original unit. In PvE mode, damage taken by phantoms is increased by 50%.
- ZH: **海的女兒** — 攻擊、防禦提升20%。回合開始時在周圍5格靠近敵軍的格子生成1個[蜃影]：任意單位行動結束時，投射周圍1圈非召喚物敵軍的“虛影”，較高地形覆蓋優先順序，持續3回合，我方最多同時存在4個。敵軍在[蜃影]上行動結束時，自身對其周圍1圈造成0.2倍的範圍傷害，之後移除並使其獲得1回合“所處地形視為‘水中’”。“虛影”最多同時存在8個，遭受傷害提升100%，被主動攻擊時對本體造成本次損失生命25%的[傳遞傷害]（受到遭受傷害提升或減免效果影響，非競技模式中提升至50%）。

## Classes (max-level base stats)
-  [water_LLR] HP 4423 ATK 598 INT 239 DEF 305 MDEF 285 SKL 240 | range 1 | move 4 (пловец)
  - bond lv4: While in water, physical damage taken is reduced by 10%. | bond lv7: When HP is above 80%, damage dealt increases by 10%.
-  [fly_LLR] HP 4108 ATK 598 INT 217 DEF 305 MDEF 319 SKL 184 | range 1 | move 5 (полет)
  - bond lv4: When a unit's HP is at 100%, damage taken is reduced by 10%. | bond lv7: AoE damage is increased by 10% while at air.
- ZH 海平之望: HP 4423 ATK 598 INT 239 DEF 305 MDEF 285 SKL 240 | move 4 range 1
- ZH 燦虹之星: HP 4108 ATK 598 INT 217 DEF 305 MDEF 319 SKL 184 | move 5 range 1
- ZH 海潮之守 (lower class)
- ZH 馭虹之翼 (lower class)
- ZH 驍浪者 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Wind Surge** (Прылив ветра) | type: heal | cost: 2 | range: 5 | area: straight | cd: 3
  [Passive] Unit Range +1 for each allied [Wind's Blessing] terrain effect (up to +3). At the start of the turn creates a [Wind's Blessing] terrain effect at the unit's position lasting 3 turns: allies within a 1-circle radius are treated as being on defensive terrain (DEF +20%) and have debuff durations reduced by 1; additionally, the unit removes 1 debuff from an enemy when attacking or entering combat. [Heal] Selects a target point along a straight line within 5 tiles, allowing for up to 2 perpendicular changes of direction. For each defensive terrain element or terrain effect along the path the maximum range increases by 1 (up to a maximum of 4). Restores HP to all allies along the path equal to 2.5x ATK and generates [Wind's Blessing] at the locations of all allies along the path.
- [0 (base)] **Retribution** (Возмездие) | type: mag. dmg | cost: 2 | range: Self | area: 2 | cd: 3
  [Mag. damage] Deals 0.3x AoE damage to all enemies within 2 tiles and removes 2 buffs
- [1A] **Rainbow Sky** (Радужное небо) | type: active | cost: 1 | range: 5 | area: one target | cd: 3
  [Passive] After actively using a skill to create a terrain effect, the unit can move an additional 2 tiles and attack again. Buff durations on the hero do not decrease (this effect can trigger once per turn and shares the extra action mechanic with the 'Rainbow Sea' skill). When positioned on defensive terrain or within 1 circle of a friendly terrain effect, the unit becomes immune to damage from AoE skills. [Active] Creates a [Wind's Blessing] terrain effect at the target location: allies within 1 circle are treated as being on defensive terrain and gain +20% DEF; debuff durations on them are reduced by 1 and they remove 1 debuff from the enemy when attacking and entering combat. Lasts 3 turns.
- [1C] **Mirage Breath** (Дыхание миража) | type: physical damage | cost: 2 | range: 5 | area: straight | cd: 3
  [Physical Damage] Selects a point in a straight line within 5 tiles and can make up to 2 perpendicular changes in direction. For each defensive terrain element or terrain effect along the path the limit of targetable tiles increases by 1 (maximum 4). Deals 0.3x AoE damage to all enemies in the path and applies the effect 'Phantom damage transfer is increased by 30%, or by 300% if there are no soldiers initially.' Lasts 2 turns. Afterward, removes all enemies terrain effects within the skill's range. If a friendly [Mirage] is hit, creates a [Mirage] in the furthest space along the skill's path where there is no enemy.
- [2A] **DEF Command** (Команда ЗАЩ) | type: passive | cost: 2 | range: - | area: - | cd: -
  [Command] All allies within 2 tiles gain +10% DEF.
- [2A] **Freeze Strike** (Ледяной удар) | type: mag. dmg | cost: 1 | range: 2 | area: Single | cd: 1
  [Mag. damage] Attacks one enemy, dealing 1.5x damage, with a bonus in battles against lancers.
- [2C] **Rainbow Glow** (Радужное сияние) | type: active | cost: 3 | range: self | area: one target | cd: 4
  [Active] Grants [Overflow]—an undispellable buff lasting 2 turns: [Command] If an enemy unit is surrounded by 2 or more [Mirages] and has less than 30% HP, it instantly dies after taking damage transferred from a phantom (in PvE mode, the HP threshold is removed and replaced by fixed damage equal to 3x the attacker's ATK or INT, whichever is higher); when allies positioned on defensive terrain or within 1 tile of friendly terrain effects are targeted by an enemy skill, the required skill range increases by +1 for every tile of distance to the opponent (max +3; does not apply to skills with a range of 1); at the end of the turn, the duration of 3 random debuffs is reduced by 1, 30% of Max HP is restored and the cooldown of all attack skills is reduced by 1. After use, this skill is replaced by [Blast Waves]. When [Overflow] expires, the skill reverts to [Rainbow Glow]. [Blast Waves]: Cooldown 4, Range 6, Area: Straight [Command] After an ally deals damage to an enemy 1 terrain effect [Mirage] will appear near the nearest enemy. [Phys. Damage] Attacks all enemies in 3 straight lines dealing 0.36x damage and restoring all hit allies' HP equal to 2.5x their ATK and reducing the duration of debuffs by 1. When a unit is on defensive terrain or within 1 circle of friendly terrain effect the skill's range increases to 5 lines. When hitting 3 or more enemies reduces the skill's cooldown by 4. If an enemy is defeated by this skill, the duration of [Overflow] is not reduced.
- [2C] **Ice Dragon Breath** (Дыхание ледяного дракона) | type: mag. dmg | cost: 2 | range: 5 | area: Straight line | cd: 5
  [Mag. damage] Attacks all enemies in 3 straight lines, dealing 0.36x AoE damage. Particularly effective against [lancers]. Also reduces enemy mobility by 1 for 2 turns.
- other personal skills (3C / transformed / not slotted):
  - **Rainbow Sea** (Радужное море) | type: active | cost: 1 | range: 5 | area: one target | cd: 3
  [Passive] After actively using the skill to create a terrain effect, the unit can move an additional 2 tiles and attack again. Buff durations on the hero do not decrease (this effect can trigger once per turn and shares the extra action mechanic with the 'Rainbow Sky' skill). Increases damage dealt by 25% and reduces damage taken by 25% when attacking targets not on defensive terrain. All terrain the unit moves on is treated as water and the unit's mobility is increased by 1. [Active] Creates a [Mirage] terrain effect at the specified location.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **蜃息** | 物理傷害 | cost 2 | cd 3 | range 5格 | area 直線
  [物理傷害]可以選擇5格直線範圍內單個位置，最多進行2次垂直方向變更，路徑上每有1個防禦地形或地形效果則可選擇格數+1，最多+4，對路徑上所有敵軍造成0.3倍的範圍傷害，並施加“受到[傳遞傷害]提升30%，若初始未攜帶士兵則改為300%”，持續2回合，之後清除技能範圍內所有敵軍的地形效果，若命中友軍的[蜃影]則在路徑最遠沒有敵軍的空位上生成1個[蜃影]。
- **虹輝綻放** | 主動 | cost 3 | cd 4 | range 自身 | area 單體
  [主動]主動使用，獲得2回合不可驅散的[滿溢]：[指揮]若敵軍周圍1圈存在2個及以上[蜃影]，且生命小於30%時，受到“虛影”的[傳遞傷害]後將立即死亡（非競技模式中沒有生命限制並且替換為“受到攻擊者攻擊或智力較高者3倍的[固定傷害]”）；處於防禦地形或友軍地形效果周圍1圈範圍內的友軍，被敵軍技能直接選中時每距離自身1格所需的射程+1，最多+3（對射程為1的技能無效），行動結束時使隨機3個弱化效果持續回合-1，恢復30%部隊最大生命，並使所有傷害技能冷卻時間-1。使用後替換為[屹浪貫虹]，[滿溢]移除時還原。
- **水槍** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍的傷害。在水中傷害為2倍。
- **虹之空** | 主動 | cost 1 | cd 3 | range 5格 | area 單體
  [被動]主動使用技能生成地形效果後，可再行動2格，可再次攻擊，身上攜帶的強化效果回合數不會減少（每回合最多觸發1次，與[虹之海]的再行動效果共用）。處於防禦地形或者友軍地形效果周圍1圈範圍內時，免除範圍技能攻擊傷害。[主動]主動使用，在指定目標位置生成特殊效果[風佑]：周圍1圈友軍視為處於20%防禦增強的地形上，受到弱化效果持續回合數-1，被攻擊進入戰鬥前驅散敵軍1個強化效果，有較高地形覆蓋優先順序，持續3回合。
- **風湧** | 治療 | cost 2 | cd 3 | range 5格 | area 直線
  [被動]場上每有1個友軍施加的[風佑]，部隊射程+1，最多+3。回合開始時在自身位置生成特殊效果[風佑]：周圍1圈友軍視為處於20%防禦增強的地形上，受到弱化效果持續回合數-1，被攻擊進入戰鬥前驅散敵軍1個強化效果，有較高地形覆蓋優先順序，持續3回合。[治療]可以選擇5格直線範圍內單個位置，最多進行2次垂直方向變更，路徑上每有1個防禦地形或地形效果則可選擇格數+1，最多+4，恢復路徑上所有友軍施法者攻擊2.5倍的生命，並在路徑上所有友軍所處位置生成[風佑]。
- **龍息** | 物理傷害 | cost 2 | cd 5 | range 自身 | area 2格
  [物理傷害]對自身周圍2格內的所有敵軍造成0.36倍的範圍傷害，並對每個目標施加隨機的弱化效果。戰後獲得[禦風]:生命大於50%進入戰鬥時，遭受傷害降低15%。持續2回合。
- **虹之海** | 主動 | cost 1 | cd 3 | range 5格 | area 單體
  [被動]主動使用技能生成地形效果後，可再行動2格，可再次攻擊，身上攜帶的強化效果回合數不會減少（每回合最多觸發1次，與[虹之空]的再行動效果共用）。與不處於防禦地形的目標交戰時造成的傷害提升25%，遭受的傷害降低25%。自身所有可以通過的地形都視為“水中”，士兵移動力+1。[主動]主動使用，在指定目標位置生成特殊效果[蜃影]。
- **整軍** | 被動 | cost 1 | cd None | range None | area None
  [被動]部隊生命值高於90%時，攻擊、防禦提升10%。
- **攻擊指揮** | 被動 | cost 2 | cd None | range None | area None
  [指揮]周圍2格以內的所有友軍攻擊、智力提升10%。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Merman Lord, Lobster, Tide Master, Lobster Behemoth, Tidal Elf, Pirate Raider, Glacial Elemental, Dark Wave Scales, Griffin Rider, Griffin Knight, Angel, Mechanical Dragon Knight, Paladin, Templar Knight
- soldier bonus from hero: HP 30% ATK 20% DEF 30% MDEF 30%
- ZH: 潮汐精靈, 暗潮之鱗, 天使, 冰川元素, 深洋海盜, 機械龍騎士, 機械龍騎士SP, 龍蝦巨獸

## Bonds
- heart bond lv4 (ZH): 海平之望：在水中時，遭受物理傷害降低10%。燦虹之星：部隊血量100%時，遭受傷害降低10%。
- heart bond lv7 (ZH): 海平之望：部隊血量高於80%時，傷害提升10%。燦虹之星：在天空時，範圍傷害提升10%о
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Morning Glory, Magic, Full Moon
- stars PvE/PvP: 5/5
- weapon: Scarlet Reaper, Throne Guardian
- armor: Last Rites, Tennyo's Robe
- helm: Shadow of the Night Owl, Tennyo's Headdress, Njord's Feathered Crown
- accessory: Astral Tesseract, Swordsmith's Medal, Wings of Hidden Splendor, Apex Boots
- soldiers: Lobster Behemoth, Angel, Tidal Elf SP, Mechanical Dragon Knight SP

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 再行動, 地形效果, 傳遞傷害, 範圍物理, 治療(攻擊倍率), 驅散強化, 非6星
- 靠地形效果運作的物理輸出兼輔助：生成[蜃影]（投射敵軍的虛影，打虛影會把傷害傳給本體）與[風佑]（友軍視為站在防禦地形），生成地形後可再行動。機制很繞，我只看懂字面，實際怎麼打要看學長用或實戰。只有 4 星、COST 上限 4，照學長說的「上陣以 6 星為主」她平常應該不上。從文字推的，沒在戰鬥裡驗過
