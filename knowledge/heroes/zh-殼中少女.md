# Девушка в доспехах / Девушка в доспехах / 殼中少女

names: Девушка в доспехах | 殼中少女
rarity: SSR
unit_type: Mage / 法師
factions: Princess Alliance / 公主聯盟, Dark Reincarnation / 黑暗輪迴, Langrisser Reincarnation / 夢幻轉生
series_part: М3 | forge(Ковка): forge | SP: -
forge_weapon_types: staff | forge_armor: cloth
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Smart Wake Up** — The higher a unit's HP, the more damage it deals (up to a maximum of (18,22,26,30)%). After performing an action, gains [Machine Learning]: INT +5% and Range +1 (can stack up to 2 times. Cannot be dispelled.)
- ZH: **智能覺醒** — 部隊血量越高時，造成傷害越高，最高提升30%。行動結束時獲得[機器學習]：“智力+5%，部隊射程+1”，可累積（最高累積2個，不可驅散）

## Classes (max-level base stats)
- Психический разрушитель [mage] HP 4073 ATK 256 INT 580 DEF 228 MDEF 379 SKL 140 | range 2 | move 3 (полет)
  - bond lv4: When attacking and entering battle, the damage taken by unit is reduced by 10%. | bond lv7: When actively attacking enemy that has a higher % of HP than you, damage dealt increases by 10% after entering the battle.
- Колдун [mage] HP 3586 ATK 256 INT 580 DEF 237 MDEF 370 SKL 111 | range 2 | move 3 (ходьба)
  - bond lv4: When attacked by a unit with a higher % of HP than you, the damage received in battle is reduced by 10%. | bond lv7: When a unit's HP is below 70%, damage dealt in battle increases by 10%
- ZH 靈能破壞者: HP 4073 ATK 256 INT 580 DEF 228 MDEF 379 SKL 140 | move 3 range 2
- ZH 巫師: HP 3586 ATK 256 INT 580 DEF 237 MDEF 370 SKL 111 | move 3 range 2
- ZH 靈能傀儡 (lower class)
- ZH 大魔法師 (lower class)
- ZH 人工智慧 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Link Smash** (Связывающий удар) | type: magical damage | cost: 2 | range: 3 | area: 4 | cd: 5
  [Magic Damage] Attacks multiple enemy units within range, dealing 0.3x AoE damage. Applies 2 random debuffs to each unit separately. After the attack, can move another 3 blocks.
- [0 (base)] **Meditation** (Медитация) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When a unit's HP is above 90%, its INT and MDEF are increased by 10%.
- [1A] **Shadow Raid** (Теневой рейд) | type: phys. dmg | cost: 2 | range: 2 | area: Single | cd: 2
  [Phys. damage] Ignores the guard effect and directly attacks the enemy hero, dealing 1.3x damage.
- [1C] **Blade of Freedom** (Клинок свободы) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks an enemy unit, dealing 1.4x damage. Before the battle, prohibits the enemy from using passive skills for 1 turn
- [2A] **Adaptive Infiltration** (Адаптивная инфильтрация) | type: magical damage | cost: 3 | range: 2 | area: one target | cd: 
  [Passive] After performing an action, you can improve this skill once. The skill can be increased up to 3 times. Each skill upgrade increases its damage by 5% and its cooldown is increased by 1. (Max Cooldown: 2) [Magic Damage] Attacks one enemy, dealing 1.3x damage.
- [2A] **Counterattack** (Контратака) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Takes physical damage instead of adjacent allies. When attacked, ATK increases by 12%.
- [2C] **Protect** (Защита) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Physical damage taken is reduced by 5%. When nearby friendly units are physically attacked, enters the battle in their place.
- [2C] **Neutralizing Fire** (Нейтрализующий огонь) | type: phys. dmg | cost: 2 | range: 2 | area: Single | cd: 2
  [Physical Damage] Attacks one enemy, dealing 1.25x damage. When this unit is in defensive terrain, deals fixed damage once before the start of battle. (Damage is equal to 1x ATK of the Hero).
- other personal skills (3C / transformed / not slotted):
  - **Arcane Traversal** (Мистический обход) | type: active | cost: 1 | range:  | area:  | cd: 
  [Active] Select skill 1 from 3 random skills to use. The cooldown of this skill inherits the cooldown of the skill being used, up to a maximum of 3. (Random skills change at the start of each turn.)

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **術法遍歷** | 主動 | cost 1 | cd None | range None | area None
  [主動]從3個隨機的技能中選擇1個技能使用，本技能冷卻時間繼承使用的技能冷卻時間，最大為3。（每個回合開始時，隨機技能會變化）
