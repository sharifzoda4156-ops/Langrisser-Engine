# Tiana / Тиана / 緹雅娜

names: Tiana | Тиана | 緹雅娜
rarity: SSR
unit_type: Assassin / 刺客
factions: Glory of Light / 光輝軍團, Meteor Strike / 流星直擊, Yeless Legends / 傳說彼端
gender: female
series_part: Мил | forge(Ковка): forge | SP: -
forge_weapon_types: lance, knife | forge_armor: heavy
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Last Protection** — ATK and DEF are increased by (10%, 15%, 20%, 25%), and there is no melee damage penalty. At action end, can target an unsummoned ally to give [Protect], cannot be immunized, and cannot be dispelled. When an ally with [Protect] is within 3 squares, whenever he makes a normal attack or is attacked, Tiana will instead enter the battle and can attack from a distance, all attributes of both units except HP will be increased by (5%, 8%, 11%, 15%); Tiana does not die if it takes lethal damage, instead unit HP will recover to the level before that damage. ([Trigger Cooldown] The effect requires an interval of (4, 3, 2, 2) rounds before it can be activated again; the effect of improving the attributes of command skills and similar command skills cannot operate simultaneously)
- ZH: **最後的守護** — 攻防提升10%，部隊攻擊不受近戰傷害減免影響。行動結束時，指定一名其他非召喚物友軍獲得[守護]，無法免疫，不可驅散。擁有[守護]的友軍在自身3格範圍內時，每當其普通攻擊或遭受攻擊時，代替其進入戰鬥並可以遠端攻擊；雙方除生命外全屬性提升5%；自身遭受致命傷害不會死亡，之後部隊生命值恢復到本次傷害之前的血量。（[觸發冷卻]不屈效果需要間隔4回合才能再次觸發；指揮技能的屬性提升效果與同類指揮技能不能同時生效）

## Classes (max-level base stats)
-  [lance] HP 4752 ATK 531 INT 210 DEF 386 MDEF 211 SKL 90 | range 1 | move 3 (ходьба)
  - bond lv4: When a unit's HP is below 70%, damage taken is reduced by 10% after entering combat. | bond lv7: When attacked in melee, damage increases by 10% after entering combat.
-  [assasin] HP 4111 ATK 564 INT 231 DEF 355 MDEF 289 SKL 105 | range 2 | move 3 (ходьба)
  - bond lv4: When a unit's HP is above 80%, the chance of receiving a critical hit is reduced by 10%. | bond lv7: When attacked with a ranged attack, the damage is increased by 10% after entering combat.
- ZH 皇家衛士: HP 4752 ATK 531 INT 210 DEF 386 MDEF 211 SKL 90 | move 3 range 1
- ZH 影鋒暗將: HP 4111 ATK 564 INT 231 DEF 355 MDEF 289 SKL 105 | move 3 range 2
- ZH 禁衛 (lower class)
- ZH 王國隱侍 (lower class)
- ZH 士官 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Preemptive Blade Strike** (Удар упреждающего клинка) | type: physical damage | cost: 2 | range: all field | area: on straight | cd: 1
  [Physical Damage] Attacks the first enemy in a straight line, dealing 0.3x AoE damage. After using it, gains [Preemptive Blade Strike]: 'When entering battle, the damage dealt by the unit will be increased by 20% and will attack before the enemy, and 20% of the unit's HP will be restored before the battle,' which lasts for 2 rounds.
- [0 (base)] **Gospel** (Проповедь) | type: assist | cost: 2 | range: 3 | area: Single | cd: 2
  [Assist] Active skill. Increases ATK, INT and DEF of one unit by 20% and gives it immunity to debuffs. Lasts 2 turns.
- [1A] **Cold Blood** (Хладнокровие) | type: assist | cost: 2 | range: Self | area: Single | cd: 2
  [Assist] After using, crit and crit damage of unit increases by 15%. Lasts 2 turns. After use, can move another 2 tiles and attack.
- [1C] **Accelerated Aid** (Ускоренная помощь) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] After performing an action, increases the mobility of 1 nearby allied unit by 1 and makes it immune to mobility reduction and curse wounding (healing received is converted into damage). Lasts 1 turn.
- [2A] **Calamity** (Бедствие) | type: phys. dmg | cost: 2 | range: 2 | area: Single | cd: 3
  [Physical Damage] Ignores the guard's effect and directly attacks one target, dealing 1.3x damage. Before the battle, steals a maximum of 2 buffs from the enemy.
- [2A] **Chain Hook** (Цепной крюк) | type: phys. dmg | cost: 2 | range: 4 | area: 1 | cd: 3
  [Physical Damage] Directly deals 0.25x AoE damage to one enemy on the battlefield and applies the [Displacement] effect: pulls the target towards the hero, reduces their mobility by 2 and makes it unable to guard for 1 turn.
- [2C] **Guardian Clash** (Стычка стражи) | type: physical damage | cost: 3 | range: 2 | area: one target | cd: 5
  [Passive] After dealing damage, the enemy will be inflicted with [Solo Striker]. It cannot be invulnerable and cannot be dispelled. Lasts 2 rounds. When fighting an enemy with [Solo Striker], it ignores guards and directly deals damage to the hero. [Physical Damage] Attacks one enemy, dealing 1.8x damage. Gains [Boost] and [Tenacity] before a battle that lasts 2 rounds. Melee soldiers will also attack. If there is a [Protect] ally within 3 blocks, the cooldown time of this skill after combat will be -5, otherwise you can teleport to any position within 3 blocks of a [Protect] ally. ([Trigger); Cooldown] This effect requires 2 rounds to trigger again)
