# Sallune / Саллун / 沙律

names: Sallune | Саллун | 沙律
rarity: SSR
unit_type: Mage / 法師
factions: Dark Reincarnation / 黑暗輪迴, Empire's Honor / 帝國之輝, Langrisser Reincarnation / 夢幻轉生
gender: male
series_part: Мил | forge(Ковка): - | SP: -
forge_weapon_types: staff, hammer | forge_armor: cloth
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Eye of Truth** — Damage dealt is increased by (15, 20, 25, 30)%. At the start of combat Sallune places [Weakness detection] on all enemies in a random direction. Enemies that don't have this effect gain it at the end of their turn. When Sallune actively attacks an enemy in the direction of [Weakness detection] all of his stats except HP are increased by 20% and the unit becomes immune to melee damage reduction. Afterward Sallune applies [Expose Weakness] for 2 turns (maximum stacks 4) and then changes direction. At the end of his turn Sallune can use [Rune Lock]: applies [Expose Weakness] to an enemy before they are attacked and take damage, lasting 1 turn. [Weakness detection] and [Expose Weakness] cannot be immunized or removed. After using [Expose Weakness] the unit can perform an additional action and gain a '+2 mobility and allow to pass through enemy units' buff for 1 turn. (This effect can only be activated once per turn. It requires a cooldown of (3, 2, 1, 1) turns before [Rune Lock] can be used again.)
- ZH: **洞悉真理之瞳** — 造成傷害提升15%。戰鬥開始時，給敵方所有部隊施加隨機方向的[破綻感知]，未擁有的部隊行動結束時也會獲得。沙律主動從[破綻感知]直線方向攻擊時，除生命外全屬性提升20%，部隊無視近戰傷害減免影響，之後施加2回合的[弱點揭露]（最大4層），並更換新的方向。（以上效果均無法免疫，不可驅散）行動結束時，可以選擇釋放[符文格擋]：獲得“被攻擊受到傷害前對敵方施加[弱點揭露]，持續1回合，不可驅散。”施加[弱點揭露]後可以再行動，並獲得1回合“移動時無視敵軍單位阻擋且移動力+2”。（每回合僅觸發1次）（[觸發冷卻]需要間隔3回合才能再次釋放[符文格擋]）

## Classes (max-level base stats)
-  [mage] HP 4201 ATK 290 INT 580 DEF 280 MDEF 340 SKL 170 | range 1 | move 3 (ходьба)
  - bond lv4: When fighting an enemy whose HP is lower than the unit's, damage taken is reduced by 10%. | bond lv7: When HP is below 70% damage dealt in battle increases by 10%.
-  [demon] HP 4544 ATK 262 INT 580 DEF 317 MDEF 329 SKL 170 | range 1 | move 3 (ходьба)
  - bond lv4: When actively attacking damage taken is reduced by 10%. | bond lv7: When a unit's HP is 100% damage dealt is increased by 10%.
- ZH 比拉德大導師: HP 4201 ATK 290 INT 580 DEF 280 MDEF 340 SKL 170 | move 3 range 1
- ZH 混沌帝王: HP 4544 ATK 262 INT 580 DEF 317 MDEF 329 SKL 170 | move 3 range 1
- ZH 資深學者 (lower class)
- ZH 暗之神劍士 (lower class)
- ZH 見習學者 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Absorb Magic Runes** (Поглощение магических рун) | type: magical damage | cost: 2 | range: 1 | area: one target | cd: 3
  [Magic Damage] attacks one enemy dealing 1.5x damage. For each stack of [Expose Weakness] restores 10% HP of the damage dealt after combat. Any HP restored above 100% is converted into a [Shield] that cannot be removed (maximum 25% of Max HP).
- [0 (base)] **Shield Bash** (Удар щитом) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 3
  [Phys. damage] Attacks one enemy, dealing 1x damage. Before entering battle, stuns the enemy for 1 turn.
- [1A] **Mind Bore** (Пытливый ум) | type: mag. dmg | cost: 2 | range: 3 | area: 3 | cd: 3
  [Mag. damage] Attacks multiple enemies within range, dealing 0.3x AoE damage. Received magic damage increases by 20%. Lasts 2 turns.
- [1C] **Shadow Raid** (Теневой рейд) | type: phys. dmg | cost: 2 | range: 2 | area: Single | cd: 2
  [Phys. damage] Ignores the guard effect and directly attacks the enemy hero, dealing 1.3x damage.
- [2A] **Sword Soul** (Душа меча) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 5
  [Phys. Damage] Attacks one enemy, dealing 1.8x damage. Before the battle, removes 5 buffs from enemies. Enemies cannot be healed. Lasts 2 turns. Can not be removed
