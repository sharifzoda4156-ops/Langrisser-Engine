# Cybele / Сибель / 西布莉

names: Cybele | Сибель | 西布莉
rarity: SSR
unit_type: Infantry / 步兵
factions: Empire's Honor / 帝國之輝, Strategic Masters / 戰略大師, Origin of Light / 光之起源
gender: female
series_part: Т | forge(Ковка): - | SP: -
forge_weapon_types: sword, lance | forge_armor: heavy
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Wild Dragon Tamer** — ATK and DEF increase by (10, 15, 20, 25)%. At the start of combat summons a [Battle Dragon] nearby, which inherits 120% of Cybele's stats. The Battle Dragon has the skills [Smash], [Draconic Resonance], and [Swift Aid]. After the dragon dies you must wait (3, 2, 1, 1) rounds before it can be summoned again at the start of the round. If the Battle Dragon is within 4 tiles of Cybele she attacks first during an active attack and applies a 'Loss of Control' debuff to the enemy for 1 turn before combat (in PVE mode this is replaced by a 'Damage Received +20%' debuff for 1 turn).
- ZH: **荒龍喚馴** — 攻擊、防禦提升10%。戰鬥開始時，在自己身邊召喚1個[戰爪亞龍]，繼承西布莉基礎屬性的120%（[戰爪亞龍]持有技能[猛撞]、[喚主]、[急援]），[戰爪亞龍]死亡後，西布莉需要間隔3回合後，在回合開始時再次召喚[戰爪亞龍]。自身周圍4格若有自身的[戰爪亞龍]，主動攻擊進入戰鬥時，先於敵方進行攻擊，且戰前使目標“失去控制，持續1回合（非競技模式中，該效果替換為‘遭受傷害提升20%’）”。

## Classes (max-level base stats)
-  [sword] HP 4808 ATK 580 INT 258 DEF 290 MDEF 315 SKL 120 | range 1 | move 3 (ходьба)
  - bond lv4: When actively attacking and entering combat, damage received in combat is reduced by 10%. | bond lv7: If a unit's HP is less than 70% damage is increased by 10% in combat.
-  [cavalry] HP 4497 ATK 580 INT 235 DEF 290 MDEF 280 SKL 120 | range 1 | move 5 (всадник)
  - bond lv4: When HP is above 80% the chance of getting a critical hit is reduced by 10%. | bond lv7: When actively attacking and entering combat damage dealt in combat increases by 10%.
- ZH 荒原獸主: HP 4808 ATK 580 INT 258 DEF 290 MDEF 315 SKL 120 | move 3 range 1
- ZH 破陣驍將: HP 4497 ATK 580 INT 235 DEF 290 MDEF 280 SKL 120 | move 5 range 1
- ZH 馭龍鞭刃 (lower class)
- ZH 孤刃騎影 (lower class)
- ZH 獸語者 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Ruthless Hunter** (Безжалостный охотник) | type: physical damage | cost: 2 | range: 1 | area: one target | cd: 2
  [Physical Damage] Attacks one enemy dealing 1.5x damage. After combat causes [Displacement]: knocks the target back 3 tiles. If there are other units or impassable terrain in the knockback path, the Battle Dragon makes 2 additional attacks against the enemy increasing its damage by 20%.
- [0 (base)] **Sun Slash** (Рассечение солнца) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing damage equal to 1.5x. After the battle, restores HP (30% of damage).
- [1A] **Roar** (Рёв) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing damage equal to 1.3x. Removes 2 enemy buffs before battle. In addition, reduces the enemy's ATK and INT by 20%. Lasts 1 turn.
- [1C] **Chivalry** (Рыцарство) | type: assist | cost: 2 | range: Self | area: Single | cd: 4
  [Assist] Active skill. Increases a unit's ATK by 30%. Gives [Explosion] [Reinforcement] and immunity to debuffs. Explosion: When attacking, if the unit's HP is greater than 80%, damage taken is reduced by 30%. Reinforcement: Upon completion of the action, restores 20% of your units' HP. Lasts 2 turns. After casting, you can move another 3 tiles and attack.
