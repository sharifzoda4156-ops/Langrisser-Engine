# Sakura / Сакура / 真宮寺櫻

names: Sakura | Сакура | 真宮寺櫻
rarity: SSR
unit_type: Cavalry / 騎兵
factions: Protagonist Halo / 主角光環, Empire's Honor / 帝國之輝, Time Nexus / 時空樞紐
gender: female
series_part:  | forge(Ковка): - | SP: -
forge_weapon_types: sword, lance | forge_armor: heavy
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Reiken - Arataka** — After killing an enemy, all stats, except HP, increase by (5,6,8,10)%. The effect can be applied up to 4 times. (Cannot be removed.) Before the battle, if your skill is higher than your opponent's, you can attack first.
- ZH: **居合一閃** — 擊殺敵軍後，除生命以外全屬性提升5%，可以累積，最高可以累積4層。（該效果不可驅散）進入戰鬥前，如果自身技巧高於敵軍，會先於敵軍進行攻擊。

## Classes (max-level base stats)
-  [cavalry] HP 4487 ATK 578 INT 257 DEF 307 MDEF 266 SKL 144 | range 1 | move 4 (ходьба)
  - bond lv4: When a unit has less than 50% HP, damage taken is reduced by 10%. | bond lv7: When actively attacking enemy that has a higher % of HP than you, damage dealt increases by 10% after entering the battle.
-  [sword] HP 4487 ATK 609 INT 283 DEF 307 MDEF 266 SKL 251 | range 1 | move 3 (ходьба)
  - bond lv4: When forced into battle by a close attack, physical damage taken is reduced by 10% upon entering combat | bond lv7: When forced into battle by melee attack, damage dealt increases by 10%.
- ZH 光武·改: HP 4487 ATK 578 INT 257 DEF 307 MDEF 266 SKL 144 | move 4 range 1
- ZH 破邪劍徵: HP 4487 ATK 609 INT 283 DEF 307 MDEF 266 SKL 251 | move 3 range 1
- ZH 光武 (lower class)
- ZH 破魔使 (lower class)
- ZH 戰士 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Regenerate** (Регенерация) | type: assist | cost: 1 | range: 2 | area: Single | cd: 1
  [Support] Active skill. Restores 10% HP to one friendly unit after each battle. Lasts 2 turns.
- [0 (base)] **Sleep** (Сон) | type: mag. dmg | cost: 2 | range: 2 | area: 1 | cd: 3
  [Mag. damage] Deals 0.25x AoE damage to target, removing 3 buffs from it and blocking its next move. (This effect cannot be removed.)
- [1A] **ATK Support (L)** (Поддержка АТК (Б)) | type: passive | cost: 2 | range: - | area: - | cd: -
  [Passive] After the action ends, increases the damage dealt to 2 friendly units within a 2 cell radius by 15%. Immunity to ATK and INT reduction, deactivates active skills. Lasts 1 turn.
- [1C] **Hyakka Ryoran** (Хуакка Руоран) | type: physical damage | cost: 2 | range: 4 | area: line | cd: 5
  [Phys. damage] Attacks all enemies in 3 lanes, dealing 0.36x AoE damage, reducing SKILL by 30%, increasing damage taken by 30%, and inflicting Healing Cancellation: Any healing effect deals damage equal to 30% of the amount healed. Lasts 2 turns.
- [2A] **Sakura Rising** (Полет сакуры) | type: physical damage | cost: 3 | range: on self | area: 2 rings | cd: 5
  [Phys. damage] Attacks all enemies within 2 rings, dealing 0.36x AoE damage, preventing them from healing for 1 turn and inflicting [Bleed]: After moving on your next turn, takes a fixed damage equal to 2x the attacker's ATK. Lasts 2 turns. After this fight, you receive 1 Reiken Arataka effect for every 1 enemy hit (can be obtained up to 2 times).
- [2A] **Strengthen** (Усиление (2)) | type: assist | cost: 1 | range: 3 | area: Single | cd: 1
  [Assist] Active skill. The unit's ATK and INT increase by 20%. Grants immunity to reductions ATK and INT, as well as block active skills. Lasts 2 turns.
- [2C] **ATK Command** (Команда АТК) | type: passive | cost: 2 | range: - | area: - | cd: -
  [Command] All allies within 2 tiles receive +10% ATK and INT.
- [2C] **Windride** (Наездник ветра) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When HP is above 50%, damage taken is reduced by 15%.
- other personal skills (3C / transformed / not slotted):
  - **Ouka Houshin** (Оука Хоусин) | type: physical damage | cost: 2 | range: 5 | area: line | cd: 3
  [Phys. damage] Attacks all enemies in the 1 line, dealing 0.3x AoE damage and applying Bleeding: "At the end of the turn, takes a fixed damage equal to 2x from the attacker's ATK." Lasts 2 turns.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **死鬥** | 被動 | cost 1 | cd None | range None | area None
  [被動]進入戰鬥時，部隊攻擊、技巧提升12%，防禦、魔防降低7%。
- **大喝** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.3倍傷害。戰前驅散敵軍2個強化效果。並使其“攻擊、智力”降低20%，持續1回合。
- **猛撞** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.4倍傷害，並造成[位移]效果:將目標撞開2格，同時使"防禦"降低20%，且無法進行護衛，持續2回合。
- **堅守** | 被動 | cost 1 | cd None | range None | area None
  [被動]進入戰鬥時，防禦提升7%。
- **百花繚亂** | 物理傷害 | cost 2 | cd 5 | range 4格 | area 直線
  [物理傷害]攻擊3條直線上的所有敵軍，造成0.36倍的範圍傷害，並使得敵軍"技巧"降低30%，“遭受傷害”提升30%，獲得[治療反轉]:“所有施加的治療效果變為治療量30%的傷害”，持續2回合。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Elite Infantry, Heavy Infantry, Dark Guard, Barbarian Warrior, Sand Sea Mercenary, Gallant Duelist, Phalanx, Elite Cavalry, Horned Dino, Heavy Cavalry, Bone Dino, Heavensguard, Monk, Exorcist, Zealot, Skeleton Archer
- soldier bonus from hero: HP 20% ATK 35% DEF 25% MDEF 20%
- ZH: 暗黑衛隊, 狂熱者, 天琴親衛, 蠻族勇士, 沙海傭兵, 華鎧決鬥者

## Bonds
- DEF bond partner:  | ATK bond partner: 
- heart bond lv4 (ZH): 破邪劍徵：受到近戰攻擊時，遭受物理傷害降低10%。 / 光武·改：部隊血量低於50%時，遭受傷害降低10%。
- heart bond lv7 (ZH): 破邪劍徵：受到近戰攻擊時，傷害提升10%。 / 光武·改：主動攻擊血量百分比高於自身的部隊時，進入戰鬥後傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Breeze, Clock, Full Moon
- stars PvE/PvP: 3/3
- weapon: Balanced Blade, Blood Sword Hrunting, Demonslayer
- armor: Aeolus' Battle Armor, Giant's Resolve
- helm: Fury of Tyr, Aeneas' Helmet
- accessory: Apex Boots, Swordsmith's Medal
- soldiers: Heavy Infantry, Bone Dino, Zealot

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 物理輸出, 先攻(條件), 易傷, 治療反轉, 3星, 養成度低
- 騎兵物理輸出，殺人疊全屬性。只有 5 顆技能、3 星、戰力 4799。沒有超絕。合作角色。從文字推的，沒在戰鬥裡驗過
