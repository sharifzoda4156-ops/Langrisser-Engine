# Jayce / Джесс / 杰斯

names: Jayce | Джесс | 杰斯 | 傑斯
rarity: SSR
unit_type: Mage / 法師
factions: Origin of Light / 光之起源, Yeless Legends / 傳說彼端, Mythical Realm / 超凡領域
gender: male
series_part: Т | forge(Ковка): forge | SP: -
forge_weapon_types: staff | forge_armor: cloth
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Hope in a Wandering World** — INT increases by (10,13,16,20)%. At the end of the action, the block on which you stand receives an “Arcane Traces”: ATK and INT of allies within a radius of 2 tiles +10%, MDEF of enemies within a radius of 2 tiles -10%, duration 2 turns. After an attack, you can remove 1 Arcane Traces and teleport to its place. Arcane Scar has higher terrain priority.
- ZH: **旅世的冀望** — 智力提升13%。行動結束時，使自身所處的格子獲得[奧術輝痕]:“該地形擁有‘[指揮]周圍2格範圍內友軍攻擊、智力提升10%；周圍2格範圍內敵軍魔防降低10%’”，持續2回合。攻擊後，可以移除1個友方的[奧術輝痕]並傳送至其上（本回合不會再施加）。（[奧術輝痕]擁有較高的地形覆蓋優先順序）

## Classes (max-level base stats)
-  [mage] HP 3449 ATK 253 INT 575 DEF 235 MDEF 366 SKL 115 | range 2 | move 3 (ходьба)
  - bond lv4: When attacking and entering battle, the damage taken by unit is reduced by 10%. | bond lv7: When forced into battle by range attack, damage dealt increases by 10%.
-  [holy] HP 3614 ATK 305 INT 542 DEF 255 MDEF 366 SKL 115 | range 2 | move 3 (ходьба)
  - bond lv4: When unit has more than 80% HP, the chance to get critical hit is reduced by 10%. | bond lv7: Damage dealt in battle increases by 10% when fighting against units with a debuff.
- ZH 巫師: HP 3449 ATK 253 INT 575 DEF 235 MDEF 366 SKL 115 | move 3 range 2
- ZH 聖者: HP 3614 ATK 305 INT 542 DEF 255 MDEF 366 SKL 115 | move 3 range 2
- ZH 大魔法師 (lower class)
- ZH 聖徒 (lower class)
- ZH 魔術師 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Dark Reaper** (Темный жнец) | type: mag. dmg | cost: 2 | range: 2 | area: Single | cd: 2
  [Mag. damage] Attacks one enemy, dealing 1.3x damage. Ignores 30% of the enemy's MDEF. After the battle, restores HP by 50% of the damage dealt.
- [0 (base)] **Shield Bash** (Удар щитом) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 3
  [Phys. damage] Attacks one enemy, dealing 1x damage. Before entering battle, stuns the enemy for 1 turn.
- [1A] **Snipe** (Меткий выстрел) | type: phys. dmg | cost: 2 | range: 2 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing 1.4x damage, with a bonus in battles against [flyers]. After the battle, has a 50% chance to silence the enemy's active skills for 1 turn. (The effect cannot be removed.)
- [1C] **Parry** (Парирование) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Receives all physical attacks instead of adjacent allied units. When attacked, 7% of your ATK is added to DEF.
- [2A] **Radiant Judgment** (Сияющее суждение) | type: magical damage | cost: 3 | range: 3 | area: one target | cd: 3
  [Passive] For each allied [Arcane Traces] on the battlefield, damage dealt increases by 10% (to a maximum of 30%). [Magic Damage] Attacks one enemy, dealing 1.6x damage. When wearing the Range Soldier, the Soldier will also attack at the same time and deal more damage to all enemy types except "Mages". Before the battle, if the enemy is affected by the effect of reducing MDEF, ignores the effect of the guard. If the enemy is not killed, he will not be able to act in the next turn.
- [2A] **Protect** (Защита) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Physical damage taken is reduced by 5%. When nearby friendly units are physically attacked, enters the battle in their place.
- [2C] **Calamitous Light Vortex** (Губительный световой вихрь) | type: magical damage | cost: 2 | range: 5 | area: 3 | cd: 3
  [Magic Damage] Attacks multiple enemies within range, dealing 0.36x AoE damage and applying a special terrain effect for 1 round at the target location. [Calamitous Light Vortex]: “This area has [Command]: radius 2 cells. If the enemy is inside, magic defense will be reduced by 10%; when leaving the command's range, an additional 1 movement point per cell will be spent; at the end of the action, if an enemy is in the command's area, they will be teleported to the center of [Calamitous Light Vortex]." ([Calamitous Light Vortex] has higher priority for terrain coverage)
- [2C] **Neutralizing Fire** (Нейтрализующий огонь) | type: phys. dmg | cost: 2 | range: 2 | area: Single | cd: 2
  [Physical Damage] Attacks one enemy, dealing 1.25x damage. When this unit is in defensive terrain, deals fixed damage once before the start of battle. (Damage is equal to 1x ATK of the Hero).
