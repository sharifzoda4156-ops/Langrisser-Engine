# Nornorin / Норнорин / 諾諾琳

names: Nornorin | Норнорин | 諾諾琳
rarity: SSR
unit_type: Infantry / 步兵
factions: Glory of Light / 光輝軍團, Meteor Strike / 流星直擊, Strategic Masters / 戰略大師
gender: female
series_part: Т | forge(Ковка): - | SP: -
forge_weapon_types: axe, hammer | forge_armor: light
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Tidal Blade** — Damage dealt increases by (15%, 20%, 25%, 30%). At the end of the action, if in water, recover HP to yourself equal to (1, 1.5, 2, 2.5)x of ATK. If this healing exceeds Max HP, it can be converted into a [Shield] that cannot be dispelled. (up to 25% of Max HP) At the end of the action, can select any cell within 5 tiles around to activate [Wavecall]: Pushes enemies and the caster up to 3 tiles away in 3 straight lines for 2 cells, and causes the affected tiles to receive the effect of [High Tide] for 2 rounds: When you and the enemy are on such cells, the current terrain is considered as 'water'. If this skill successfully activates the effect of [Displacement], the number of buff rounds will not be reduced, and can attack again (cannot move). ([Trigger cooldown] requires a 4, 3, 3, 2 turn interval before it can be activated again.)
- ZH: **馭潮之刃** — 造成傷害提升15%，在水中行動結束時恢復1倍攻擊的生命，溢出部分會轉化為[護盾]，不可驅散。（最高不超過最大生命的25%）行動結束時可以選擇周圍5格內任意位置釋放[喚潮]：將3條直線上最遠3格範圍的敵軍及施法者推開2格，並令命中格子獲得2回合特殊效果[滿潮]：自身與敵軍處於[滿潮]上時，當前所在地形視為"水中"。若此技能成功觸發[位移]效果，自身攜帶的強化效果回合數不會減少，可再次攻擊（無法移動）。（[觸發冷卻]需要間隔4回合才可以再次觸發。）

## Classes (max-level base stats)
-  [sword] HP 4786 ATK 588 INT 249 DEF 335 MDEF 281 SKL 158 | range 1 | move 3 (пловец)
  - bond lv4: When attacking an enemy who has a higher % of HP than the unit, the damage received after entering the battle is reduced by 10%. | bond lv7: When in water, physical damage dealt is increased by 10%.
-  [water] HP 4439 ATK 588 INT 226 DEF 358 MDEF 261 SKL 132 | range 1 | move 3 (пловец)
  - bond lv4: When in water, physical damage taken is reduced by 10%. | bond lv7: When attacked by an enemy in melee, the damage dealt increases by 10% after entering combat.
- ZH 海礁統帥: HP 4786 ATK 588 INT 249 DEF 335 MDEF 281 SKL 158 | move 3 range 1
- ZH 馭潮將星: HP 4439 ATK 588 INT 226 DEF 358 MDEF 261 SKL 132 | move 3 range 1
- ZH 礁岸鬥士 (lower class)
- ZH 踏浪鬥士 (lower class)
- ZH 海潮之遺 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Tidesurge Domain** (Область приливной волны) | type: physical damage | cost: 2 | range: on self | area: 2 | cd: 3
  [Physical Damage] Deals 0.36x AoE damage to enemies within 2 tiles around itself, preventing enemies from receiving the 'repeat action' effect that lasts for 2 rounds, and applies special terrain [High Tide] to tiles for 2 rounds.
- [0 (base)] **Sun Slash** (Рассечение солнца) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing damage equal to 1.5x. After the battle, restores HP (30% of damage).
- [1A] **Desiccate** (Высыхание) | type: mag. dmg | cost: 2 | range: 3 | area: 3 | cd: 3
  [Mag. Damage] Attacks multiple enemy units within range, dealing 0.3x AoE damage. After the battle, there is a 50% chance to silence the enemy's active skills for 2 turns.
- [1C] **Tide Cleaver** (Раскалыватель волн) | type: physical damage | cost: 3 | range: 1 | area: one target | cd: 3
  [Passive] Ignores 20% of the enemy's DEF when fighting in 'water', and after dealing damage, the enemy's armor skills are disabled (except for max HP) for 2 rounds. When the target is an NPC, the effect is replaced with '25% DEF Reduction', which lasts for 2 rounds. [Physical Damage] Deals 1.6x physical damage to one enemy and gains [Command] before battle: 'Enemies in 'water' within 3 blocks have all attributes reduced by 10% except HP, and will attack later', lasts for 2 rounds, cannot be dispelled, and deals 0.1x AoE damage to all enemies in a circle around itself. While in 'water', the damage and range of this effect are doubled.
