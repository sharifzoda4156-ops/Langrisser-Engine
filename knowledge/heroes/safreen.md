# Safreen / Сафрин / 薩芙琳

names: Safreen | Сафрин | 薩芙琳
rarity: SSR
unit_type: Mage / 法師
factions: Origin of Light / 光之起源, Mythical Realm / 超凡領域, Langrisser Reincarnation / 夢幻轉生
gender: female
series_part: Т | forge(Ковка): forge | SP: -
forge_weapon_types: staff, hammer | forge_armor: cloth
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Natural Resonance** — INT increases by (10%, 13%, 16%, 20%). Has [Elemental Affinity]: For each ally with [Elemental Affinity], the unit's range is +1 (maximum +3), and damage dealt increases by 10% (maximum increase is 30%). After actively using the skill, 1 [Harmonic Spirit] will be summoned at the end of the action. ([Harmonic Spirit] inherits the skill used this turn and 100% of the current attributes, can be up to 2 at a time). If no damage is dealt at the end of the duration, can actively recycle 1 of its [Harmonic Spirit] and remove the cooldown of the skill it inherited. The duration of the buffs will not be reduced after use, and can attack again (cannot move and cannot summon [Harmonic Spirit]). ([Trigger cooldown] requires a 2, 2, 1, 1 round interval before it can be used again.)
- ZH: **自然共鳴** — 智力提升10%。擁有[元素親和]：每有1個擁有[元素親和]的友軍，部隊射程+1（最大+3），造成傷害提升10%（最高提升30%）。主動使用技能後，行動結束時召喚1只[協調之靈]。（[協調之靈]攜帶[元素親和]，繼承本次使用的技能及100%的當前屬性，最多同時擁有2只）行動結束時若未造成過傷害，可以主動回收1只自身的[協調之靈]，並移除被其繼承的技能的冷卻時間。使用後強化效果持續時間不會減少，可以再次攻擊（無法移動且無法召喚[協調之靈]）。（[觸發冷卻]需要間隔2回合才能再次回收）。

## Classes (max-level base stats)
-  [mage] HP 3655 ATK 313 INT 589 DEF 262 MDEF 352 SKL 100 | range 1 | move 3 (ходьба)
  - bond lv4: When a unit's HP is below 70%, damage taken after entering combat is reduced by 10%. | bond lv7: AoE damage increased by 10%.
-  [holy] HP 3958 ATK 313 INT 589 DEF 280 MDEF 326 SKL 150 | range 1 | move 3 (ходьба)
  - bond lv4: When a unit's HP is 100%, damage taken is reduced by 10%. | bond lv7: When fighting with an enemy whose HP % is lower than the unit, the damage dealt in battle increases by 10%.
- ZH 元素召靈使: HP 3655 ATK 313 INT 589 DEF 262 MDEF 352 SKL 100 | move 3 range 1
- ZH 自然共鳴者: HP 3958 ATK 313 INT 589 DEF 280 MDEF 326 SKL 150 | move 3 range 1
- ZH 元素學者 (lower class)
- ZH 自然學者 (lower class)
- ZH 萌芽之靈 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Shield Bash** (Удар щитом) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 3
  [Phys. damage] Attacks one enemy, dealing 1x damage. Before entering battle, stuns the enemy for 1 turn.
- [0 (base)] **Triton** (Тритон) | type: active | cost: 2 | range: Self | area: Single | cd: 2
  [Passive] Receives all physical attacks instead of adjacent allied units. When in water, ATK is equal to 1.4x DEF. [Active] The range of the guard effect increases to 2 cells. Inflicts [Tidal Wave]: The area below you will be treated as water. Lasts 2 turns.
- [1A] **Elemental Annihilation** (Элементальное уничтожение) | type: magical damage | cost: 3 | range: 5 | area: on straight | cd: 5
  [Magic Damage] Attacks all enemies in 3 straight lines, dealing 0.36x AoE damage and applying a special terrain effect to the affected tiles that lasts for 2 rounds. [Elemental Distortion]: If an enemy unit on this terrain is in 'Forest' or 'Grassland', it cannot receive the effect of 'Repeat Movement'; when a friendly [Harmonic Spirit] passes through this terrain, it has a chance to avoid the mobility reduction of 1 cell.
- [1C] **Natural Absorption** (Природное поглощение) | type: magical damage | cost: 2 | range: 2 | area: one target | cd: 2
  [Magic Damage] attacks one enemy, dealing 1.4x damage. For each ally with [Elemental Affinity], ignores 10% of the enemy's MDEF (maximum 30%). After the battle, gain [Shield]: 'Withstands damage equal to 3x the caster's INT, lasts for 2 turns', which cannot be dispelled. When carrying meele soldier, soldiers will also attack (this skill is not affected by melee damage reduction).
- [2A] **Quick Step** (Быстрый шаг) | type: assist | cost: 2 | range: Self | area: 1 | cd: 2
  [Assist] After use, your unit's SKILL increases by 30%. Lasts 2 turns. Allows you to move 2 extra tiles and perform a repeat action.
