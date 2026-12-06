# Clotaire / Клотэр / 克洛泰爾

names: Clotaire | Клотэр | 克洛泰爾
rarity: SSR
unit_type: Mage / 法師
factions: Empire's Honor / 帝國之輝, Strategic Masters / 戰略大師
gender: male
series_part: М2 | forge(Ковка): forge | SP: -
forge_weapon_types: sword | forge_armor: heavy
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Shattered Flame** — Add (10,13,16,20)% of your INT to ATK. After dealing damage to an enemy unit, inflicts "Shattered Flame": When receiving damage from Clotaire, DEF and MDEF are reduced by (10,13,16,20)%, the chance of receiving a critical hit increases by (10,13 ,16,20)%, and it is also impossible to activate the effect that blocks lethal damage, lasts 2 turns. (The "Unable to Block Lethal Damage" effect only works in PvP mode.)
- ZH: **破滅的炎紋** — 智力的20%會額外附加到攻擊上。對敵方部隊造成傷害後，施加“破滅的炎紋”:受到來自克洛泰爾的傷害時，防禦和魔防降低20%，受到暴擊率提升20%；並且無法觸發[抵擋致命傷害]的效果，持續2回合。（無法觸發[抵擋致命傷害]的效果只在競技模式中生效）

## Classes (max-level base stats)
- Командир адского клинка [sword] HP 4281 ATK 525 INT 485 DEF 332 MDEF 301 SKL 113 | range 1 | move 3 (ходьба)
  - bond lv4: When attacking and entering battle, the damage taken by unit is reduced by 10%. | bond lv7: When forced into battle damage dealt increases by 10%.
- Командир Испепеляющий кристаллов [mage] HP 3654 ATK 495 INT 515 DEF 306 MDEF 312 SKL 113 | range 1 | move 3 (ходьба)
  - bond lv4: When a unit's HP is below 70%, damage taken is reduced by 10% when entering combat. | bond lv7: When actively attacking and entering battle, damage dealt increases by 10%.
- ZH 炎劍統帥: HP 4281 ATK 525 INT 485 DEF 332 MDEF 301 SKL 113 | move 3 range 1
- ZH 炎晶魔導師: HP 3654 ATK 495 INT 515 DEF 306 MDEF 312 SKL 113 | move 3 range 1
- ZH 炎劍使: HP 3525 ATK 424 INT 393 DEF 270 MDEF 250 SKL 65 | move 3 range 1
- ZH 炎晶使徒: HP 3034 ATK 401 INT 416 DEF 249 MDEF 257 SKL 65 | move 3 range 1
- ZH 火焰使: HP 3286 ATK 391 INT 363 DEF 251 MDEF 237 SKL 49 | move 3 range 1

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Immolation** (Испепеление) | type: assist | cost: 1 | range: on self | area: one target | cd: 4
  [Assist] Places Immolation this unit: After actively dealing damage, deals additional fixed damage 1 time in the amount of (INT+ATK) Clother x1. Lasts 4 turns. Allows you to move 2 extra tiles and perform a repeat action. (After using this skill and after performing an action, the number of turns for applied buffs is retained.)
- [0 (base)] **Mind Bore** (Пытливый ум) | type: mag. dmg | cost: 2 | range: 3 | area: 3 | cd: 3
  [Mag. damage] Attacks multiple enemies within range, dealing 0.3x AoE damage. Received magic damage increases by 20%. Lasts 2 turns.
- [1A] **Incinerating Slash** (Испепеляющее рассечение) | type: physical damage | cost: 2 | range: 5 | area: line | cd: 3
  [Phys. damage] Attacks all enemies in 1 line, dealing 0.3x AoE damage and dealing additional damage to infantry. Inflicts "Inflame" on enemies: At the end of your next turn, receives fixed damage equal to (ATK+INT) Clotaire x1. Lasts 2 turns. (Cannot be removed.)
- [1C] **Pyromancy** (Пиромантия) | type: magical damage | cost: 2 | range: 2 | area: one target | cd: 1
  [Mag. Damage] Attacks one enemy, dealing 1.5x damage. Applies additional damage to infantry. When you have melee soldiers, they also take part in the attack. (Melee damage reduction does not affect this skill)
