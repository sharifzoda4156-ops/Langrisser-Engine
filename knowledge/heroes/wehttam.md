# Wehttam / Ютем / 維坦

names: Wehttam | Ютем | 維坦
rarity: SSR
unit_type: Flier / 飛兵
factions: Protagonist Halo / 主角光環, Dark Reincarnation / 黑暗輪迴, Mythical Realm / 超凡領域
gender: male
series_part: М3 | forge(Ковка): forge | SP: -
forge_weapon_types: lance, axe | forge_armor: light
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **The end of the Ouse** — After entering battle, ATK, DEF and damage dealt increase by (5,8,11,15)%. After taking the action, the duration of all debuffs is reduced by another 1 turn. When an enemy dies, (1,2,2,3) other random enemies receive [Despair]: Passive skills are disabled, and the Guardian effect does not work against Wehttam's attacks. Lasts 2 turns.
- ZH: **羈絆的終末** — 進入戰鬥時，攻擊、防禦、造成傷害提升15%。行動結束時，所有的弱化效果持續時間額外減少1回合。敵軍死亡時，使隨機3名其他敵軍獲得[絕望]：被動技能失效，受到維坦的攻擊時無法被護衛，持續2回合。

## Classes (max-level base stats)
- Крылатый генерал [fly] HP 4411 ATK 614 INT 235 DEF 337 MDEF 305 SKL 162 | range 1 | move 5 (полет)
  - bond lv4: When attacking and entering battle, the damage taken by unit is reduced by 10%. | bond lv7: When a unit's HP is below 70%, damage dealt in battle increases by 10%
- Вестник Хаоса [demon] HP 5059 ATK 614 INT 235 DEF 388 MDEF 253 SKL 164 | range 1 | move 3 (ходьба)
  - bond lv4: While in the [Danger Zone], the chance to get critical hit is reduced by 10%. | bond lv7: When HP is above 80%, damage dealt increases by 10% after entering battle.