- **適應性駭入** | 魔法傷害 | cost 3 | cd 0 | range 2格 | area 單體
  [被動]行動結束時可以選擇升級1次本技能，最多可以升級3次，每升級1次本技能的技能傷害提升5%，冷卻時間+1。（冷卻時間最大為2）[魔法傷害]攻擊單個敵軍，造成1.3倍傷害。
- **群體魔抗** | 支援 | cost 2 | cd 2 | range 3格 | area 3格
  [支援]主動使用，使得範圍內多個部隊魔防提升30%，且免疫:“眩暈”、“無法遭受強化狀態”，“移動力降低”，持續2回合。
- **風刃** | 魔法傷害 | cost 1 | cd 1 | range 2格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.5倍傷害，對「飛兵」有特效。
- **魔防威嚇** | 被動 | cost 2 | cd None | range None | area None
  [被動]行動結束時，使得周圍3格以內所有敵軍部隊的"魔防"降低20%，持續1回合。
- **天罰** | 魔法傷害 | cost 2 | cd 5 | range 自身 | area 5格
  [魔法傷害]暴擊率提升50%，對自身周圍5格內的所有敵軍造成0.35倍的範圍傷害。對「魔物」有特效。
- **暗鐮** | 魔法傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.3倍傷害。無視敵軍30%的魔防。戰後，恢復造成傷害的50%的生命值。
- **魔防指揮** | 被動 | cost 2 | cd None | range None | area None
  [指揮]周圍2格以內的所有友軍魔防提升15%。
- **鏈路破壞** | 魔法傷害 | cost 2 | cd 5 | range 3格 | area 4格
  [魔法傷害]攻擊範圍內多個敵軍，造成0.3倍的範圍傷害。對每個部隊分別造成2個隨機的弱化效果。攻擊後可以再移動3格。

## Exclusive equipment
- EN: **Source core** (helm) HP 21, MDEF 6 — At the end of the action, if no damage is dealt this turn, gain Reinforcement Learning: + 5% INT, +1 Range when skill is used (Cannot dispell, deal damage once and remove).
  - unique/forge skill: INT +5%. When killing an enemy with [Adaptive Infiltration] (3C), gains 1 stack of talent, if the number of stacks of talent has reached the maximum, gains exclusive equipment buff (range +1), which is removed after actively dealing damage.
- ZH: **源載核芯** (頭盔) lv1 {'生命': 21, '魔防': 6} — 超載信標: 生命+2%。行動結束時，若本回合未造成傷害，獲得[強化學習]：“智力+5%，使用技能時部隊射程+1”（不可驅散，主動造成一次傷害後移除）。

## Rune / 鑄紋 skill (ZH)
- **深度學習** — 智力+5%；使用[適應性駭入]擊殺敵軍後獲得1層[機器學習]，若行動結束時[機器學習]數量已達上限獲得1個[強化學習]。

## Soldiers
- EN: Lobster, Leviathan, Tidal Elf, Glacial Elemental, Dark Elf, Dark Elf Sniper, Firebrand Sniper, Deck Gunner, Witch, Sorceress, Crystal Warlock, Poison Bat Mage, Skeleton Archer, Hellfire Archer, Fire Witch, Dark Alchemist SP, Dark Wave Scales
- soldier bonus from hero: HP 20% ATK 40% DEF 15% MDEF 25%
- ZH: 禁忌鍊金師SP, 魔晶術士, 毒蝠術師, 火弩狙擊手, 潮汐精靈, 海洋祭師, 甲板炮手, 熔火巫徒, 暗潮之鱗

## Bonds
- heart bond lv4 (ZH): 靈能破壞者：主動攻擊進入戰鬥時，部隊遭受傷害降低10%。 / 巫師：被血量百分比高於自身的部隊攻擊時，進入戰鬥後遭受傷害降低10%。
- heart bond lv7 (ZH): 靈能破壞者：主動攻擊血量百分比高於自身的部隊時，進入戰鬥後傷害提升10%。 / 巫師：部隊血量低於70%時，進入戰鬥後傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Breeze, Full Moon
- stars PvE/PvP: 4/3
- weapon: Scepter of Divinity, Red Moon
- armor: Tennyo's Robe
- helm: Tennyo's Headdress
- accessory: Draupnir, Dimensional Jewel
- soldiers: Sorceress, Poison Bat Mage, Crystal Warlock

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 魔法輸出, 射程成長, 隨機技能, 範圍魔法傷害, 弱化, 再移動
- 法師輸出：血量越高傷害越高（最多 +30%），每回合行動結束疊智力 +5% 與射程 +1（最多 2 層，等於射程 +2）。術法遍歷是每回合從 3 顆隨機技能挑 1 顆用。從文字推的，沒在戰鬥裡驗過
