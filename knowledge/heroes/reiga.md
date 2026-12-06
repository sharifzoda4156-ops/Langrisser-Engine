# Reiga / Рейга / 黎加

names: Reiga | Рейга | 黎加
rarity: SSR
unit_type: Holy/Cleric / 僧侶
factions: Origin of Light / 光之起源, Dark Reincarnation / 黑暗輪迴, Meteor Strike / 流星直擊
gender: male
series_part: Т | forge(Ковка): - | SP: -
forge_weapon_types: hammer, axe | forge_armor: heavy
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Martial Truth** — ATK increases by (10, 15, 20, 25)%. At the end of the action can choose a direction and cast [Shadowflame Flash]: dash (teleport) to the farthest tile within range inflicting 1 stack of [Hidden Harm] on all enemies hit. When fighting Reiga for each stack of [Hidden Harm] all of Reiga's stats (except HP) are increased by (5, 7, 10, 10)%. Lasts 2 turns. Can be stacked up to 3 times and cannot be removed. [Shadowflame Flash] can be cast up to 3 times per turn and cannot be cast twice in a row in the same direction. If [Fire Shadow Burst] is cast 2 or more times in a turn, gains [Will of the Blazing Sun] after the end of the turn: attacks ignore guard effect. If used less than twice, gains [Will of Tranquility]: before an active attack and entering combat applies the 'cannot activate fatal damage resistance' effect to the enemy (in PVE this is replaced by 'damage taken +20%') for 2 turns which cannot be removed. Both wills cannot be immune or displel. The will will be removed if the enemy is not killed by the active attack with the skill. [Shadowflame Flash] has a range of 4 tiles.
- ZH: **極意武心** — 攻擊提升10%。行動結束時可以選擇一個方向釋放[焰影閃]：選擇一個方向，向前[傳送]至技能射程最遠可到達的格子上，並對命中的每個敵軍施加1層[隱傷]：與黎加交戰時每有1層，黎加除生命外全屬性提升5%，持續2回合，最多疊加3層，不可驅散。[焰影閃]每回合最多釋放3次，相同方向不可連續釋放，行動結束時若使用過[焰影閃]且不低於2次，則獲得[熾陽之意]：攻擊無視護衛；反之獲得[止水之意]：主動攻擊進入戰鬥前對目標施加[衰弱]：無法觸發[抵擋致命傷害]的效果（非競技模式替換為“遭受傷害提升20%”），持續2回合，不可驅散。[心意]無法免疫，不可驅散，使用技能攻擊進入戰鬥後若未擊殺敵軍則移除。

## Classes (max-level base stats)
-  [holy] HP 4564 ATK 588 INT 265 DEF 338 MDEF 280 SKL 175 | range 1 | move 3 (ходьба)
  - bond lv4: When attacked by a ranged attack, damage taken in combat is reduced by 10%. | bond lv7: If a unit's HP is below 70%, damage dealt in battle is increased by 10%.
-  [demon] HP 4883 ATK 588 INT 265 DEF 311 MDEF 315 SKL 148 | range 1 | move 3 (ходьба)
  - bond lv4: When in a dangerous area, the chance of receiving critical hit is reduced by 10%. | bond lv7: When fighting an enemy who has a debuff, damage dealt is increased by 10%.
- ZH 熾天之陽: HP 4564 ATK 588 INT 265 DEF 338 MDEF 280 SKL 175 | move 3 range 1
- ZH 噬界狂炎: HP 4883 ATK 588 INT 265 DEF 311 MDEF 315 SKL 148 | move 3 range 1
- ZH 疾影鬥焰 (lower class)
- ZH 無厭之火 (lower class)
- ZH 武者 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Martial Ultimatum** (Боевой Ультиматум) | type: physical damage | cost: 2 | range: 1 | area: one target | cd: 2
  [Physical Damage] Attacks one enemy dealing 1.5x damage. After combat restores HP equal to 30% of the damage dealt. With [Will of the Blazing Sun] this skill changes to [Radiant Sky Slash] and with [Will of Tranquility] it changes to [Scorching Rend]. With both Wills can choose to use one of the two skills. If lose a specific Will the corresponding skill is also removed. [Radiant Sky Slash]: [Physical Damage] Attacks one enemy dealing 1.6x damage. Before combat removes 3 buffs from the enemy. After combat can teleport to any empty ile within 3 tiles. During combat for each stack of [Hidden Harm] on an enemy the teleport range increases by +1. [Scorching Rend]: Attacks one enemy dealing 1.4x damage and ignoring 20% of the target's DEF. After combat restores HP equal to 30% of the damage dealt. During combat for each stack of [Hidden Harm] on the enemy the ignored DEF increases by an additional +5%.
- [0 (base)] **Regenerate** (Регенерация) | type: assist | cost: 1 | range: 2 | area: Single | cd: 1
  [Support] Active skill. Restores 10% HP to one friendly unit after each battle. Lasts 2 turns.
