# Dragonslayer / Драконоборец / 炎龍破滅者

names: Dragonslayer | Драконоборец | 炎龍破滅者
rarity: LLR
unit_type: Demon / 魔物
factions: Empire's Honor / 帝國之輝, Dark Reincarnation / 黑暗輪迴, Yeless Legends / 傳說彼端
gender: male
series_part:  | forge(Ковка): - | SP: -
forge_weapon_types: lance, axe | forge_armor: light
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Endless Fury** — In battle change a class disadvantage to a class advantage. Damage taken is reduced by (15, 20, 25, 30)%. When any unit dies within 3 tiles, gains [Fury]: Cannot die from fatal damage, instead restores HP to the level before that damage and reduces the duration of the [Fury] buff by 1 turn, while the hero's maximum HP is reduced by (30, 25, 20, 15)%; when the enemy ends the action within 3 tiles, they are automatically attacked by this hero and cannot be guarded. Lasts 2 turns and can't be dispel. If the unit's HP before the battle is higher than the enemy's, it attacks earlier, otherwise restores 30% of its HP from the damage dealt in battle.
- ZH: **無盡狂怒** — 部隊兵種剋制反轉，遭受傷害降低30%。周圍3格範圍內任意部隊死亡時，自身獲得[狂怒]:“受到致命傷害時不會死亡，該效果持續時間減少1回合，英雄最大生命值降低15%，之後部隊生命值恢復到本次傷害之前的血量；敵軍在周圍3格範圍內行動結束時，會受到自身戰鬥攻擊且無法被護衛”，持續2回合，不可驅散。部隊生命百分比不高於敵軍時，戰後恢復造成傷害30%的生命反之先於敵軍進行攻擊。

## Classes (max-level base stats)
-  [demon_LLR] HP 5187 ATK 580 INT 271 DEF 415 MDEF 261 SKL 90 | range 1 | move 4 (парение)
  - bond lv4: When a unit's HP is below 70%, damage taken after entering combat is reduced by 10%. | bond lv7: When actively attacking an enemy whose HP is higher, the damage dealt increases by 10% after entering the battle.
-  [fly_LLR] HP 4853 ATK 580 INT 247 DEF 383 MDEF 272 SKL 121 | range 1 | move 5 (полет)
  - bond lv4: When actively attacking and entering combat, damage taken is reduced by 10%. | bond lv7: When fighting an enemy with a debuff, damage dealt increases by 10%.
- ZH 炎獄掌控者: HP 5187 ATK 580 INT 271 DEF 415 MDEF 261 SKL 90 | move 4 range 1
- ZH 赤曜征服者: HP 4853 ATK 580 INT 247 DEF 383 MDEF 272 SKL 121 | move 5 range 1
- ZH 炎獄使徒 (lower class)
- ZH 赤曜狂龍 (lower class)
- ZH 破滅者 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Backbreaker** (Крепкий орешек) | type: phys. dmg | cost: 1 | range: 1 | area: Single | cd: 1
  [Phys. damage] When attacking a single enemy, the damage increases by 1.2. If this attack is not guarded, it will apply [displacement] after combat. Displace an enemy to an empty cell behind you.
- [0 (base)] **Gospel** (Проповедь) | type: assist | cost: 2 | range: 3 | area: Single | cd: 2
  [Assist] Active skill. Increases ATK, INT and DEF of one unit by 20% and gives it immunity to debuffs. Lasts 2 turns.
