# Lila / Лила / 莉拉·德西亞斯

names: Lila | Лила | 莉拉·德西亞斯
rarity: SSR
unit_type: Assassin / 刺客
factions: Meteor Strike / 流星直擊, Yeless Legends / 傳說彼端, Time Nexus / 時空樞紐
gender: female
series_part:  | forge(Ковка): - | SP: -
forge_weapon_types: bow, knife | forge_armor: light
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Avenger** — ATK increases by (10, 15, 20, 25)%. Unit is immune to melee damage reduction. At the start gain [Tactical Level 1]: increases damage dealt by 5%. Level 2 requires 1 experience point. Each subsequent level after 2 requires 1 additional experience point for each level (2, 3, 4 respectively). Maximum level is 5. Cannot be immune or dispelled. Whenever an ally's skill hits a target, Lila gains 1 experience point. Whenever the skill hits an enemy, she gains 2 experience points. For death of any enemy the level immediately increases by 1. When Lila has [Tactical Level 3] or higher her attacks ignore the Guard effect and using an attack skill reduces the cooldown of other attack skills by 2. When she has [Tactical Level 5], after an active attack and entering combat she can move 2 tiles after combat and attack again (the cooldown of this ability is (5, 4, 3, 3) turns).
- ZH: **復仇者** — 攻擊提升20%，部隊攻擊不受近戰傷害減免影響。初始擁有[戰術等級lv1]：“造成傷害提升5%，獲得1點戰術經驗以升級”，無法免疫，不可驅散，戰術等級升級所需戰術經驗依次+1。友軍使用技能命中目標時，自身獲得1點戰術經驗，命中敵軍時翻倍。[戰術等級]最高5級，任意敵軍死亡時戰術等級+1，[戰術等級]到達3級時攻擊無視護衛，使用傷害技能後減少其他傷害技能2回合冷卻時間，到達5級時，主動進入戰鬥後可以再行動2格，可再次攻擊。（[觸發冷卻]再次攻擊需要間隔3回合才能再次觸發）

## Classes (max-level base stats)
-  [assasin] HP 3923 ATK 566 INT 241 DEF 300 MDEF 265 SKL 294 | range 2 | move 3 (ходьба)
  - bond lv4: When actively attacking and entering combat damage received is reduced by 10%. | bond lv7: When actively attacking an enemy whose HP is higher than yours, damage dealt in battle increases by 10%.
- ZH 白牙鬥將: HP 3923 ATK 566 INT 241 DEF 300 MDEF 265 SKL 294 | move 3 range 2
- ZH 異界的戰士 (lower class)
- ZH 流浪保鏢 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Lightning Leap** (Скачок Молнии) | type: physical damage | cost: 2 | range: 2 | area: one target | cd: -
  [Physical Damage] Attacks one enemy dealing 1.5x damage. Melee soldiers will also attack. Before combat gains the 'Electric light' effect: 'attacks before the enemy when entering combat'. Lasts for 2 turns and cannot be removed. If Tactical Level 3 or higher stuns the enemy for 1 turn before combat. After use the skill changes to [Blaze Claw]. This skill is not affected by melee damage reduction.
- [0 (base)] **Blaze Claw** (Коготь Бушующего Пламени) | type: physical damage | cost: 2 | range: 2 | area: one target | cd: -
  [Physical Damage] Attacks one enemy dealing 1.5x damage. Melee soldiers will also attack. Before combat gains the 'Cinder surge' effect: 'Before combat restores HP equal to 2.5x ATK. After combat deals a fixed damage equal to 2x ATK.' This effect lasts for 2 turns and cannot be removed. If Tactical Level 3 or higher before combat applies 'cannot activate the fatal damage block effect' effect to the enemy. This effect lasts for 2 turns and cannot be removed (in PVE this effect is replaced by 'damage taken +20%'). After use, the skill changes to [Lightning Leap]. This skill is not affected by melee damage reduction.
- [0 (base)] **Invisible Breath** (Невидимое дыхание) | type: physical damage | cost: 3 | range: 2 | area: one target | cd: 4
  [Passive] The lower the hero's HP, the higher the critical strike chance and critical damage (maximum to 35%). [Physical Damage] Attacks one enemy dealing 1.7x damage. Melee soldiers will also attack. Before combat applies 2 random debuffs to the enemy, reduces the hero's HP to 1 and grants 1 round of [Elven Ward] per Tactical Level: 'Cannot be killed in one hit; after triggering the duration of the effect is reduced by 1 round; the hero cannot be healed; the hero is immune to damage while actively attacking. When losing the effect the hero's HP is resets and the Tactical Level is reduced to 1.' [Elven Ward] cannot be removed. After combat the hero can move a number of tiles equal to the Tactical Level. This skill is not affected by melee damage reduction.
- [0 (base)] **Lightning Strike** (Удар молнии) | type: mag. dmg | cost: 1 | range: 2 | area: Single | cd: 1
  [Mag. damage] Attacks one enemy, dealing 1.5x damage, with a bonus in battles against cavalry.