- [1A] **Legion** (Легион) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When a unit's HP is above 90%, ATK and DEF increase by 10%.
- [1C] **Doom of the Falling Sun** (Судный День Падающего Солнца) | type: physical damage | cost: 3 | range: 1 | area: one target | cd: 4
  [Passive] With Any Will damage dealt increases by 20%. [Physical Damage] Attacks one enemy dealing 1.8x damage. Before combat removes 5 buffs from the enemy. With any Will the enemy cannot counterattack in this battle. If the target has [Hidden Harm], before combat deals a fixed damage equal to 1x ATK and can cast [Shadowflame Flash] once additionally, with no restrictions on direction or count. After casting gains [Will of Tranquility].
- [2A] **Ninjutsu** (Ниндзюцу) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] All passable terrain is treated as "Plains". If the terrain increases DEF, ATK increases by the same amount.
- [2A] **Demolish** (Разрушение) | type: mag. dmg | cost: 2 | range: 3 | area: 3 | cd: 3
  [Magic Damage] Increases crit by 15%. Deals 0.3x damage to enemies around and dispels 1 buff. Effective against [Demons].
- [2C] **Heaven`s Sanction** (Небесная кара) | type: mag. dmg | cost: 2 | range: Self | area: 5 | cd: 5
  [Magic Damage] Increases critical chance by 50%. Deals 0.35x AoE damage to all enemies within 5 cells. Applies additional damage to demons.
- [2C] **Roar** (Рёв) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing damage equal to 1.3x. Removes 2 enemy buffs before battle. In addition, reduces the enemy's ATK and INT by 20%. Lasts 1 turn.
- other personal skills (3C / transformed / not slotted):
  - **Furyflame Convergence** (Конвергенция Яростного Пламени) | type: active | cost: 1 | range: self | area: one target | cd: 3
  [Active] For 2 turns gain the following effects: ATK and INT +20%; [Crush]; [Reinforcement]; at the end of the ction teleport all enemies within 1 circle to yourself, dealing 0.15x AoE damage and applying 1 stack of [Hidden Harm]; [Command] all enemies within 1 circle gain -2 Mobility. After cast, if there is an enemy within 1 tile, can attack again without reducing the duration of the buffs.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **狂罡聚炎** | 主動 | cost 1 | cd 3 | range 自身 | area 單體
  [主動]主動使用，使自身獲得2回合的“攻擊、智力提升20%”，[壓制]，[增援]，“行動結束時將自身周圍1圈的所有敵軍傳送到自己身邊，並對所有目標造成0.15倍的範圍傷害，並施加[隱傷]”，“[指揮]：周圍1圈所有敵軍移動力降低2”。使用技能後若自身周圍1格有敵軍，則可以再次攻擊，且行動結束時身上攜帶的強化效果回合數不會減少，[指揮]效果不可驅散。
- **大喝** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.3倍傷害。戰前驅散敵軍2個強化效果。並使其“攻擊、智力”降低20%，持續1回合。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Elite Infantry, Warrior, Heavy Infantry, Berserker, Sand Sea Mercenary, Skeleton Warrior, Skeleton Knight, Steelmane Werewolf, Giant Zombie, Monk, Exorcist, Zealot, Holy Guard Mage SP, Sister of Retribution
- soldier bonus from hero: HP 25% ATK 40% DEF 20% MDEF 15%
- ZH: 聖衛術師SP, 狂熱者, 巨型靈俑, 鋼鬃狼人, 沙海傭兵

## Bonds
- heart bond lv4 (ZH): 熾天之陽：受到遠端攻擊時，進入戰鬥後，遭受傷害降低10%。噬界狂炎：自身處於[危險範圍]內，遭受暴擊率降低10%。
- heart bond lv7 (ZH): 熾天之陽：部隊血量低於70%時，進入戰鬥後傷害提升10%。噬界狂炎：與具有“弱化效果”的部隊戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Breeze, Morning Glory, Full Moon
- stars PvE/PvP: 3/3
- weapon: Bone-Crusher's Hammer, Mimir's War-axe, Scarlet Reaper, Ragnarok
- armor: Tiamat's Blessing, Sun Praiser`s Chainmail, Forbidden Defender's Armor
- helm: Fury of Tyr, Trueseer's Helm
- accessory: Bloodthirsty Nail, Divine Boots, Apostle of doom, The Edge of Memories.
- soldiers: Sand Sea Mercenary, Steelmane Werewolf, Zealot SP

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 物理輸出(僧侶), 傳送突進, 無視護衛(條件), 再攻擊(條件), 3星, 養成度低
- 兵種圖示僧侶的近戰物理輸出（攻擊 S、智力 D）。只有 2 顆技能、3 星、戰力 4460——還沒練。沒有超絕。名字是白的。從文字推的，沒在戰鬥裡驗過