- ZH 魔翼鬥將: HP 4411 ATK 614 INT 235 DEF 337 MDEF 305 SKL 162 | move 5 range 1
- ZH 混沌代行者: HP 5059 ATK 614 INT 235 DEF 388 MDEF 252 SKL 162 | move 3 range 1
- ZH 邪心龍使 (lower class)
- ZH 混沌裂影 (lower class)
- ZH 暗之子 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Wind Pressure** (Давление ветра) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] After dealing damage with this unit, deals damage to enemies within a radius of 2 tiles (0.1x hero's ATK). Has a 50% chance to apply a random debuff to each target.
- [0 (base)] **Sun Slash** (Рассечение солнца) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing damage equal to 1.5x. After the battle, restores HP (30% of damage).
- [1A] **Power Stab** (Мощный удар) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing 1.5x damage. Before the battle, applies the [Power Stab] effect: Replaces ATK with 1.6x DEF. Lasts 2 turns
- [1C] **DEF Command** (Команда ЗАЩ) | type: passive | cost: 2 | range: - | area: - | cd: -
  [Command] All allies within 2 tiles gain +10% DEF.
- [2A] **Shadow of Alhazard** (Тень Альхазарда) | type: physical damage | cost: 3 | range: 2 | area: 3 | cd: 7
  [Passive] In battle with holy units, ATK, DEF and MDEF increase by 15% (by 60% if the hero type is demon). [Phys. damage] Deals 0.15x AoE damage to all enemies within 3 tiles of the target and summons "Shadow of Alhazard". Also increases the unit's ATK by 20% and gives [Immunity]. Lasts 2 turns. After use, the unit can move another 3 tiles and attack again.
- [2A] **Onrush** (Натиск) | type: mag. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing 1.5x damage. Before the battle, the unit's DEF and MDEF increase by 30%.
- [2C] **Annihilation** (Уничтожение) | type: physical damage | cost: 2 | range: 1 | area: one target | cd: 5
  [Phys. damage] Attacks one enemy, dealing 1.8x damage. Before the battle, removes 5 buffs from the enemy. Also, all healing done by the target is converted into damage equal to 50% of the original healing. Lasts 2 turns. Impossible to remove.
- [2C] **The Demon Dragon's Grievance** (Беды демона-дракона) | type: physical damage | cost: 2 | range: on self | area: 2 | cd: 5
  [Phys. Damage] Deals 0.33x AoE damage to all enemies within 2 tiles and prevents them from healing or activating the Guardian effect for 2 turns. After an attack, can move another 3 cells.
- other personal skills (3C / transformed / not slotted):
  - **Shadow Step** (Перемещение в тени) | type: active | cost: 1 | range: all | area: one target | cd: 4
  [Active] When used, selects an enemy with less than 100% HP and teleports to them. If "Shadow of Alhazard" is within a 3-cell radius or an enemy unit with the [Despair] effect is within a 1-cell radius, then can make a second action. (After using this skill, the number of turns for applied buffs is retained after the action is performed).

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **氣刃** | 物理傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍傷害。攜帶近戰士兵時，士兵也會同時進行攻擊。（該技能不會受到近戰傷害減免影響）
- **阿魯哈薩特之影** | 物理傷害 | cost 3 | cd 7 | range 2格 | area 3格
  [被動]對戰“僧侶”部隊時，英雄攻擊、防禦、魔防提升15%，自身英雄兵種為“魔物”時，該效果提升為60%。[物理傷害]對指定位置3格範圍內所有敵軍造成0.15倍範圍傷害，並召喚阿魯哈薩特之影。同時使自身部隊攻擊提升20%，並獲得[免疫]效果，持續2回合，使用後可以額外行動3格，可再次攻擊。
- **壓制** | 被動 | cost 1 | cd None | range None | area None
  [被動]當部隊生命百分比高於敵軍時，進入戰鬥時攻擊提升12%。
- **攻擊指揮** | 被動 | cost 2 | cd None | range None | area None
  [指揮]周圍2格以內的所有友軍攻擊、智力提升10%。
- **暗影躍遷** | 主動 | cost 1 | cd 4 | range 全場 | area 單體
  [主動]主動使用，選擇並傳送至生命百分比低於100%的敵軍相鄰位置，如果自身3格範圍內有“阿魯哈薩特之影”或相鄰1格有敵軍擁有[絕望]，則可再次行動。（使用此技能後，在行動結束時身上攜帶的強化效果回合數不會減少）
- **黯滅** | 物理傷害 | cost 2 | cd 5 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.8倍傷害。戰前驅散敵軍5個強化效果。並使其“所有被施加的治療效果變為治療量50%的傷害”，持續2回合。該效果無法被驅散。
- **雷光** | 物理傷害 | cost 2 | cd 3 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍的戰鬥傷害。成功消滅敵軍時，該技能的冷卻時間減少3。
- **禦風** | 被動 | cost 1 | cd None | range None | area None
  [被動]生命大於50%進入戰鬥時，遭受所有傷害降低15%。
- **魔龍的怨號** | 物理傷害 | cost 2 | cd 5 | range 自身 | area 2格
  [物理傷害]對自身周圍2格內的敵軍造成0.33倍的範圍傷害，並使得命中目標“無法受到治療”，“無法護衛”，持續2回合。攻擊後可再移動3格。

## Exclusive equipment
- EN: **Demon overlord** (helm) HP 25, MDEF 5 — HP +10%, When entering the battle, if the target has [Despair], the damage dealt by the hero will be increased by 10%, and if a skill is used, the cooldown time of the skill will be -1.
  - unique/forge skill: When Wehttam is within a radius of 3 tiles from summoned [Shadow of Alhazard], then when he dies, deals 0.15x AoE damage to enemies in a radius of 3 tiles and applies [Despair] to them. If Wehttam is outside a radius of 3 tiles from the sword, then at the end of its action the sword can teleport within a radius of 2 tiles from it
- EN alt: **Demon overlord** (hat) HP 437, MDEF 59 — Life +10%, When entering the battle, if the target has [Despair], the damage dealt by the hero will be increased by 10%, and if a skill is used, the cooldown time of the skill will be -1.
- ZH: **梟魔魁首** (頭盔) lv1 {'生命': 25, '魔防': 5} — 永暗統攝: 生命+2%。進入戰鬥時若目標擁有[絕望]，英雄造成傷害提升10%，若使用技能，則該技能冷卻時間-1。

## Rune / 鑄紋 skill (ZH)
- **魔影殘響** — “阿魯哈薩特之影”周圍3格範圍內若有召喚者，其死亡時對3格範圍內敵軍造成0.15倍範圍傷害，並施加“絕望”；反之行動結束時可以選擇傳送到其周圍2格。

## Soldiers
- EN: Orc, Orc Berserker, Barbarian Warrior, Elite Cavalry, Heavy Cavalry, Hell Hound, Lesser Imp, Vampire Bat, Gargoyle, Skeleton Warrior, Skeleton Knight, Steelmane Werewolf, Pact golem, Ecliptic Dragon Rider, Jungle chain dancer, Wild Gladiator
- soldier bonus from hero: HP 35% ATK 35% DEF 15% MDEF 15%
- ZH: 石像鬼, 地獄犬, 鋼鬃狼人, 蠻族勇士, 契約魔像, 黯晶龍騎兵, 煉獄魔核, 荒蠻角鬥士

## Bonds
- DEF bond partner: Bozel | ATK bond partner: Zerida
- heart bond lv4 (ZH): 混沌代行者：自身處於危險範圍內，遭受暴擊率降低10%。 / 魔翼鬥將：主動攻擊進入戰鬥時，部隊遭受傷害降低10%。
- heart bond lv7 (ZH): 混沌代行者：部隊血量高於80%時，戰鬥中造成傷害提升10%。 / 魔翼鬥將：部隊血量低於70%時，進入戰鬥後傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Full Moon, Clock, Breeze
- stars PvE/PvP: 4/4
- weapon: Demonslayer, Seal Guardian, Scarlet Reaper, Ragnarok
- armor: Aeolus' Battle Armor, Forbidden Defender's Armor, Last Rites
- helm: Fury of Tyr, Aeneas' Helmet, King's Crown, Njord's Feathered Crown
- accessory: Judge Talisman
- soldiers: Barbarian Warrior, Vampire Bat, Gargoyle, Steelmane Werewolf

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 物理輸出, 全場傳送, 再行動, 召喚物, 被動失效, 無視護衛(條件), 驅散強化, 治療反轉, 禁療, 禁護衛, 免疫(自身), 對僧侶加成
- 飛兵物理輸出、收殘血的刺客型：攻擊 614 是目前讀過的 SSR 最高。暗影躍遷全場傳送到任何一個不是滿血的敵人旁邊，條件滿足就再行動；每殺一隻讓 3 個敵人被動失效、對他無法護衛。3C 冷卻 7 回合。有超凡領域的關鍵字（吃得到伊索爾德的超絕），自己沒有超絕。從文字推的，沒在戰鬥裡驗過