- [2A] **Hegemony** (Гегемония) | type: passive | cost: 2 | range: - | area: - | cd: -
  [Passive! Before being forced into close combat, removes 1 buff and reduces the enemy's DEF by 20%. Lasts 1 turn.
- [2C] **Chaos Conversion** (Преобразование Хаоса) | type: physical damage | cost: 3 | range: 1 | area: one target | cd: 5
  [Passive] When attacking a target with [Expose Weakness] ignores the Guard effect and becomes immune to debuffs inflicted by the target. For each stack of [Expose Weakness] on the target damage taken is reduced by 30%. Reduces the cooldown of the skill with the longest cooldown by 1 when entering combat. When an enemy dies for each stack of [Expose Weakness], all allies within 3 tiles gain the effect 'restore 20% HP and remove 1 debuff before taking damage' (can stack up to 4 times). Lasts 2 turns and cannot be dispelled. [Magic Damage] Attacks one enemy dealing 1.7x damage. For each stack of [Expose Weakness] on the target deals a fixed damage equal to 10% of their max HP before combat and applies a random debuff. If the enemy is killed, gains [Rune Lock], reduces the cooldown of all triggers by 1 turn and applies 1 stack of [Explore Weakness] before the next active attack deals damage, regardless of direction.
- [2C] **Salvation** (Спасение) | type: heal | cost: 1 | range: 1 | area: Single | cd: -
  [Healing] Active skill. Restores HP of one friendly unit. The amount of healing is equal to 3.5x the caster's ATK. Removes 2 debuffs.
- other personal skills (3C / transformed / not slotted):
  - **Rune Strike** (Рунный удар) | type: active | cost: 1 | range: 4 | area: straight | cd: 2
  [Passive] At the end of the action the unit can teleport to a tile within 2 tiles of any other unit within 2 tiles and reactivate [Rune Strike] (activation cooldown: 1 turn). Cannot be killed in one hit by an enemy with 2 or more [Expose Weakness] stacks; instead restores 20% HP (can only be activated once per battle). [Active] Selects a tile in a straight line and teleports to it, dealing 0.15x AoE damage to all enemies within 1 tile of the target. If [Expose Weakness] is successfully cast the next attack when entering combat ignores 20% of the target's MDEF.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **符文衝擊** | 魔法傷害 | cost 1 | cd 2 | range 4格 | area 1圈
  [被動]行動結束時，可以在周圍2格範圍內任意其他單位周圍2格選擇1格位置傳送，並再次觸發[符文衝擊]（[觸發冷卻]需要間隔1回合才能再次釋放）；不會被有2層及以上[弱點揭露]的部隊一擊致命，之後恢復20%的生命。（每場戰鬥僅觸發1次）[魔法傷害]主動使用，在直線上選擇1格空位進行傳送，並對周圍1圈的所有敵軍造成0.15倍的範圍傷害，若成功施加[弱點揭露]，使自身下次主動攻擊進入戰鬥時，無視目標20%的魔防。
- **雷光鏈** | 魔法傷害 | cost 1 | cd 1 | range 1格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.5倍傷害，對「騎兵」有特效。
- **暗鐮** | 魔法傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.3倍傷害。無視敵軍30%的魔防。戰後，恢復造成傷害的50%的生命值。
- **魔紋汲取** | 魔法傷害 | cost 2 | cd 3 | range 1格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.5倍傷害，目標每有1層[弱點揭露]，戰後恢復造成傷害10%的生命值，溢出部分會轉化為[護盾]，不可驅散（最高不超過部隊最大生命的25%）。
- **夢魘** | 魔法傷害 | cost 2 | cd 3 | range 2格 | area 1格
  [魔法傷害]直接在戰場上對單個敵軍造成0.25倍的範圍傷害，驅散3個強化狀態，並使其下回合無法行動。（該效果不可驅散）
- **破魔** | 被動 | cost 1 | cd None | range None | area None
  [被動]進入戰鬥前，50%的機率使得敵軍的魔防降低25%，持續1回合。
- **懲戒** | 魔法傷害 | cost 2 | cd 1 | range 2格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.5倍的傷害。戰鬥後，恢復傷害數值20%的生命。攜帶近戰士兵時，士兵也會同時進行攻擊。（該技能不會受到近戰傷害減免影響）
- **虹吸** | 魔法傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.5倍傷害。戰鬥後，恢復傷害數值30%的生命。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Warrior, Highland Warrior, Gallant Duelist, Tusk Guardian, Skeleton Warrior, Skeleton Knight, Hell core, Monk, Zealot, Exorcist, Traumaturge, Wizard, Fire Witch
- soldier bonus from hero: HP 20% ATK 40% DEF 15% MDEF 25%
- ZH: 煉獄魔核, 狂熱者, 熔火巫徒, 高地勇士, 獠牙衛隊

## Bonds
- heart bond lv4 (ZH): 比拉德大導師：與血量百分比低於自身的部隊交戰時，進入戰鬥後遭受傷害降低10%。混沌帝王：主動攻擊進入戰鬥時，部隊遭受傷害降低10%。
- heart bond lv7 (ZH): 比拉德大導師：部隊血量低於70%時，進入戰鬥後傷害提升10%。混沌帝王：部隊血量100%時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Morning Glory, Breeze, Full Moon
- stars PvE/PvP: 4/3
- weapon: Night Bloom, Vileweaver, Blue Moon, Red Moon
- armor: Demonic Cuirass of Ruin, Flame Spirit Robe, Arcane Battlegarb, Forbidden Defender's Armor
- helm: Trueseer's Helm, Glory of the World, Star crown, Vampire's Mask
- accessory: Holy Ring, ---, Vidar's Rose, Creeping Tide
- soldiers: Fire Witch SP, Highland Warrior SP, Hell core, Zealot SP

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 魔法輸出, 看攻擊方向, 再行動, 傳送自身, 護盾, 特效(騎兵), 3星, 養成度低
- 兵種圖示法師、打近身魔法的輸出：每個敵人身上有一個「破綻方向」，從那個方向打過去全屬性 +20% 並可再行動。3 星、戰力 4708。沒有超絕。名字是白的。從文字推的，沒在戰鬥裡驗過
