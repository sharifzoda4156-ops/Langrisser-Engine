# Elisse / Элисса / 伊莉絲

names: Elisse | Элисса | 伊莉絲
rarity: SSR
unit_type: Cavalry / 騎兵
factions: Meteor Strike / 流星直擊, Yeless Legends / 傳說彼端, Mythical Realm / 超凡領域
gender: female
series_part: М3 | forge(Ковка): forge | SP: -
forge_weapon_types: sword, lance | forge_armor: heavy
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Defender of the Night** — Mobility does not depend on terrain. DEF increases by (5,10,15,20)%. ATK increases by (2,3,4,5)% for moving every 1 block before battle (up to (8,12,16,20)%). Starts with (1,1,2,2) [Protection Key]. Once the action is completed, they can be used to place the [Protection Key] at the target location. After Elissa takes an action, if she is on an allied [Key of Protection], the terrain effect of [Key of Protection] is removed and she can move 4 additional blocks and attack again (this effect can only trigger once per turn, and any buffs casters do not lose their turn counter). [Key of Protection] lasts 2 turns and can only be reused after removal. Allied [Key of Protection] cannot be placed within 3 blocks of each other. When [Key of Defense] is placed on defensive terrain, it maintains higher terrain coverage priority.
- ZH: **寧夜守護者** — 移動不受地形限制。防禦提升5%。每移動1格，攻擊提升2%（最高8%）。初始擁有1把[守護之鑰]。行動結束時，可以選擇將其消耗，並在目標位置施加[守護之鑰]:“伊莉絲行動結束時，若處於友軍施加的[守護之鑰]上，則移除該[守護之鑰]，並可以額外行動4格，可再次攻擊（再行動效果每個回合只能觸發1次，觸發時自身攜帶的強化效果回合數不會減少）。”[守護之鑰]持續2回合，被移除後才可再次施加，3格範圍內最多同時存在1把友軍施加的[守護之鑰]；當[守護之鑰]處於防禦地形上時，將擁有較高的地形覆蓋優先順序。

## Classes (max-level base stats)
- Клятва Вечной Ночи [cavalry] HP 4512 ATK 605 INT 278 DEF 295 MDEF 255 SKL 135 | range 1 | move 5 (всадник)
  - bond lv4: At the beginning of the battle, the damage taken by the unit is reduced by 10%. | bond lv7: When forced into battle by melee attack, damage dealt increases by 10%.
- Ключ от Священного Портала [holy] HP 4824 ATK 574 INT 278 DEF 318 MDEF 278 SKL 121 | range 1 | move 5 (всадник)
  - bond lv4: When a unit's HP is below 70%, damage taken is reduced by 10% when entering combat. | bond lv7: When actively attacking enemy that has a higher % of HP than you, damage dealt increases by 10% after entering the battle.
- ZH 永夜之誓: HP 4512 ATK 605 INT 278 DEF 295 MDEF 255 SKL 135 | move 5 range 1
- ZH 聖扉之鑰: HP 4824 ATK 574 INT 278 DEF 318 MDEF 275 SKL 121 | move 5 range 1
- ZH 守夜人 (lower class)
- ZH 彼端異客 (lower class)
- ZH 夜騎士 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Surprise Attack** (Внезапная атака) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Before initiating a battle, if your SKILL is 2 times more than the enemy's SKILL the next attack will ignore the effect of the enemy's guard. If your SKILL is 3 times more than your opponent's SKILL you can deal direct damage to the hero.
- [0 (base)] **ATK Support (L)** (Поддержка АТК (Б)) | type: passive | cost: 2 | range: - | area: - | cd: -
  [Passive] After the action ends, increases the damage dealt to 2 friendly units within a 2 cell radius by 15%. Immunity to ATK and INT reduction, deactivates active skills. Lasts 1 turn.
- [1A] **Discipline** (Дисциплина) | type: mag. dmg | cost: 2 | range: 2 | area: Single | cd: 1
  [Mag Damage] Attacks an enemy unit, dealing 1.5x damage. After the battle, restores HP in the amount of 20% of the damage dealt. If you have melee soldiers, they will also take part in the attack. (Melee damage reduction does not affect this skill)