- [2C] **Broken Blade** (Сломанный клинок) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 3
  [Phys. damage] Attacks one enemy, dealing 1.5x damage. After the battle, enemy damage dealt is reduced by 20%. Lasts 2 turns.
- other personal skills (3C / transformed / not slotted):
  - **Escort** (Эскорт) | type: active | cost: 1 | range: on self | area: one target | cd: 3
  [Passive] If there are no allies with [Protect] within a radius of 3 cells, the unit's mobility +2. [Active] Used actively to restore 30% of a unit's HP and gain [Escort]: 'The next time you entering combat with an enemy insted of unit with [Protect], if you have already acted this round, you can act again', which lasts 3 rounds. Cannot be dispelled. Once used, the number of buff rounds will not be reduced. Can move another 3 tiles and attack again.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **穿甲** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍的戰鬥傷害。戰鬥後，降低敵軍防禦30%，持續2回合。
- **親衛** | 主動 | cost 1 | cd 3 | range 自身 | area 單體
  [被動]周圍3格範圍內沒有自身[守護]的友軍時，部隊移動力+2。[主動]主動使用，恢復部隊30%生命，並獲得[親衛]:“下次替[守護]的友軍攻擊進入戰鬥後，如果本回合已經行動過，則可再次行動”，持續3回合，不可驅散。使用後自身攜帶的強化效果回合數不會減少，可以額外行動3格，可再次攻擊。
- **進擊** | 被動 | cost 1 | cd None | range None | area None
  [被動]進入戰鬥時，自身部隊的攻擊提升7%。
- **先制刃襲** | 物理傷害 | cost 2 | cd 1 | range 全場 | area 直線
  [物理傷害]攻擊一條直線上的首個敵軍，造成0.3倍的範圍傷害。使用後自身獲得[先制刃襲]：“進入戰鬥時，部隊造成傷害提升20%且先於敵軍進行攻擊，戰前恢復部隊20%生命”，持續2回合。
- **隱秘** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動進入戰鬥時，暴擊率提升10%，遭受傷害降低20%。

## Exclusive equipment
- EN: **Lone Knight's Resolve** (helm) HP 437, MDEF 59 — HP +10%. When entering battle instead of an ally with [Protect], gains the [Preemptive Blade Strike] effect for 2 turns. When an enemy with the [Solo Striker] effect dies, grants the [Solo Striker] effect to a random enemy within 2 tiles of them.
  - unique/forge skill: When entering combat unit takes 20% less damage. When an ally with [Protect] initiates a normal attack Tiana enters the battle instead. After the battle the cooldown of all that ally's skills is reduced by 1 turn and the number of turns of buffs is not reduced.
- EN alt: **Lone Knight's Resolve** (hat) HP 437, MDEF 59 — HP +10%. When entering battle instead of an ally with [Protect], gains the [Preemptive Blade Strike] effect for 2 turns. When an enemy with the [Solo Striker] effect dies, grants the [Solo Striker] effect to a random enemy within 2 tiles of them.
- ZH: **孤騎決意** (頭盔) lv1 {'生命': 25, '魔防': 5} — 衛王之心: 生命+2%。代替擁有[守護]的友軍進入戰鬥後，獲得[先制刃襲]，持續2回合。擁有[孤軍]的敵軍死亡時，對其周圍2格範圍內的1名友軍施加[孤軍]。

## Rune / 鑄紋 skill (ZH)
- **守望之心** — 進入戰鬥時部隊遭受傷害降低20%；擁有[守護]的友軍主動普通攻擊時，代替其進入戰鬥後戰後使其所有技能冷卻時間減少1回合，身上攜帶的強化效果回合數不會減少。

## Soldiers
- EN: Maid, Masked Maid, Royal Protector, Amazon, Amazon Champion, Hoplite, Dark Elf, Dark Elf Sniper, Wild Expedition, Kunoichi, Mist Dancer, The Faceless, Bolt Ranger SP, Treant Guard SP, Mountain Observer, Elven Cavarly Archer SP, Highland Warrior SP
- soldier bonus from hero: HP 20% ATK 35% DEF 30% MDEF 15%
- ZH: 妖精弓騎兵SP, 旋風遊騎兵SP, 樹人守衛SP, 高地勇士SP, 方陣列兵, 王女親衛, 無面者, 荒野考察隊, 山巒守望者, 假面女僕, 暗精靈射手SP

## Bonds
- DEF bond partner: Zion | ATK bond partner: 
- this hero is the DEF-bond for: Zion; ATK-bond for: 
- heart bond lv4 (ZH): 皇家衛士：部隊血量低於70%時，進入戰鬥後遭受傷害降低10%。影鋒暗將：部隊血量高於80%時，遭受暴擊率降低10%。
- heart bond lv7 (ZH): 皇家衛士：受到近戰攻擊進入戰鬥時，傷害提升10%。影鋒暗將：受到遠端攻擊進入戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Breeze, Full Moon, Blazing Sun
- stars PvE/PvP: 3/4
- weapon: Crystal Stinger, Lurker's Sting
- armor: Monkey King's Vest, Last Rites
- helm: Shadow of the Night Owl, Njord's Feathered Crown
- accessory: Cerulean Butterfly Brooch, The Edge of Memories.
- soldiers: Wild Expedition, Masked Maid, The Faceless, Royal Protector

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 指定護衛(守護一人), 刺客, 不死(4回合一次), 再行動, 先攻(條件), 不受近戰傷害減免, 3星, 養成度低
- 刺客，專門保護一個人：指定一名友軍[守護]，那隻在她 3 格內普攻或被打時由她代替進戰鬥——等於只護一個人的遠距護衛。只有 5 顆技能、3 星、戰力 5455。沒有超絕。從文字推的，沒在戰鬥裡驗過