- [2A] **Thunder Missile** (Громовой снаряд) | type: mag. dmg | cost: 2 | range: 6 | area: Straight line | cd: 3
  [Mag. damage] Attacks all enemies in 1 straight line, dealing 0.33x AoE damage. Particularly effective against [cavalry]. Reduces enemy DEF by 20% for 2 turns.
- [2C] **Meditation** (Медитация) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When a unit's HP is above 90%, its INT and MDEF are increased by 10%.
- [2C] **Mass Protect** (Массовая защита) | type: assist | cost: 2 | range: 3 | area: 3 | cd: 2
  [Assist] Active skill. Increases the DEF of multiple units within range by 20%. Immunity to the effects of reducing DEF and MDF, as well as the prohibition of healing. Lasts 2 turns.
- other personal skills (3C / transformed / not slotted):
  - **Mystic Aura** (Мистическая аура) | type: assist | cost: 1 | range: 3 | area: one target | cd: 2
  [Passive] After using active skills, can swap positions with a friendly unit with [Elemental Affinity]. [Assist] actively used to allow a friendly unit with [Elemental Affinity] to gain [Shield]: 'Can withstand damage equal to 3x the caster's INT, lasts 2 turns', and cannot be dispelled.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **雷光鏈** | 魔法傷害 | cost 1 | cd 1 | range 1格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.5倍傷害，對「騎兵」有特效。

## Exclusive equipment
- EN: **Viridios** (weapon) HP 437, INT 107 — INT +10%. [Harmonic Spirit] initially has the effect 'Cannot be targeted by enemy's normal attacks and skills (removed if the enemy ends the action within 1 tile). All tiles within 3 tiles are considered plains for enemies.' This effect cannot be removed or blocked and is removed at the end of the next turn. [Harmonic Spirit] can convert another [Harmonic Spirit] instead of Safreen causing the cooldown removal effect and activating an additional action for Safreen.
  - unique/forge skill: INT +5%. The summoned [Harmonic Spirit] additionally inherits the first skill from unused skill slot. (A [Harmonic Spirit] with an additional skill can only be summoned again after 3 turns.)
- EN alt: **Viridios** (weapon) HP 437, INT 107 — INT +10%. [Harmonic Spirit] initially has the effect 'Cannot be targeted by enemy's normal attacks and skills (removed if the enemy ends the action within 1 tile). All tiles within 3 tiles are considered plains for enemies.' This effect cannot be removed or blocked and is removed at the end of the next turn. [Harmonic Spirit] can convert another [Harmonic Spirit] instead of Safreen causing the cooldown removal effect and activating an additional action for Safreen.
- ZH: **妖精的新芽** (武器) lv1 {'生命': 25, '智力': 9} — 翠草庇護: 智力+2%。[協調之靈]初始擁有“無法被敵軍普通攻擊及技能選中為目標（相鄰1格範圍內有敵軍行動結束時，該效果失效）”；周圍3格範圍內敵軍所在地形視為‘草地’，無法免疫，不可驅散，下次行動結束時移除。[協調之靈]可以代替薩芙琳回收其它[協調之靈]。

## Rune / 鑄紋 skill (ZH)
- **生命恩澤** — 

## Soldiers
- EN: Traumaturge, Witch, Wizard, Sorceress, Poison Bat Mage, Conjurer, Monk, Exorcist, Holy Guard Mage, Radiant Preacher, Elf, Elf Master, Sky Archer, Zealot SP, Treant Guard SP, Mountain squad, Elven Cavarly Archer SP, Crystal Warlock SP
- soldier bonus from hero: HP 20% ATK 40% DEF 15% MDEF 25%
- ZH: 妖精弓騎兵SP, 樹人守衛SP, 狂熱者SP, 天空射手, 毒蝠術師, 咒法術士, 聖衛術師, 輝光聖者, 翠翼射手, 山罡救援隊

## Bonds
- DEF bond partner: Virelia | ATK bond partner: 
- heart bond lv4 (ZH): 元素召靈使:部隊血量低於70%時，進入戰鬥後遭受傷害降低10%。自然共鳴者:部隊血量100%時，遭受傷害降低10%。
- heart bond lv7 (ZH): 元素召靈使:範圍傷害提升10%。自然共鳴者:與血量百分比低於自身的部隊交戰時，進入戰鬥後傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Full Moon, Breeze
- stars PvE/PvP: 3/3
- weapon: Red Moon, Miracle Staff, Gift of Eternal Life
- armor: Tennyo's Robe, Ritual of Confusion
- helm: Star crown, Tennyo's Headdress, Electric Headwear
- accessory: Holy Ring, Creeping Tide
- soldiers: Poison Bat Mage, Sorceress, Conjurer, Holy Guard Mage

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 魔法輸出, 召喚物(協調之靈), 射程成長, 3星, 養成度低
- 法師召喚型輸出。只有 1 顆技能、3 星、戰力 4438——還沒練。沒有超絕。名字是白的。從文字推的，沒在戰鬥裡驗過