- [2A] **Wind Pressure** (Давление ветра) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] After dealing damage with this unit, deals damage to enemies within a radius of 2 tiles (0.1x hero's ATK). Has a 50% chance to apply a random debuff to each target.
- [2A] **Smoke** (Дым) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] After performing an attack, there is a 30% chance to reduce all damage taken by 30%. The effect lasts 1 turn.
- [2C] **Calamity** (Бедствие) | type: phys. dmg | cost: 2 | range: 2 | area: Single | cd: 3
  [Physical Damage] Ignores the guard's effect and directly attacks one target, dealing 1.3x damage. Before the battle, steals a maximum of 2 buffs from the enemy.
- [2C] **Retribution** (Возмездие) | type: mag. dmg | cost: 2 | range: Self | area: 2 | cd: 3
  [Mag. damage] Deals 0.3x AoE damage to all enemies within 2 tiles and removes 2 buffs
- other personal skills (3C / transformed / not slotted):
  - **Tidal Mastery** (Приливное мастерство) | type: active | cost: 1 | range: on self | area: one target | cd: 4
  [Active] Actively used, and gains 'When passing through 'water', 'swamp' and terrain with the friendly effect of [High tide], can gain 2 tiles to avoid mobility reduction' which lasts for 2 rounds. Can move another 2 tiles and attack again. (After using this skill, [Wavecall] cannot be released at the end of the action, and the number of buff rounds will not be reduced).

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **氣刃** | 物理傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍傷害。攜帶近戰士兵時，士兵也會同時進行攻擊。（該技能不會受到近戰傷害減免影響）

## Exclusive equipment
- EN: **Echo of the Tide** (helm) HP 437, MDEF 59 — HP +10%. If an active skill was used this turn, casts [High Tide] on tiles within 1 ring. If the character is in water or has [Shield], damage taken is reduced by 10%; if both conditions are met, damage taken is reduced by 20%.
- EN alt: **Echo of the Tide** (hat) HP 437, MDEF 59 — HP +10%. If an active skill was used this turn, casts [High Tide] on tiles within 1 ring. If the character is in water or has [Shield], damage taken is reduced by 10%; if both conditions are met, damage taken is reduced by 20%.
- ZH: **浪潮迴響** (頭盔) lv1 {'生命': 25, '魔防': 5} — 潮汐庇佑: 生命+2%。行動結束時若本回合使用過主動技能，對周圍1圈範圍內所有格子施加2回合的特殊效果[滿潮]。自身處於水中或擁有[護盾]時部隊遭受傷害降低10%；同時滿足時遭受傷害降低20%。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Elite Infantry, Guardian Infantry, Royal Protector, Elite Lancer, Amazon, Amazon Champion, Phalanx, Tide caller, Merman Lord, Tide Master, Glacial Elemental, Envoy of the Islands, Touch of the Underworld, Ocean Priest SP, Gallant Duelist SP, Dark Guard SP, Tidal Elf SP, Ashen Defender
- soldier bonus from hero: HP 30% ATK 35% DEF 25% MDEF 15%
- ZH: 暗黑衛隊SP, 潮汐精靈SP, 王女親衛, 冰川元素, 群島特使, 喚潮者, 幽冥之觸

## Bonds
- DEF bond partner: Precia | ATK bond partner: 
- heart bond lv4 (ZH): 海礁統帥:被血量百分比高於自身的部隊攻擊時，進入戰鬥後遭受傷害降低10%。馭潮將星:在水中時，遭受物理傷害降低10%。
- heart bond lv7 (ZH): 海礁統帥:在水中時，物理傷害提升10%。馭潮將星:受到近戰攻擊進入戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Full Moon, Breeze
- stars PvE/PvP: 3/3
- weapon: Balanced Blade, Scarlet Reaper, Ragnarok, Seal Guardian
- armor: Tiamat's Blessing, Forbidden Defender's Armor, Last Rites, Arcane Battlegarb
- helm: Fury of Tyr, Njord's Feathered Crown, Shadow of the Night Owl
- accessory: Apex Boots, Wings of Hidden Splendor, Spirit Boots
- soldiers: Tide caller, Envoy of the Islands

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 物理輸出, 位移(推開), 把地形變水中, 再攻擊(條件), 3星, 養成度低
- 步兵物理輸出，把敵人推開並把地形變水。只有 1 顆技能、3 星、戰力 4190——還沒練。沒有超絕。從文字推的，沒在戰鬥裡驗過
