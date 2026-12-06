# Andriole / Андриола / 安德里奧

names: Andriole | Андриола | 安德里奧
rarity: SSR
unit_type: Cavalry / 騎兵
factions: Empire's Honor / 帝國之輝, Strategic Masters / 戰略大師, Meteor Strike / 流星直擊
gender: male
series_part: Т | forge(Ковка): forge | SP: -
forge_weapon_types: sword, lance | forge_armor: heavy
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Devotion to the Crown** — When there are no allies within 1 block, ATK and DEF increase (10%, 13%, 16%, 20%). Once per battle, at the end of the action, select an unsummoned ally who will receive the [Oath of Allegiance] and Andriola himself receives the [Command]: “The hero and the one wearing the [Oath of Allegiance] have all their characteristics (except HP) improved by (5%, 8%, 11%, 15%)". When an [Oath of Allegiance] ally kills an enemy or dies, Andriola regains 100% health. If he has already acted this round, he can act again. (Extra Action effect only triggers 1 time per turn) When a [Oath of Allegiance] ally dies, Andriola gains [Animosity]: “Move ignores terrain; when entering battle, attacks before the enemy and ignores 30% of the enemy’s defense.” ([Oath of Allegiance], [Animosity] and team effects cannot be dispelled or immunized. The effect of improving the same team skill attributes cannot be overridden)
- ZH: **侍王決心** — 周圍1格沒有友軍時，攻擊、防禦提升20%。每場戰鬥1次，行動結束時指定一名其他非召喚物友軍獲得[誓忠]且自身獲得[指揮]:“自身與[誓忠]的友軍除生命外全屬性提升15%”。[誓忠]的友軍擊殺敵軍或死亡時，自身部隊恢復100%生命，若本回合已經行動過，則可以再次行動。[誓忠]的友軍死亡時，自身獲得[敵愾]:“移動不受地形限制；進入戰鬥時，部隊先於敵軍進行攻擊且無視敵軍30%防禦”。（[誓忠][敵愾]與指揮效果均無法驅散和免疫，指揮技能的屬性提升效果與同類指揮技能不能同時生效；再行動效果每個回合只能觸發1次）

## Classes (max-level base stats)
-  [cavalry] HP 4242 ATK 616 INT 230 DEF 282 MDEF 246 SKL 115 | range 1 | move 5 (всадник)
  - bond lv4: When attacking and entering battle, the damage taken by unit is reduced by 10%. | bond lv7: When a unit's HP is below 70%, damage dealt in battle increases by 10%
-  [cavalry] HP 4574 ATK 585 INT 230 DEF 293 MDEF 275 SKL 115 | range 1 | move 5 (всадник)
  - bond lv4: AoE damage taken is reduced by 10% | bond lv7: When forced into battle by melee attack, damage dealt increases by 10%.
- ZH 突擊騎士: HP 4242 ATK 616 INT 230 DEF 282 MDEF 246 SKL 115 | move 5 range 1
- ZH 獄淵統帥: HP 4574 ATK 585 INT 230 DEF 293 MDEF 275 SKL 115 | move 5 range 1
- ZH 強襲騎士 (lower class)
- ZH 地火龍騎 (lower class)
- ZH 騎士 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Surprise Attack** (Внезапная атака) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Before initiating a battle, if your SKILL is 2 times more than the enemy's SKILL the next attack will ignore the effect of the enemy's guard. If your SKILL is 3 times more than your opponent's SKILL you can deal direct damage to the hero.
- [0 (base)] **Shield** (Щит) | type: assist | cost: 1 | range: 3 | area: Single | cd: 1
  [Assist] Active skill. Units' DEF is increased by 20%. Immune to the effects of reducing DEF and MDEF and negative healing debuffs. Lasts 2 turns.
- [1A] **Blood-Boiling Charge** (Кипящий кровь заряд) | type: physical damage | cost: 2 | range: 1 | area: one target | cd: 1
  [Physical Damage] Attacks one enemy, dealing 1.5x damage, taking 30% of the hero's current health before battle and dealing [Fixed Damage] of the same value to the enemy.
- [1C] **Discipline** (Дисциплина) | type: mag. dmg | cost: 2 | range: 2 | area: Single | cd: 1
  [Mag Damage] Attacks an enemy unit, dealing 1.5x damage. After the battle, restores HP in the amount of 20% of the damage dealt. If you have melee soldiers, they will also take part in the attack. (Melee damage reduction does not affect this skill)