- [1C] **MDEF Break** (Прорыв МЗАЩ) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Before battle, there is a 50% chance to reduce the enemy's MDEF by 25%. Lasts 1 turn.
- [2A] **Guardian of the Night** (Непревзойденный блеск) | type: physical damage | cost: 3 | range: 2 | area: one target | cd: 4
  [Passive] When the effect of the talent “Repeat Action” is triggered, it restores 30% of the unit’s health and receives “deals +20% damage” for 1 turn. [Physical Damage] Attacks one enemy in a straight line, dealing 1.6x damage. This attack ignores 30% of the enemy's DEF. When there are melee soldiers, they will also attack. After the battle, causes a [displacement] effect: pushes the enemy back by 2 tiles and reduces mobility by 2 for 1 turn. Cannot be dispelled. If an enemy is pushed towards another unit or inaccessible area, he is stunned for 1 turn. Cannot be dispelled. After the attack, can move another 2 tiles in a straight line and receives “receives 20% damage reduction” for 1 turn.
- [2A] **Thousand Arrows** (Тысяча стрел) | type: phys. dmg | cost: 2 | range: 3 | area: 3 | cd: 2
  [Phys. damage] Deals 0.3x AoE damage to all enemies within range. Inflicts additional damage to flyers. Removes 1 buff. After an attack, it gives you a chance to move another 3 cells.
- [2C] **Night Baptism** (Ночное наказание) | type: physical damage | cost: 2 | range: on self | area: 2 | cd: 3
  [Physical Damage] Deals 0.36x AoE damage in a radius of 2 tiles and applies "DEF reduced by 20%" and "MDEF reduced by 30%" for 2 turns.
- [2C] **MDEF Intimidate** (Запугивание МЗАЩ) | type: passive | cost: 2 | range: - | area: - | cd: -
  [Passive] After performing an action, reduces the MDEF of all enemies within a radius of 3 tiles by 20%. Lasts 1 turn.
- other personal skills (3C / transformed / not slotted):
  - **Night Baptism** (Очищение ночи) | type: active | cost: 1 | range: on self | area: 1 ring | cd: 3
  [Active] Active skill. Steals 1 random buff from all enemies within 1 ring. If an allied [Guardian Key] is within the range of this skill, absorbs it and activates the effect of the "Repeat Action" talent.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **猛撞** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.4倍傷害，並造成[位移]效果:將目標撞開2格，同時使"防禦"降低20%，且無法進行護衛，持續2回合。
- **屏耀無前** | 物理傷害 | cost 3 | cd 4 | range 2格 | area 單體
  [被動]觸發天賦再行動效果時，恢復自身部隊30%生命，並獲得“造成傷害提升20%”，持續1回合。[物理傷害]攻擊直線上單個敵軍，造成1.6倍戰鬥傷害，本次戰鬥無視敵軍30%防禦，攜帶近戰士兵時，士兵也會同時進行攻擊。戰後造成[位移]效果：將敵軍擊退2格，並使敵軍移動力-2，持續1回合，不可驅散；若擊退路徑上有其他部隊或者無法進入的地形時，則同時使敵軍下回合無法行動，不可驅散。攻擊後，可以沿直線再次移動2格，並獲得“遭受傷害降低20%”，持續1回合。
- **氣浪** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動進入戰鬥時，如果部隊生命值大於80%，戰鬥中遭受傷害降低30%。
- **破甲** | 被動 | cost 1 | cd None | range None | area None
  [被動]進入戰鬥前，50%的機率使得敵軍的防禦降低20%，持續1回合。
- **防禦威嚇** | 被動 | cost 2 | cd None | range None | area None
  [被動]行動結束時，使得周圍2格以內所有敵軍的防禦降低15%，持續1回合。
- **謐夜洗禮** | 主動 | cost 1 | cd 3 | range 自身 | area 1圈
  [主動]主動使用，偷取自身周圍1圈所有敵軍1個隨機強化效果。若該技能範圍內存在友軍施加的[守護之鑰]，同時移除該地形特效並觸發天賦再行動效果。