- [2A] **Burning Illusion** (Пылающая иллюзия) | type: active | cost: 3 | range:  | area:  | cd: 
  [Passive] If the attack damages at least 2 enemies, gains the Command effect after the attack: When allied units within 3 tiles are attacked by enemies with the [Shattered Flame] effect, their range is increased by 1. Lasts 2 turns. [Active] Can decide to use 1 type of skill. Flarefire - Ruin: [Phys. Damage] Attacks one enemy, dealing 1.8x damage. Removes 5 enemy buffs before battle. If the target is affected by [Shattered Flame], this attack ignores the Guardian's effect. Also, the CD of "Burning Illusion" becomes equal to 4 turns. Flarefire - Demise: [Mag. damage] Attacks all enemies in 3 lanes, dealing 0.36x AoE damage and dealing extra damage to infantry. Causes the enemy to take 20% more fixed damage and applies the effect [Inflame]: At the end of your next turn, receives fixed damage equal to (ATK+INT) Clotaire x1. Lasts 2 turns. Also, the CD of "Burning Illusion" becomes equal to 4 turns. (All Flarefire - Demise effects cannot be dispelled)
- [2A] **Ram** (Таран) | type: phys. dmg | cost: 1 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing 1.2x damage. Inflicts [Displacement] effect: Pushes the target 2 tiles back, reducing its mobility by 2. Cannot be guarded by a guard. Lasts 1 turn.
- [2C] **Sweep** (Зачистка) | type: phys. dmg | cost: 2 | range: 3 | area: Straight line | cd: 2
  [Physical Damage] Attacks all enemies in 3 straight lines, dealing 0.25x AoE damage and causing [Displacement]: knocks back all targets of 2 blocks.
- [2C] **Snipe** (Меткий выстрел) | type: phys. dmg | cost: 2 | range: 2 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing 1.4x damage, with a bonus in battles against [flyers]. After the battle, has a 50% chance to silence the enemy's active skills for 1 turn. (The effect cannot be removed.)
- other personal skills (3C / transformed / not slotted):
  - **Immolation Crystallization** (Испепеляющая кристаллизация) | type: assist | cost: 1 | range: on self | area: one target | cd: 4
  [Assist] Adds 15% ATK to INT. Lasts 4 turns. Allows you to move 2 extra tiles and perform a repeat action. (After using this skill and after performing an action, the number of turns for applied buffs is retained.)

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **炎火術** | 魔法傷害 | cost 2 | cd 1 | range 2格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.5倍傷害，對「步兵」有特效。攜帶近戰士兵時，士兵也會同時進行攻擊。（該技能不會受到近戰傷害減免影響）
- **炎殺幻境** | 主動 | cost 3 | cd None | range None | area None
  [被動]若一次攻擊對2名及以上敵軍造成傷害，則在攻擊後獲得[指揮]效果:“周圍3格範圍內的所有友軍，受到來自擁有[破滅的炎紋]效果的敵軍攻擊進入戰鬥時部隊射程+1”，持續2回合。[主動]可以選擇釋放1種技能:炎弒·滅:“[物理傷害]攻擊單個敵軍，造成1.8倍傷害，戰前驅散敵軍5個強化狀態。如果目標擁有[破滅的炎紋]則此次攻擊無法被護衛。並使炎殺幻境的冷卻時間變為4回合。”炎弒·凜:“[魔法傷害]攻擊3條直線上的所有敵軍，造成0.36倍的範圍傷害，對「步兵」有特效，並使得敵軍“遭受固定傷害”提升20%，和[炎灼]效果:“下回合行動結束時，受到克洛泰爾"攻擊"+"智力"1倍的[固定傷害]，持續2回合。並使炎殺幻境的冷卻時間變為4回合。（炎弒·凜施加的所有效果無法被驅散）”
- **破魔** | 被動 | cost 1 | cd None | range None | area None
  [被動]進入戰鬥前，50%的機率使得敵軍的魔防降低25%，持續1回合。
- **炎炎** | 支援 | cost 1 | cd 4 | range 自身 | area 單體
  [支援]使得部隊獲得“炎炎”:主動攻擊造成傷害後，額外造成1次[固定傷害]，傷害值為克洛泰爾"智力"+"攻擊"的1倍，持續4回合。使用後可以額外行動2格，可再次攻擊。（使用此技能後，在行動結束時身上攜帶的強化狀態回合數不會減少）
- **炎殺斬** | 物理傷害 | cost 2 | cd 3 | range 5格 | area 直線
  [物理傷害]攻擊1條直線上的所有敵軍，造成0.3倍的範圍傷害，對「步兵」有特效，並使敵軍獲得[炎灼]:“下回合行動結束時，受到克洛泰爾"攻擊"+"智力"1倍的[固定傷害]，持續2回合。（無法被驅散）
