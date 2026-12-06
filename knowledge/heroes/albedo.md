# Albedo / Альбедо / 雅兒貝德

names: Albedo | Альбедо | 雅兒貝德
rarity: SSR
unit_type: Infantry / 步兵
factions: Dark Reincarnation / 黑暗輪迴, Langrisser Reincarnation / 夢幻轉生, Time Nexus / 時空樞紐
gender: female
series_part:  | forge(Ковка): - | SP: -
forge_weapon_types: sword, knife | forge_armor: heavy
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Commander of the Guards** — When there is an allied unit within 2 tiles, damage taken is reduced by (10,15,20,25)%. Takes upon itself all attacks aimed at allied units within a radius of 1 ring. Before being forced into battle, replaces ATK by 1.6x DEF and increases damage dealt by (50,55,60,75)%.
- ZH: **護衛之主** — 自身2格範圍有友軍部隊時，遭受傷害降低25%。替自身1圈範圍內的友軍承受所有攻擊。被攻擊進入戰鬥前，用"防禦"的1.6倍來代替"攻擊"，且造成傷害提升75%。

## Classes (max-level base stats)
- Темный рыцарь [demon] HP 5140 ATK 506 INT 265 DEF 419 MDEF 255 SKL 96 | range 1 | move 3 (ходьба)
  - bond lv4: When unit has more than 80% HP, the chance to get critical hit is reduced by 10%. | bond lv7: Damage dealt in battle increases by 10% when fighting against units with a debuff.
- Командир стражей [sword] HP 5140 ATK 479 INT 265 DEF 409 MDEF 255 SKL 96 | range 1 | move 3 (ходьба)
  - bond lv4: When forced into battle, magic damage taken is reduced by 10%. | bond lv7: When forced into battle damage dealt increases by 10%.
- ZH 暗黑騎士: HP 5140 ATK 506 INT 265 DEF 419 MDEF 255 SKL 96 | move 3 range 1
- ZH 護衛之主: HP 5140 ATK 479 INT 265 DEF 409 MDEF 255 SKL 96 | move 3 range 1
- ZH 護衛魔騎: HP 4301 ATK 404 INT 206 DEF 350 MDEF 207 SKL 56 | move 3 range 1
- ZH 黑色護衛: HP 4301 ATK 382 INT 206 DEF 345 MDEF 207 SKL 56 | move 3 range 1
- ZH 地下守護者: HP 4039 ATK 350 INT 188 DEF 326 MDEF 194 SKL 40 | move 3 range 1

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Battle Cry** (Боевой клич) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Before the battle is initiated, removes 1 buff from the enemy and reduces his ATK and DEF by 10%. Lasts 1 turn.
- [0 (base)] **Strike** (Удар) | type: assist | cost: 2 | range: Self | area: Single | cd: 3
  [Assist] Active skill. Increases ATK and INT by 20%. Lasts 1 turn. After casting, you can move another 3 tiles and attack.
- [1A] **DEF Intimidate** (Запугивание ЗАЩ) | type: passive | cost: 2 | range: - | area: - | cd: -
  [Passive] After performing an action, reduces the DEF of all enemies within a radius of 2 tiles by 15%. Lasts 1 turn.
- [1C] **Impure Desire** (Нечестивое желание) | type: physical damage | cost: 2 | range: 1 | area: one target | cd: 4
  [Passive] For every 1 debuff you receive after taking an action, the CD of [Impure Desire] is reduced by 2 turns. [Phys. Damage] Attacks one enemy, dealing 1.4x damage. Before the battle, replaces ATK with 1.6x DEF and dispels max 3 debuffs. For every 1 dispelled debuff, you receive a 10% increase in damage, and after the battle, all dispelled debuffs are transferred to the enemy.
- [2A] **Hermes Trismegistus** (Гермес Трисмегист) | type: active | cost: 3 | range: on self | area: one target | cd: 3
  [Passive] Immune to stun. Restores 20% HP when receiving lethal damage. Activates only 1 time per battle. [Active] Active skill. Takes on all attacks aimed at allied units within a radius of 2 cells, and receives the effect [Trismegistus]: Critical risk is reduced by 30%. When forced into battle, it can activate with a 30% chance. All damage taken by this unit is reduced by 50%. Lasts 3 turns. (The effect of "Trismegistus" cannot be removed, it ignores immunity)
- [2A] **Chain Hook** (Цепной крюк) | type: phys. dmg | cost: 2 | range: 4 | area: 1 | cd: 3
  [Physical Damage] Directly deals 0.25x AoE damage to one enemy on the battlefield and applies the [Displacement] effect: pulls the target towards the hero, reduces their mobility by 2 and makes it unable to guard for 1 turn.
- [2C] **Walls of Jericho** (Стены Иерихона) | type: active | cost: 2 | range: on self | area: one target | cd: 2
  [Active] Active skill. Accepts all attacks from allied units within a radius of 2 cells, increases DEF by 20% and reduces the chance of receiving a critical hit by 20%. Lasts 2 turns.