- [2A] **DEF Command** (Команда ЗАЩ) | type: passive | cost: 2 | range: - | area: - | cd: -
  [Command] All allies within 2 tiles gain +10% DEF.
- [2A] **Roundabout** (Обход) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When combat is initiated by you, damage dealt increases by 10%. Can move another 2 tiles after the battle. [Activate CD] The CD of this repeat move is 1 turn.
- [2C] **Dragonslash Strike** (Удар драконьего хлыста) | type: physical damage | cost: 3 | range: 2 | area: one target | cd: 5
  [Passive] If the hero and their Battle Dragon are within 4 tiles of each other damage dealt is increased by 20%; both the hero and the dragon cannot be killed in a single hit (can only be triggered once per battle). [Physical Damage] Attacks one enemy dealing 1.7x damage. Before combat removes 3 buffs from the target. If the hero is equipped with melee soldiers they also attack. After combat applies 'Armor Skill Disable' (in PVE this is replaced by 'DEF -25%') to the enemy for 2 turns and the summoned Battle Dragon performs another attack on the target. (This skill is not affected by melee damage reduction.)
- [2C] **Thousand Arrows** (Тысяча стрел) | type: phys. dmg | cost: 2 | range: 3 | area: 3 | cd: 2
  [Phys. damage] Deals 0.3x AoE damage to all enemies within range. Inflicts additional damage to flyers. Removes 1 buff. After an attack, it gives you a chance to move another 3 cells.
- other personal skills (3C / transformed / not slotted):
  - **Onslaught Command** (Команда разорения) | type: active | cost: 1 | range: 4 | area: one target | cd: 4
  [Active] Selects one ally or enemy summoned unit and teleports yourself and the Battle Dragon to the target. The hero, Battle Dragon and the target ally gain 'ATK and INT +20%' for 2 turns. After use the hero can attack again with her remaining mobility.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **氣刃** | 物理傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍傷害。攜帶近戰士兵時，士兵也會同時進行攻擊。（該技能不會受到近戰傷害減免影響）

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Orc, Maid, Orc Berserker, Masked Maid, Jungle chain dancer, Wild Gladiator, Elite Cavalry, Dragoon, Giant Lizard Rider, Fang subjugator, Lesser Imp, Vampire Bat, Ecliptic Dragon Rider, Jungle Centaur, Hell Hound SP, Bone Dino SP, Heavy Cavalry SP, Knight of the Royal Guard
- soldier bonus from hero: HP 25% ATK 40% DEF 20% MDEF 15%
- ZH: 地獄犬SP, 骨犀SP, 荒蠻角鬥士, 獠牙懾服者, 叢林鏈舞者, 巨蜥騎手, 黯晶龍騎兵, 密林半人馬

## Bonds
- heart bond lv4 (ZH): 荒原獸主：主動攻擊進入戰鬥時，部隊遭受傷害降低10%。破陣驍將：部隊血量高於80%時，遭受暴擊率降低10%。
- heart bond lv7 (ZH): 荒原獸主：部隊血量低於70%時，進入戰鬥後傷害提升10%。破陣驍將：主動攻擊進入戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Morning Glory, Full Moon
- stars PvE/PvP: 3/3
- weapon: Seething Scale, Seal Guardian, Routing Light
- armor: Sun Praiser`s Chainmail, Arcane Battlegarb, Aeneas' Armor
- helm: Trueseer's Helm, Fury of Tyr
- accessory: Bloodthirsty Nail, Bell of Hexen Echoes, The Edge of Memories.
- soldiers: Fang subjugator, Giant Lizard Rider, Ecliptic Dragon Rider, Wild Gladiator

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 物理輸出, 召喚物(戰爪亞龍), 先攻(條件), 易傷(對電腦), 3星, 養成度低
- 步兵物理輸出，開場自動帶一隻召喚物[戰爪亞龍]。只有 1 顆技能、3 星、戰力 4765——還沒練。沒有超絕。名字是白的。從文字推的，沒在戰鬥裡驗過
