# Seraphine / Серафина / 塞拉菲娜

names: Seraphine | Серафина | 塞拉菲娜
rarity: SSR
unit_type: Infantry / 步兵
factions: Empire's Honor / 帝國之輝, Strategic Masters / 戰略大師, Meteor Strike / 流星直擊
gender: female
series_part: Т | forge(Ковка): forge | SP: -
forge_weapon_types: sword, knife | forge_armor: heavy
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Inexorable Brand** — ATK and crit chance are increased by (10%, 15%, 20%, 25%), and the reduction in melee damage does not affect the unit's attack. Ignores obstructions from enemy units when moving. Does not consume Mobility when passing through any units (both enemies and allies). Applies [Cunning Toxin] to enemies she passed through: “Debuffs received last +1 turn, and the chance of receiving a critical hit is increased by 20%; when this effect is obtained again, the duration is updated and increased to [Death's Erosion] and the additional effects are obtained: If at the end of the action the unit has at least 4 debuffs, dies immediately (in PVE mode it will be replaced with "Deals [fixed damage] equal to 5x atk)"). (Both [Cunning Toxin] and [Death's Erosion] have no immunity and cannot be dispelled, lasts 2 rounds).
- ZH: **絕罰烙印** — 攻擊、暴擊率提升25%，部隊攻擊不受近戰傷害減免影響。移動時無視敵軍單位阻擋，移動經過部隊所處地形時不消耗移動力。對經過的敵軍施加[詭毒]:“獲得的弱化效果持續回合數+1，遭受暴擊率提升20%；再次獲得此效果時刷新持續回合並升級為[死蝕]，獲得額外效果：行動結束時若擁有至少4個弱化效果，立即死亡（非競技模式中替換為‘受到施加者攻擊5倍的無法免疫的[固定傷害]’）”。（[詭毒]與[死蝕]均無法免疫，不可驅散，持續2回合）

## Classes (max-level base stats)
-  [sword] HP 4545 ATK 582 INT 258 DEF 336 MDEF 281 SKL 201 | range 1 | move 3 (ходьба)
  - bond lv4: When forced into battle by an enemy who has a debuff, damage taken during battle is reduced by 10% | bond lv7: When actively attacking and entering battle against an enemy whose HP % is higher than yours, the damage dealt increases by 10% after entering battle
-  [assasin] HP 4218 ATK 552 INT 258 DEF 299 MDEF 261 SKL 327 | range 2 | move 3 (ходьба)
  - bond lv4: Received ranged damaged decreased by 10% | bond lv7: When battling with an enemy who has a debuff, damage dealt during battle is increased by 10%
- ZH 劍士統帥: HP 4545 ATK 582 INT 258 DEF 336 MDEF 281 SKL 201 | move 3 range 1
- ZH 暗楔女統帥: HP 4218 ATK 552 INT 258 DEF 299 MDEF 261 SKL 327 | move 3 range 2
- ZH 劍士 (lower class)
- ZH 詭毒處刑官 (lower class)
- ZH 處決者 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Vicious Corruption** (Порочная порча) | type: physical damage | cost: 2 | range: 4 | area: straight-line | cd: 3
  [Physical Damage] Attacks all enemies in a straight line, dealing 0.3x AoE damage and applies [Cunning Toxin] to enemies, cannot be immune or dispelled. Lasts 2 rounds, and also applies a random strong debuff. After a critical hit with this skill, an additional powerful debuff will be applied to the enemy.
- [0 (base)] **Roar** (Рёв) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing damage equal to 1.3x. Removes 2 enemy buffs before battle. In addition, reduces the enemy's ATK and INT by 20%. Lasts 1 turn.
- [1A] **Desiccate** (Высыхание) | type: mag. dmg | cost: 2 | range: 3 | area: 3 | cd: 3
  [Mag. Damage] Attacks multiple enemy units within range, dealing 0.3x AoE damage. After the battle, there is a 50% chance to silence the enemy's active skills for 2 turns.
- [1C] **Resist** (Отпор) | type: assist | cost: 1 | range: 3 | area: Single | cd: 1
  [Assist] Active skill. The unit's MDA increases by 30%. Immunity: Stun, does not allow you to receive buffs, reduces mobility. Lasts 2 turns.
- [2A] **Wedge Sting** (Жало клинка) | type: physical damage | cost: 3 | range: 2 | area: one target | cd: 3
  [Passive] After an active attack and entering battle, deals 1 time [fixed damage] to other enemies within 1 circle around the target (enemies with [Cunning Toxin] or [Death's Erosion] are not immune), and the damage value is equal to the damage in the current battle x0.2 (up to a maximum of 10 times the size of your own attack). [Physical Damage] Attacks one enemy, dealing 1.5x damage. [Fixed Damage] dealt by the passive effect after an attack is doubled. When wearing a melee soldier, the soldiers will also attack at the same time. If the enemy already has [Cunning Toxin] or [Death's Erosion], the enemy will be [Stunned] before the fight lasts 1 turn. After dealing damage, cast [Deadly Erosion] on a target that cannot be immune or dispelled, lasting 2 turns.
- [2A] **Bloodbath** (Мясорубка) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] If a unit's HP is lower than the enemy's when entering battle, ATK and DEF are increased by 10%.
- [2C] **Earthquake** (Землетрясение) | type: mag. dmg | cost: 2 | range: 3 | area: 4 | cd: 5
  [Mag. damage] Deals 0.4x AoE damage to multiple enemies in a wide radius. Does not affect [flyers]. Also reduces the enemy's ATK, INT and DEF by 20% for 2 turns.
- [2C] **Lightning Strike** (Удар молнии) | type: mag. dmg | cost: 1 | range: 2 | area: Single | cd: 1
  [Mag. damage] Attacks one enemy, dealing 1.5x damage, with a bonus in battles against cavalry.
- other personal skills (3C / transformed / not slotted):
  - **Thorns of Execution** (Шип казни) | type: active | cost: 1 | range: all | area: one target | cd: 3
  [Passive] Can move again after attacking. The number of tiles to move this time is equal to the number of tiles the hero moved before the battle. [Active] Select an enemy and apply [Cunning Toxin], which cannot be immune to and can't be dispelled, lasts 2 rounds. After use, the number of turns of the buff effect on the hero will not be reduced. You can move 3 tiles and attack again.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **斬陽** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍傷害。戰鬥後，恢復傷害數值30%的生命。
- **楔之鋒刺** | 物理傷害 | cost 3 | cd 3 | range 2格 | area 單體
  [被動]主動攻擊進入戰鬥後，對目標周圍1圈範圍內其他敵軍造成1次[固定傷害]（擁有[詭毒]或[死蝕]的敵軍無法免疫），傷害數值為本次戰鬥傷害的0.2倍（最高不超過自身攻擊10倍）。[物理傷害]攻擊單個敵軍，造成1.5倍傷害，攻擊後被動效果造成的[固定傷害]翻倍，攜帶近戰士兵時，士兵也會同時進行攻擊。若敵軍已經擁有[詭毒]或[死蝕]，戰前使敵軍[眩暈]，持續1回合。造成傷害後對目標施加無法免疫和驅散的[死蝕]，持續2回合。
- **處刑之棘** | 主動 | cost 1 | cd 3 | range 全場 | area 單體
  [被動]攻擊後可以獲得再次移動的機會，此次移動的格數為戰鬥前部隊移動過的格數。[主動]選擇1名敵軍，對其施加無法免疫和驅散的[詭毒]，持續2回合。使用後身上攜帶的強化效果回合數不會減少，可以再次行動3格，可再次攻擊。
- **回刺** | 物理傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [物理傷害]無視護衛攻擊單個敵軍，造成1.2倍傷害，暴擊率提升20%。
- **致命** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動攻擊進入戰鬥時，攻擊提升12%。
- **背刺** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動攻擊進入戰鬥時，如果目標部隊生命值100%，則在戰前造成1次[固定傷害]。（傷害數值為英雄攻擊的2倍）
- **一閃** | 物理傷害 | cost 2 | cd 1 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.4倍傷害，暴擊率提升20%。
- **心眼** | 被動 | cost 1 | cd None | range None | area None
  [被動]暴擊率提升15%。進入戰鬥時若發生暴擊，戰後使得敵軍所有被動技能無法生效，持續2回合。
- **凶毒壞蝕** | 物理傷害 | cost 2 | cd 3 | range 4格 | area 直線
  [物理傷害]攻擊1條直線上的所有敵軍，造成0.3倍的範圍傷害，為敵軍施加無法免疫和驅散的[詭毒]，持續2回合，同時施加1個隨機的強力弱化效果。本技能暴擊後，額外對敵軍施加1個強力弱化效果。

## Exclusive equipment
- EN: **Death Blade's Embrace** (body) HP 437, DEF 65 — HP +10%. When passing through enemies, applies 1 debuff to them; when using a skill, applies 1 powerful debuff to enemies that were damaged by the skill (including fixed damage).
  - unique/forge skill: ATK +5%. At the end of the turn, the cooldown of the skill with the longest cooldown is reduced by an amount equal to the number of units the hero has passed through (up to 3) and the hero gains a bonus to mobility (maximum +3). Lasts for 1 turn.
- EN alt: **Death Blade's Embrace** (body) HP 437, DEF 65 — HP +10%. When passing through enemies, applies 1 debuff to them; when using a skill, applies 1 powerful debuff to enemies that were damaged by the skill (including fixed damage).
- ZH: **死刃之擁** (護甲) lv1 {'生命': 25, '防禦': 6} — 致禍毒吻: 生命+2%。對經過的敵軍施加1個隨機弱化效果，主動攻擊造成傷害後（包括[固定傷害]）對敵軍施加1個隨機強力弱化效果。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Elite Infantry, Heavy Infantry, Tusk Guardian, Elite Cavalry, Guardian Cavalry, Flame cavalry, Ballista, Catapult, Deck Gunner, Mist Dancer, Earth Elf Knight, The Faceless, Monk, Duskwing Blade, Masked Maid SP, Royal Protector SP, Avenger of the Deep, Shinobi SP, Demon Hunter SP, Divine Swordsman, Crimson Flame Guardian
- soldier bonus from hero: HP 25% ATK 40% DEF 25% MDEF 10%
- ZH: 假面女僕SP, 影侍SP, 王女親衛SP, 突襲弩騎兵SP, 獠牙衛隊, 烈焰踐行者, 地精騎士, 無面者, 甲板炮手, 暗翎之刺, 翠翼射手, 深海復仇者, 重灌步兵

## Bonds
- DEF bond partner: Patricia | ATK bond partner: Andriole, Гибискус
- heart bond lv4 (ZH): 劍士統帥：受到具有"弱化效果"的部隊攻擊進入戰鬥時，遭受傷害降低10%。暗楔女統帥：遭受範圍傷害降低10%。
- heart bond lv7 (ZH): 劍士統帥：主動攻擊血量百分比高於自身的部隊時，進入戰鬥後傷害提升10%。暗楔女統帥：與具有"弱化效果"的部隊戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Clock, Blazing Sun
- stars PvE/PvP: 2/3
- weapon: Demonslayer, Crystal Stinger
- armor: Tiamat's Blessing, Forbidden Defender's Armor
- helm: Fury of Tyr
- accessory: Wings of Hidden Splendor, Apex Boots
- soldiers: Earth Elf Knight, Tusk Guardian, The Faceless, Deck Gunner

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 物理輸出, 無視阻擋, 標記(詭毒/死蝕), 固定傷害, 眩暈(條件), 再行動, 再移動(打帶跑), 無視護衛(回刺), 不受近戰傷害減免, 弱化
- 步兵物理輸出、下毒的刺客型：攻擊與暴擊率 +25%，穿過敵人就上詭毒，再上一次升級成死蝕——中了死蝕的人身上有 4 個弱化就在行動結束時吃攻擊 5 倍的固定傷害（對玩家是直接死）。跟會灑弱化的隊友（邪神庫魯加、亞德凱摩）搭。沒有超絕。從文字推的，沒在戰鬥裡驗過