- [2C] **Holy Light** (Божественный свет) | type: mag. dmg | cost: 1 | range: 2 | area: Single | cd: 1
  [Mag. damage] Attacks one enemy, dealing 1.4x damage. Applies additional damage to demons. After the battle, heals the allied unit with the least HP. The amount of healing is equal to the caster's INT x2.
- other personal skills (3C / transformed / not slotted):
  - **Black Guard Aegis** (Эгида черного стража) | type: passive | cost: 1 | range:  | area:  | cd: 
  [Passive] When forced into battle, deals fixed damage to the enemy once after the battle. (The damage dealt is equal to the hero's DEF x1.5).

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **盾擊** | 物理傷害 | cost 2 | cd 3 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1倍傷害。進戰鬥前，使敵軍“暈眩”1回合。
- **神鎧·赫爾梅斯** | 主動 | cost 3 | cd 3 | range 自身 | area 單體
  [被動]免疫“暈眩”，抵擋一次致命傷害，並且生命值恢復20%。每場戰鬥最多觸發一次。[主動]主動使用，替2格範圍內的所有友軍承受所有攻擊，獲得[神鎧]:“遭受暴擊率降低30%，被攻擊進入戰鬥時30%機率觸發，部隊受到所有傷害降低50%”，持續3回合。（[神鎧]效果無法被免疫和驅散）
- **格擋** | 被動 | cost 1 | cd None | range None | area None
  [被動]被近戰攻擊，進入戰鬥時有30%機率觸發，部隊受到的物理傷害減少30%。
- **耶利哥之牆** | 主動 | cost 2 | cd 2 | range 自身 | area 單體
  [主動]主動使用，替2格範圍內的所有友軍承受所有攻擊，防禦提升20%，遭受暴擊率降低20%，持續2回合。
- **戰吼** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動攻擊進入戰鬥前，驅散敵軍1個強化效果，並降低敵軍10%的攻擊、防禦，持續1回合。
- **黑鳶之盾** | 被動 | cost 1 | cd None | range None | area None
  [被動]被攻擊進入戰鬥，戰後對敵方造成一次[固定傷害]。（傷害數值為英雄防禦的1.5倍）
- **攻擊威嚇** | 被動 | cost 2 | cd None | range None | area None
  [被動]行動結束時，使得周圍2格以內所有敵軍的攻擊、智力降低15%，持續1回合。
- **堅韌** | 被動 | cost 1 | cd None | range None | area None
  [被動]被攻擊進入戰鬥前，自身防禦提升5%，持續1回合。可疊加。
- **漆黑之欲** | 物理傷害 | cost 2 | cd 4 | range 1格 | area 單體
  [被動]自身每擁有1個弱化狀態，在行動結束時，[漆黑之欲]的冷卻時間減少2回合。[物理傷害]攻擊單個敵軍，造成1.4倍傷害。戰鬥前，用"防禦"的1.6倍代替"攻擊"，同時驅散自身最多3個弱化狀態，每驅散1個弱化狀態，則獲得10%的傷害加成，並在戰後將驅散掉的所有異常狀態附加到目標身上。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Orc, Guardian Infantry, Royal Protector, Elite Lancer, Rock Golem, Phalanx, Stone Colossus, Crystal Molder, Horned Dino, Hell Hound, Guardian Cavalry, Giant Zombie, Hell core, Gallant Duelist SP
- soldier bonus from hero: HP 35% ATK 15% DEF 35% MDEF 15%
- ZH: 地獄犬, 水晶塑型者, 王女親衛, 巨型靈俑, 煉獄魔核

## Bonds
- DEF bond partner:  | ATK bond partner: 
- heart bond lv4 (ZH): 護衛之主：受到攻擊進入戰鬥時，遭受魔法傷害降低10%。 / 暗黑騎士：部隊血量高於80%時，遭受暴擊率降低10%。
- heart bond lv7 (ZH): 護衛之主：受到攻擊進入戰鬥時，傷害提升10%。 / 暗黑騎士：與具有“弱化效果”的部隊戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Steel, 2+2 синих [ru]
- stars PvE/PvP: 4/4
- weapon: Oath of Justice
- armor: Aeolus' Battle Armor, Bloodline Magic Armor, Aeneas' Armor
- helm: Fury of Tyr, Aeneas' Helmet
- accessory: Swordsmith's Medal, Divine Boots
- soldiers: Royal Protector, Crystal Molder, Giant Zombie

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 護衛(天賦), 反擊型, 減傷, 不死一次, 固定傷害(反擊), 免疫眩暈, 自解弱化
- 步兵純坦：天賦本身就帶全攻擊護衛（1 圈），防禦 409 是目前讀過最高；被打時用防禦 1.6 倍當攻擊、傷害再 +75%，是「讓人來撞」的反擊坦——合學長講過的「丟一隻夠硬、反擊夠痛的到中間」。沒有超絕。名字是白的（合作角色）。從文字推的，沒在戰鬥裡驗過