- other personal skills (3C / transformed / not slotted):
  - **Arcane Flash** (Чародейская вспышка) | type: active | cost: 1 | range: 5 | area: 1 | cd: 3
  [Active] Use on yourself, defensive terrain, or a friendly [Arcane Traces] to teleport to the target area. After use, it can move 2 additional tiles and attack again. (After using this skill, the number of buff turns will not be reduced)

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **雷擊** | 魔法傷害 | cost 1 | cd 1 | range 2格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.5倍傷害，對「騎兵」有特效。
- **傳送** | 支援 | cost 2 | cd 2 | range 2格 | area 單體
  [支援]主動使用可以使1個友軍傳送到範圍內任意的1個格子。（無法對非玩家部隊使用）
- **淨化** | 魔法傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.5倍傷害，目標為「魔物」時有特效。戰後去除目標身上2個強化效果。
- **奧法閃現** | 主動 | cost 1 | cd 3 | range 5格 | area 1格
  [主動]對自身、防禦地形或友方的[奧術輝痕]使用，傳送至目標空位上，使用後可以額外行動2格，可再次攻擊。（使用此技能後，身上攜帶的強化效果回合數不會減少）
- **天罰** | 魔法傷害 | cost 2 | cd 5 | range 自身 | area 5格
  [魔法傷害]暴擊率提升50%，對自身周圍5格內的所有敵軍造成0.35倍的範圍傷害。對「魔物」有特效。
- **隕石** | 魔法傷害 | cost 2 | cd 5 | range 3格 | area 4格
  [魔法傷害]攻擊範圍內多個敵軍，造成0.36倍的範圍傷害，對「步兵」有特效。並使敵軍下回合行動結束時，受到最大生命值20%的[固定傷害]。
- **魔防威嚇** | 被動 | cost 2 | cd None | range None | area None
  [被動]行動結束時，使得周圍3格以內所有敵軍部隊的"魔防"降低20%，持續1回合。
- **破厄的光渦** | 魔法傷害 | cost 2 | cd 3 | range 5格 | area 3格
  [魔法傷害]攻擊範圍內多個敵軍，造成0.36倍範圍傷害，並在目標位置處施加1回合的特殊地形效果[破厄光渦]:“該地形擁有[指揮]:‘周圍2格範圍內敵軍，魔防降低10%；移動至指揮範圍外時，每格額外消耗1點移動力；行動結束時若處於指揮範圍內，則被傳送至[破厄光渦]中心’”。（[破厄光渦]擁有較高的地形覆蓋優先順序）

## Exclusive equipment
- EN: **Daybreak Breeze** (helm) HP 364, MDEF 65 — HP +10%. At the end of the action, if damage was dealt during the turn, the cooldown of the skill with the lowest remaining cooldown will be reduced by 1. For each allied [Arcane Traces], this unit ignores 5% of the enemy's MDEF (up to 20%).
  - unique/forge skill: After using [Arcane Flash] can act again with the remaining Mobility +2. When 'Arcane Traces' is removed the cooldown of all skills is reduced by -1.
- EN alt: **Daybreak Breeze** (hat) HP 364, MDEF 65 — HP +10%. At the end of the action, if damage was dealt during the turn, the cooldown of the skill with the lowest remaining cooldown will be reduced by 1. For each allied [Arcane Traces], this unit ignores 5% of the enemy's MDEF (up to 20%).
- ZH: **破曉晨風** (頭盔) lv1 {'生命': 21, '魔防': 6} — 晨輝魔術: 生命+2%。行動結束時若本回合造成過傷害，當前冷卻時間最短的技能冷卻時間減少1回合。全場每有1個友軍施加的[奧術輝痕]，部隊無視敵軍5%魔防（最多無視20%）。

## Rune / 鑄紋 skill (ZH)
- **奧法源流** — 

## Soldiers
- EN: Elf, Elf Master, Wild Expedition, Traumaturge, Witch, Wizard, Sorceress, Crystal Warlock, Fairy Spirit Prophet, Inquisitor, Bishop, Fighting Monk, Radiant Preacher
- soldier bonus from hero: HP 20% ATK 35% DEF 15% MDEF 30%
- ZH: 仙靈預言者, 靈宗鬥僧, 魔晶術士, 荒野考察隊, 輝光聖者, 翠翼射手

## Bonds
- DEF bond partner: Isolde | ATK bond partner: Light of Genesis
- this hero is the DEF-bond for: Isolde; ATK-bond for: 
- heart bond lv4 (ZH): 巫師:主動攻擊進入戰鬥時，部隊遭受傷害降低10%。 / 聖者:部隊血量高於80%時，遭受暴擊率降低10%。
- heart bond lv7 (ZH): 巫師:受到遠端攻擊進入戰鬥時，傷害提升10%。 / 聖者:與具有“弱化效果”的部隊戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Breeze
- stars PvE/PvP: 3/4
- weapon: Red Moon, Queen's Scepter, Gift of Eternal Life, Scepter of Divinity
- armor: Nebulous Robe, Tennyo's Robe
- helm: Star crown, Tennyo's Headdress
- accessory: Dimensional Jewel, Twilight Star
- soldiers: Wild Expedition, Fairy Spirit Prophet, Fighting Monk

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 魔法輸出, 地形效果, 指揮(攻智，地形), 把敵人聚到一點, 傳送自身, 再行動, 4星, 養成度低
- 法師輸出兼地形輔助：站過的格子留下[奧術輝痕]（周圍友軍攻智 +10%、敵軍魔防 -10%）；破厄的光渦把範圍內敵人吸到一點。4 星、戰力 5043——還沒練。沒有超絕。名字是白的。從文字推的，沒在戰鬥裡驗過