- [0 (base)] **Sly Stride** (Тихий шаг) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Critical chance increases by 10%. After defeating an enemy, it gives you a chance to move another 3 cells.
- [1B] **ATK Intimidate** (Запугивание АТК) | type: passive | cost: 2 | range: - | area: - | cd: -
  [Passive] After performing an action, reduces the ATK and INT of all enemies within a radius of 2 tiles by 15%. Lasts 1 turn.
- [2B] **Broken Blade** (Сломанный клинок) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 3
  [Phys. damage] Attacks one enemy, dealing 1.5x damage. After the battle, enemy damage dealt is reduced by 20%. Lasts 2 turns.
- [2B] **Guard** (Страж) | type: active | cost: 1 | range: Self | area: Single | cd: 2
  [Active] Active skill. If a friendly unit within the radius is subject to physical attack, enters the battle in its place. Lasts 2 turns.
- other personal skills (3C / transformed / not slotted):
  - **Key Modification** (Ключевая модификация (л)) | type: active | cost: 1 | range: self | area: one target | cd: 4
  [Active] Used actively. Grants the unit 'increase ATK and INT by 20%' and 'increase critical hit chance by 25%' for 2 turns. After use, for each Tactical Level unit can move 1 tile and attack again (the duration of buffs on the hero will not be reduced).

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **熾焰爪** | 物理傷害 | cost 2 | cd 0 | range 2格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍傷害，攜帶近戰士兵時，士兵也會同時進行攻擊，戰鬥前獲得[熾焰]:“主動攻擊前恢復攻擊2.5倍的生命，戰後額外造成1次攻擊2倍的[固定傷害]”，持續2回合，不可驅散，戰術等級在3級及以上時戰鬥前對敵軍施加“無法觸發[抵擋致命傷害]的效果”，持續2回合，不可驅散。（非競技模式替換為“遭受傷害提升20%”）使用後切換為[電光閃躍]。（該技能不會受到近戰傷害減免影響）
- **電光閃躍** | 物理傷害 | cost 2 | cd 0 | range 2格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍傷害，攜帶近戰士兵時，士兵也會同時進行攻擊，戰鬥前獲得[電光]:“主動攻擊時先於敵軍進行攻擊”，持續2回合，不可驅散，戰術等級在3級及以上時戰鬥前使目標“眩暈”，持續1回合，不可驅散。使用後切換為[熾焰爪]。（該技能不會受到近戰傷害減免影響）
- **背刺** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動攻擊進入戰鬥時，如果目標部隊生命值100%，則在戰前造成1次[固定傷害]。（傷害數值為英雄攻擊的2倍）
- **鑰力轉換** | 主動 | cost 1 | cd 4 | range 自身 | area 單體
  [主動]主動使用，獲得“攻擊，智力提升20%”與“暴擊率提升25%”，持續2回合，每擁有1級[戰術等級]可以再行動1格，可再次攻擊。（使用此技能後，身上攜帶的強化效果回合數不會減少）
- **影襲** | 物理傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [物理傷害]無視護衛直接攻擊單個敵軍，造成1.3倍傷害。
- **狙足** | 物理傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.4倍的戰鬥傷害，對「飛兵」有特效。戰鬥後，使得敵軍的移動力降低1，且無法進行護衛，持續1回合。（該效果無法被驅散）
- **隱秘** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動進入戰鬥時，暴擊率提升10%，遭受傷害降低20%。
- **絕閃** | 物理傷害 | cost 2 | cd 3 | range 2格 | area 單體
  [物理傷害]無視護衛直接攻擊單個敵軍，造成1.3倍傷害。戰鬥前，偷取對方最多2個強化狀態。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Ambusher, Bandit, The Faceless, Duskwing Blade, Griffin Rider, Griffin Knight, Dragon Trooper, Black Pegasus Knight, Crystal Elemental
- soldier bonus from hero: HP 20% ATK 40% DEF 15% MDEF 25%
- ZH: 暗翎之刺, 無面者, 黑天馬騎士, 龍裔戰士, 融晶魔靈

## Bonds
- heart bond lv4 (ZH): 白牙鬥將：主動攻擊進入戰鬥時，部隊遭受傷害降低10%。
- heart bond lv7 (ZH): 白牙鬥將：主動攻擊血量百分比高於自身的部隊時，進入戰鬥後傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Blazing Sun, Morning Glory
- stars PvE/PvP: 4/3
- weapon: Crystal Stinger
- armor: Monkey King's Vest, Shimmering Battlesuit
- helm: Shadow of the Night Owl
- accessory: Swordsmith's Medal
- soldiers: Dragon Trooper SP, The Faceless SP, Black Pegasus Knight

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 物理輸出, 刺客, 成長型(戰術等級), 無視護衛(3級後), 再行動, 無冷卻技能, 先攻(條件), 眩暈(條件), 固定傷害, 不受近戰傷害減免, 5星, 養成度低
- 刺客物理輸出，要暖機：戰術等級靠「友軍技能命中」與「敵軍死亡」升，3 級後攻擊無視護衛、5 級後主動攻擊完再行動。熾焰爪與電光閃躍是同一格輪流切換、沒有冷卻。戰力 6019、5 星——養成度低。沒有超絕。名字是白的。從文字推的，沒在戰鬥裡驗過