- **劍舞** | 物理傷害 | cost 2 | cd 2 | range 自身 | area 1圈
  [物理傷害]對自身周圍1圈的所有敵軍造成0.36倍範圍傷害，並使得敵軍“無法被治療”，持續1回合。
- **炎晶術** | 支援 | cost 1 | cd 4 | range 自身 | area 單體
  [支援]將"攻擊"的15%增加到"智力"上，持續4回合。使用後可以額外行動2格，可再次攻擊。（使用此技能後，在行動結束時身上攜帶的強化狀態回合數不會減少）
- **灼熱空間** | 魔法傷害 | cost 2 | cd 5 | range 自身 | area 3圈
  [魔法傷害]對自身周圍3圈內的所有敵軍造成0.33倍的範圍傷害。對「步兵」有特效。並使敵軍[灼燒]:“下回合行動結束時，受到施法者智力2倍的[固定傷害]”，持續2回合。
- **隕石** | 魔法傷害 | cost 2 | cd 5 | range 3格 | area 4格
  [魔法傷害]攻擊範圍內多個敵軍，造成0.36倍的範圍傷害，對「步兵」有特效。並使敵軍下回合行動結束時，受到最大生命值20%的[固定傷害]。

## Exclusive equipment
- EN: **Eternal oath of the flame** (helm) HP 21, MDEF 6 — HP +10%, When any enemy has [Destroyed Flame Pattern], allies within 2 blocks around it: "ATK, INT increased by 10%". After causing skill damage to the enemy, get "25% increase in next skill damage".
  - unique/forge skill: INT and ATK +5%. On death, deals a fixed damage equal to (ATK+INT) * 0.7 to enemies under the influence of the [Shattered Flame] debuff and refreshes its duration.
- EN alt: **Eternal oath of the flame** (hat) HP 364, MDEF 65 — Life +10%, When any enemy has [Destroyed Flame Pattern], allies within 2 blocks around it: 'Attack, Intelligence' increased by 10%. After causing skill damage to the enemy, get '25% increase in next skill damage'.
- ZH: **煌焰永誓** (頭盔) lv1 {'生命': 21, '魔防': 6} — 燎燃之心: 生命+2%。任意敵軍擁有[破滅的炎紋]時，自身周圍2格以內友軍“攻擊、智力”提升10%。對敵軍造成技能傷害後，獲得“下次技能傷害提升25%”。

## Rune / 鑄紋 skill (ZH)
- **不熄燎炎** — 

## Soldiers
- EN: Heavy Infantry, Berserker, Guardian Infantry, Dark Guard, Sand Sea Mercenary, Warrior, Elite Infantry, Vanguard Lancer, Elite Lancer, Monk, Exorcist, Zealot, Cyborg Vessel SP, Wild Gladiator, Ashen Defender
- soldier bonus from hero: HP 15% ATK 35% DEF 35% MDEF 15%
- ZH: 素體改造人SP, 狂戰士, 狂熱者, 暗黑衛隊, 沙海傭兵, 荒蠻角鬥士, 重灌步兵

## Bonds
- DEF bond partner: Rozenciel | ATK bond partner: Rozenciel
- this hero is the DEF-bond for: ; ATK-bond for: Rozenciel
- heart bond lv4 (ZH): 炎劍統帥：主動攻擊進入戰鬥時，部隊遭受傷害降低10%。 / 炎晶魔導師：部隊血量低於70%時，進入戰鬥後遭受傷害降低10%。
- heart bond lv7 (ZH): 炎劍統帥：受到攻擊進入戰鬥時，傷害提升10%。 / 炎晶魔導師：主動攻擊進入戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Full Moon
- stars PvE/PvP: 2/4
- weapon: Red Moon, Balanced Blade
- armor: Forbidden Defender's Armor
- helm: Fury of Tyr
- accessory: Twilight Star
- soldiers: Sand Sea Mercenary

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 物魔雙修, 固定傷害, 特效(步兵), 再行動, 無視護衛(條件), 驅散強化, 減防減魔防, 直線範圍傷害
- 法師的物魔雙修輸出（攻擊 A、智力 S，天賦再把智力 20% 加到攻擊）：被他打過的人對他防禦魔防 -20%；固定傷害吃「攻擊＋智力」。整套技能都對步兵有特效。炎炎、炎晶術兩顆都是放完再行動。沒有超絕。只有兩個關鍵字。從文字推的，沒在戰鬥裡驗過