- **投槍** | 物理傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [物理傷害]攻擊單個敵軍，造成0.8倍傷害。攻擊前每移動一格，傷害提升20%（最多提升60%）。戰鬥後，可以獲得再次移動2格的機會。攜帶近戰士兵時，士兵也會同時進行攻擊。（該技能不會受到近戰傷害減免影響）
- **破夜之罰** | 物理傷害 | cost 2 | cd 3 | range 自身 | area 2格
  [物理傷害]對自身周圍2格範圍內所有敵軍造成0.36倍範圍傷害，並施加“防禦降低20%”“魔防降低30%”，持續2回合。若敵軍處於友軍施加的[守護之鑰]上，則對其造成的傷害提升20%。
- **千騎** | 物理傷害 | cost 2 | cd 5 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.7倍傷害。戰後，使對方移動力-2，且無法進行護衛，持續2回合，無法被驅散。

## Exclusive equipment
- EN: **Key if the Eternal Night** (акс) ATK 6, DEF 4 — ATK +8%. If there is a [Guardian Key] within 3 blocks, the damage dealt is increased by 20%. When actively attacking and entering battle, if the enemy is on the [Guardian Key], he will be stunned before the battle.
  - unique/forge skill: When Elisse absorbs [Protection Key] the cooldown of the damage skill with the longest cooldown is reduced by 3. After using [Guardian of the Night] (3C), at the end of the turn the absorption range of [Protection Key] becomes 1 ring.
- EN alt: **Key of the Eternal Night** (accessoir) ATK 75, DEF 43 — ATK +8%. If there is a [Guardian Key] within 3 blocks, the damage dealt is increased by 20%. When actively attacking and entering battle, if the enemy is on the [Guardian Key], he will be stunned before the battle.
- ZH: **永夜之鑰** (飾品) lv1 {'攻擊': 6, '防禦': 4} — 靜謐守望: 攻擊+1.5%。若自身周圍3格範圍內存在友軍施加的[守護之鑰]，部隊造成傷害提升20%。主動攻擊進入戰鬥，若敵軍處於友軍施加的[守護之鑰]上，戰前使敵軍“暈眩”1回合。

## Rune / 鑄紋 skill (ZH)
- **守望之扉** — 

## Soldiers
- EN: Elite Cavalry, Paladin, Templar Knight, Guardian Cavalry, Heavensguard, Unicorn, Griffin Rider, Griffin Knight, Angel, Mechanical Dragon Knight, Starprisma Pegasus, Monk, Exorcist, Zealot SP, Heavy Cavalry SP, Knight of the Royal Guard
- soldier bonus from hero: HP 25% ATK 35% DEF 25% MDEF 15%
- ZH: 狂熱者SP, 獨角獸, 天琴親衛, 機械龍騎士, 天使, 星虹天馬, 天琴親衛SP

## Bonds
- DEF bond partner: Adankelmo | ATK bond partner: Tourmilque
- this hero is the DEF-bond for: Celice, Ymir; ATK-bond for: 
- heart bond lv4 (ZH): 永夜之誓：主動攻擊進入戰鬥時，部隊遭受傷害降低10%。 / 聖扉之鑰：部隊血量低於70%時，戰鬥中遭受傷害降低10%。
- heart bond lv7 (ZH): 永夜之誓：受到近戰攻擊進入戰鬥時，傷害提升10%。 / 聖扉之鑰：主動攻擊血量百分比高於自身的部隊時，進入戰鬥後傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Full Moon, Rough Sea
- stars PvE/PvP: 4/3
- weapon: Mjolnir, Seal Guardian
- armor: Forbidden Defender's Armor, Tiamat's Blessing
- helm: Fury of Tyr, Tennyo's Headdress, Electric Headwear, Vampire's Mask
- accessory: Judge Talisman, Overlord Badge, The Edge of Memories.
- soldiers: Unicorn, Griffin Knight, Angel, Mechanical Dragon Knight

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 物理輸出, 再行動(回到鑰匙上), 地形效果, 位移(擊退), 無法行動(撞牆時), 偷強化, 減防減魔防, 3星, 養成度低
- 騎兵物理輸出：在地上放一把[守護之鑰]，下回合走回鑰匙上就能再行動 4 格。3 星、戰力 5055。沒有超絕。名字是白的。從文字推的，沒在戰鬥裡驗過