- [2A] **Demolish** (Разрушение) | type: mag. dmg | cost: 2 | range: 3 | area: 3 | cd: 3
  [Magic Damage] Increases crit by 15%. Deals 0.3x damage to enemies around and dispels 1 buff. Effective against [Demons].
- [2A] **Thousand Arrows** (Тысяча стрел) | type: phys. dmg | cost: 2 | range: 3 | area: 3 | cd: 2
  [Phys. damage] Deals 0.3x AoE damage to all enemies within range. Inflicts additional damage to flyers. Removes 1 buff. After an attack, it gives you a chance to move another 3 cells.
- [2C] **Reversal of Fortune** (Переворот Фортуны) | type: physical damage | cost: 3 | range: 1 | area: one target | cd: 5
  [Passive] At the end of the action, restore 15% of HP to yourself and an ally with [Oath of Loyalty] (healing amount doubles if you have [Hostility]). [Physical Damage] Attacks one enemy, dealing 1.8x damage, dispelling 5 enemy buffs before battle. If there is a [Oath of Loyalty] ally within 3 tiles or there is [Hostility], this attack ignores tanking and the damage will be increased by 20%. Upon successful destruction of an enemy, the cooldown time of this skill is reduced by 5 rounds, and can move 3 cells; otherwise, it may perform an additional action. ([Trigger Cooldown] These two effects have the same trigger cooldown and require 2 rounds before it can be activated again).
- [2C] **Sleep** (Сон) | type: mag. dmg | cost: 2 | range: 2 | area: 1 | cd: 3
  [Mag. damage] Deals 0.25x AoE damage to target, removing 3 buffs from it and blocking its next move. (This effect cannot be removed.)
- other personal skills (3C / transformed / not slotted):
  - **Rectification** (Исправление) | type: active | cost: 1 | range: on self | area: one target | cd: 4
  [Passive] When there is an ally within 3 tiles with [Oath of Loyalty], Andriola will not die from taking lethal damage, but will restore 20% HP (can only trigger once per battle). [Active] Used actively, gains [Immunity] and "Movement ignores blocking by enemy units" for 2 rounds, and can move another 3 tiles and attack again. (After using this skill, the number of buff rounds will not be reduced)

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **突擊** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1倍傷害，並使得敵軍“無法被治療”，持續1回合。攻擊前每移動一格，傷害提升20%。（最多提升60%）
- **逆命侵襲** | 物理傷害 | cost 3 | cd 5 | range 1格 | area 單體
  [被動]行動結束時，為自身及[誓忠]的友軍恢復15%生命（擁有[敵愾]時治療量翻倍）。[物理傷害]攻擊單個敵軍，造成1.8倍傷害，戰前驅散敵軍5個強化效果。若周圍3格範圍內存在自身[誓忠]的友軍或自身擁有[敵愾]時，本次攻擊無視護衛，且造成傷害提升20%。成功消滅敵軍時，該技能冷卻時間減少5回合，可以再次移動3格；反之，可以額外行動1次。（[觸發冷卻]兩種效果共用觸發冷卻，需要間隔2回合才能再次觸發）。
- **氣浪** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動進入戰鬥時，如果部隊生命值大於80%，戰鬥中遭受傷害降低30%。
- **整肅** | 主動 | cost 1 | cd 4 | range 自身 | area 單體
  [被動]周圍3格範圍內存在自身[誓忠]的友軍時，遭受致命傷害不會死亡，並恢復20%生命（每場戰鬥最多觸發1次）。[主動]主動使用，自身獲得[免疫]與“移動無視敵軍單位阻擋”，持續2回合，可以額外行動3格，可再次攻擊。（使用此技能後，身上攜帶的強化效果回合數不會減少）
- **破陣** | 物理傷害 | cost 2 | cd 3 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1倍傷害。並造成[位移]效果:將目標撞開2格，同時使其下回合無法行動。
- **千騎** | 物理傷害 | cost 2 | cd 5 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.7倍傷害。戰後，使對方移動力-2，且無法進行護衛，持續2回合，無法被驅散。
- **投槍** | 物理傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [物理傷害]攻擊單個敵軍，造成0.8倍傷害。攻擊前每移動一格，傷害提升20%（最多提升60%）。戰鬥後，可以獲得再次移動2格的機會。攜帶近戰士兵時，士兵也會同時進行攻擊。（該技能不會受到近戰傷害減免影響）
- **死鬥** | 被動 | cost 1 | cd None | range None | area None
  [被動]進入戰鬥時，部隊攻擊、技巧提升12%，防禦、魔防降低7%。