- [1A] **Skyshatter Dragon** (Дракон Разрушитель небес) | type: active | cost: 3 | range: 3 | area: 3 | cd: 2
  [Active] Select a tile in a straight line. At the start of the next round gains the effect of [Rage] and enters the [Dragon's Rage] state: '[Skyshatter Dragon] skill is replaced by [Flame Domain]; damage dealt increases by 30%, the number of buff rounds will not be reduced at the end of the effect,' and then teleports to the target location and deals 0.3x AoE damage (the above effect is triggered immediately if the hero already has [Rage]). After use, it can act again, the mobility of this action is equal to the remaining mobility. ([Dragon's Rage] cannot be imbued or removed, and coexists with the [Rage] state.) . [Flame Domain]: Cooldown: 5 turns / Range: 1 tile / Area: Single target [Passive] Received [fixed damage] is converted into healing; the cooldown of all damage skills after battle is -1. [Command] Enemies within 3 tiles around cannot receive the 'repeat move' effect; when going beyond the range of the command, an additional 1 mobility point will be spent. [Physical Damage] Attacks one enemy, dealing 1.7x damage. Before battle, all skills of equipment of the enemy will be disabled (except for Max HP), when the target is an NPC, the effect is replaced by reducing all attributes by 30%. Lasts 2 turns, cannot be removed. After battle, a description of the enemy's skills of equipment will be obtained (up to 2 pieces for each part, the same equipment cannot be obtained twice, except for Max HP); When the target is a non-player hero, the effect is replaced with an increase to all attributes by 30%, lasts for 2 turns.
- [1C] **Block** (Блок) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When subjected to a melee attack, has a 30% chance to reduce physical damage by 30%.
- [2A] **Holy Light** (Божественный свет) | type: mag. dmg | cost: 1 | range: 2 | area: Single | cd: 1
  [Mag. damage] Attacks one enemy, dealing 1.4x damage. Applies additional damage to demons. After the battle, heals the allied unit with the least HP. The amount of healing is equal to the caster's INT x2.
- [2A] **DEF Intimidate** (Запугивание ЗАЩ) | type: passive | cost: 2 | range: - | area: - | cd: -
  [Passive] After performing an action, reduces the DEF of all enemies within a radius of 2 tiles by 15%. Lasts 1 turn.
- [2C] **Disdain of the Dragons** (Презрение Дракона) | type: active | cost: 2 | range: on self | area: one target | cd: 2
  [Passive] Joins battle instead of allies within 1 tile, reduces the chance of being critically hit by 30%, and is immune to displacement effects. [Active] Can counterattack ranged attacks within 2 tiles, adds 20% DEF to ATK that cannot be removed. The range of guard range increases to 2 tiles, and if there is a [Rage] effect, it increases by additionall 1 tile. Lasts 3 rounds.
- [2C] **Ice Dragon Breath** (Дыхание ледяного дракона) | type: mag. dmg | cost: 2 | range: 5 | area: Straight line | cd: 5
  [Mag. damage] Attacks all enemies in 3 straight lines, dealing 0.36x AoE damage. Particularly effective against [lancers]. Also reduces enemy mobility by 1 for 2 turns.
- other personal skills (3C / transformed / not slotted):
  - **Blazing Bloodrage** (Пылающая Кровавая Ярость) | type: assist | cost: 1 | range: on self | area: one target | cd: 3
  [Passive] Does not die after receiving fatal damage, but restores HP by 50%. This effect can only be triggered once per battle. [Assist] Used actively, greatly improves one's own offensive and defensive capabilities, lasts for 2 rounds, and gain [Rage]. If there is already an effect of [Rage], when using it, can move another 3 tiles and attack again.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **反擊** | 被動 | cost 1 | cd None | range None | area None
  [被動]替相鄰友軍承受物理攻擊。被攻擊進入戰鬥時，攻擊提升12%。
- **破穹狂龍** | 主動 | cost 3 | cd 2 | range 3格 | area 3格
  [主動]在直線上選擇一個格子，下個回合開始時，獲得[狂怒]效果並進入[龍之狂暴]狀態:“[破穹狂龍]技能替換為[魔焰領域]；造成傷害提升30%，行動結束時自身攜帶的強化效果回合數不會減少”，之後傳送到目標位置上並對周圍3格範圍內敵軍造成一次0.3倍範圍傷害（已擁有[狂怒]時以上效果立即觸發）。使用後，可以再次行動，此次行動的移動力為剩餘移動力。（[龍之狂暴]無法免疫和驅散，與[狂怒]狀態共存）