- **燃血衝鋒** | 物理傷害 | cost 2 | cd 1 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍傷害，戰前扣除自身英雄當前生命的30%，並對敵軍部隊造成同等數值的[固定傷害]。

## Exclusive equipment
- EN: **Glory of the Empire** (body) HP 437, DEF 65 — HP +10%. After activating [Oath of Allegiance], the character additionally receives all factions of the target. When moving through any unit, gains the ability to ignore mobility reduction by 1 . When an ally under the effect of [Oath of Allegiance] initiates an attack but does not kill the enemy, Andriole receives [Hostility] for 2 turns.
  - unique/forge skill: ATK and DEF +5%. If an ally with the [Oath of Allegiance] buff is within 3 tiles, HP is restored after battle equal to 15% of the damage dealt and the cooldown of the skill with the longest cooldown is reduced by 1 turn.
- EN alt: **Glory of the Empire** (body) HP 437, DEF 65 — HP +10%. After activating [Oath of Allegiance], the character additionally receives all factions of the target. When moving through any unit, gains the ability to ignore mobility reduction by 1 . When an ally under the effect of [Oath of Allegiance] initiates an attack but does not kill the enemy, Andriole receives [Hostility] for 2 turns.
- ZH: **帝授的榮勳** (護甲) lv1 {'生命': 25, '防禦': 6} — 陷陣之志: 生命+2%。釋放[誓忠]後，自身額外獲得目標所有陣營，並且移動通過任意單位時，獲得免除1格移動力降低的機會；[誓忠]友軍主動攻擊進入戰鬥未擊殺敵軍時，自身獲得[敵愾]，持續2回合。

## Rune / 鑄紋 skill (ZH)
- **誓忠鋒刃** — 攻擊、防禦+5%；若周圍3格範圍內存在自身[誓忠]的友軍，戰後恢復傷害數值15%的生命，並使本部隊當前冷卻時間最長的技能冷卻時間減少1回合。

## Soldiers
- EN: Guardian Infantry, Tusk Guardian, Elite Cavalry, Horned Dino, Heavy Cavalry, Bone Dino, Royal Cavalry, Flame cavalry, Griffin Rider, Griffin Knight, Angel, Steel Wing Warrior, Ecliptic Dragon Rider, Fang subjugator, Heavensguard SP, Dragoon SP, Jungle Centaur, Black Pegasus Knight, Gargoyle SP, Knight of the Royal Guard
- soldier bonus from hero: HP 40% ATK 40% DEF 10% MDEF 10%
- ZH: 天琴親衛SP, 石像鬼SP, 天使, 鋼翼勇士, 烈焰踐行者, 獠牙衛隊, 皇家騎兵, 黯晶龍騎兵, 獠牙懾服者, 黑天馬騎士, 密林半人馬

## Bonds
- DEF bond partner: Precia | ATK bond partner: 
- this hero is the DEF-bond for: ; ATK-bond for: Seraphine
- heart bond lv4 (ZH): 突擊騎士：主動攻擊進入戰鬥時，部隊遭受傷害降低10%。 / 獄淵統帥：遭受範圍傷害降低10%。
- heart bond lv7 (ZH): 突擊騎士：部隊血量低於70%時，進入戰鬥後傷害提升10%。 / 獄淵統帥：受到近戰攻擊進入戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Breeze, Full Moon
- stars PvE/PvP: 4/4
- weapon: Routing Light, Seal Guardian
- armor: Tiamat's Blessing, Forbidden Defender's Armor
- helm: Fury of Tyr, Aeneas' Helmet
- accessory: Overlord Badge, Slayer's Emblem, Prisoner's Gear
- soldiers: Tusk Guardian, Flame cavalry, Angel, Griffin Knight

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 物理輸出, 綁定搭檔(誓忠), 再行動, 無視護衛(條件), 驅散強化, 不死一次(條件), 固定傷害, 免疫(自身)
- 騎兵物理輸出，綁一個搭檔：開場指定一名友軍[誓忠]，兩人除生命外全屬性 +15%；搭檔殺人時他回滿血並再行動一次。搭檔在 3 格內時 3C 無視護衛、驅散 5 個強化。排隊時要想好他跟誰綁。沒有超絕。從文字推的，沒在戰鬥裡驗過