- **穿甲** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍的戰鬥傷害。戰鬥後，降低敵軍防禦30%，持續2回合。
- **奔雷** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍的戰鬥傷害。戰前獲得[御風]:生命大於50%進入戰鬥時，遭受傷害降低15%。持續2回合。
- **燃魂血怒** | 支援 | cost 1 | cd 3 | range 自身 | area 單體
  [被動]遭受致命傷害不會死亡，之後生命值恢復50%，該效果每場戰鬥最多觸發1次。[支援]主動使用，自身攻防能力大幅提升，持續2回合，並獲得[狂怒]。若使用時已擁有[狂怒]效果，可以額外行動3格，可再次攻擊。
- **龍息** | 物理傷害 | cost 2 | cd 5 | range 自身 | area 2格
  [物理傷害]對自身周圍2格內的所有敵軍造成0.36倍的範圍傷害，並對每個目標施加隨機的弱化效果。戰後獲得[禦風]:生命大於50%進入戰鬥時，遭受傷害降低15%。持續2回合。
- **龍之蔑視** | 主動 | cost 2 | cd 2 | range 自身 | area 單體
  [被動]替相鄰友軍承受所有攻擊，遭受暴擊率降低30%，免疫位移效果。[主動]可以對2格距離的遠端攻擊進行反擊，並將防禦的20%增加到攻擊上，不可驅散；護衛範圍提升為2格，擁有[狂怒]效果時額外提升1格，持續3回合。
- **戰吼** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動攻擊進入戰鬥前，驅散敵軍1個強化效果，並降低敵軍10%的攻擊、防禦，持續1回合。
- **攻擊威嚇** | 被動 | cost 2 | cd None | range None | area None
  [被動]行動結束時，使得周圍2格以內所有敵軍的攻擊、智力降低15%，持續1回合。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Skeleton Warrior, Skeleton Knight, Steelmane Werewolf, Giant Zombie, Jungle chain dancer, Griffin Rider, Lesser Imp, Griffin Knight, Vampire Bat, Gargoyle, Ecliptic Dragon Rider, Lobster, Lobster Behemoth, Dragon Trooper SP
- soldier bonus from hero: HP 40% ATK 30% DEF 30% MDEF 10%
- ZH: 龍裔戰士SP, 鋼鬃狼人, 煉獄魔核, 巨型靈俑, 石像鬼, 黯晶龍騎兵, 吸血蝙蝠

## Bonds
- DEF bond partner:  | ATK bond partner: 
- heart bond lv4 (ZH): 炎獄掌控者：部隊血量低於70%時，進入戰鬥後遭受傷害降低10%。赤曜征服者：主動攻擊進入戰鬥時，部隊遭受傷害降低10%。
- heart bond lv7 (ZH): 炎獄掌控者：主動攻擊血量百分比高於自身的部隊時，進入戰鬥後傷害提升10%。赤曜征服者：與具有“弱化效果”的部隊戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Full Moon, Breeze
- stars PvE/PvP: 6/6
- weapon: Ragnarok, Sigil of Storms, Mimir's War-axe
- armor: Last Rites, Forbidden Defender's Armor, Aeolus' Battle Armor
- helm: Fury of Tyr, Shadow of the Night Owl, Njord's Feathered Crown
- accessory: Cerulean Butterfly Brooch, Bond of Arashi, Blood Pact, Overlord Badge
- soldiers: Steelmane Werewolf, Giant Zombie, Dragon Trooper SP

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 護衛, 免死, 再行動, 傳送, 剋制反轉, 減傷, 範圍物理, 降攻智(周圍), 反擊遠程
- 護衛型坦克：生命、攻擊、防禦都是 S，龍之蔑視替相鄰友軍承受所有攻擊（護衛範圍可到 2～3 格、能反擊 2 格遠程），天賦減傷 30% 且兵種剋制反轉，[狂怒]與燃魂血怒各給一次不死。魔防只有 C，文字上看怕魔法。從文字推的，沒在戰鬥裡驗過
