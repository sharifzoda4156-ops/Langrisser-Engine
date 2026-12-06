# Leon / Леон / 利昂

names: Leon | Леон | 利昂
rarity: SP
unit_type: Cavalry / 騎兵
factions: Empire's Honor / 帝國之輝, Strategic Masters / 戰略大師
gender: male
series_part: Л13 | forge(Ковка): forge | SP: SP
forge_weapon_types: sword, lance | forge_armor: heavy
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Epic Knight** — For every 1 cell passed, damage increases by (1,2,3,4)%, DEF increases by (5,10,15,20)%. After an attack, can move another 3 cells.
- ZH: **復歸的青龍** — 技能攜帶無視COST限制。造成傷害提升30%。英雄遭受物理傷害降低30%，主動攻擊時此效果翻倍。移動無視敵軍單位阻擋，攻擊後可以再移動3格，在行動結束時，使自身本回合經過的所有格子獲得2回合的特殊效果[冥火]："當敵軍單位移動至其上，在行動結束時，受到施加者攻擊1倍的[固定傷害]並獲得“造成傷害降低20%”，持續2回合。"
- SP talent EN: **Return of the Blue Dragon** — Ignores skill cost limit. The hero's physical damage is increased by (10,15,20,30)%. Reduces physical damage taken by the hero by (10,15,20,30)%. This effect is doubled during an active attack. Ignores obstacles of enemy units when moving. After an attack can move another 3 cells. After taking an action, all tiles moved this turn receive a special effect [Nether Flame] for 2 turns: When an enemy unit ends its turn on such cell, after taking action it receives [Fixed Damage] equal to 1x ATK and deals 20% less damage for 2 turns. (note: Возвращение Синего дракона)

## Classes (max-level base stats)
- Мастер выпада [cavalry] HP 4369 ATK 620 INT 233 DEF 270 MDEF 251 SKL 130 | range 1 | move 5 (всадник)
  - bond lv4: When a unit's HP is below 70%, damage taken is reduced by 10% when entering combat. | bond lv7: When a unit's HP is below 70%, damage dealt in battle increases by 10%
- Королевский рыцарь [cavalry] HP 4690 ATK 589 INT 233 DEF 281 MDEF 280 SKL 130 | range 1 | move 5 (всадник)
  - bond lv4: When attacked by a unit with a higher % of HP than you, the damage received in battle is reduced by 10%. | bond lv7: When actively attacking enemy that has a higher % of HP than you, damage dealt increases by 10% after entering the battle.
- Синий дракон уничтожения [cavalry] HP 4929 ATK 623 INT 233 DEF 300 MDEF 280 SKL 130 | range 1 | move 5 (всадник)
  - bond lv4: At the beginning of the battle, the damage taken by the unit is reduced by 10%. | bond lv7: When forced into battle by melee attack, damage dealt increases by 10%.
- ZH 湮黯青龍: HP 4929 ATK 623 INT 233 DEF 300 MDEF 280 SKL 130 | move 5 range 1
- ZH 突擊騎士: HP 4369 ATK 620 INT 233 DEF 270 MDEF 251 SKL 130 | move 5 range 1
- ZH 皇家騎士: HP 4690 ATK 589 INT 233 DEF 281 MDEF 280 SKL 130 | move 5 range 1
- ZH 強襲騎士: HP 3676 ATK 503 INT 182 DEF 221 MDEF 209 SKL 76 | move 5 range 1
- ZH 騎士長: HP 3676 ATK 478 INT 182 DEF 228 MDEF 213 SKL 76 | move 5 range 1
- ZH 劍士: HP 3929 ATK 478 INT 199 DEF 247 MDEF 231 SKL 92 | move 3 range 1
- ZH 騎士: HP 3458 ATK 444 INT 167 DEF 212 MDEF 200 SKL 58 | move 5 range 1

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Freeze Strike** (Ледяной удар) | type: mag. dmg | cost: 1 | range: 2 | area: Single | cd: 1
  [Mag. damage] Attacks one enemy, dealing 1.5x damage, with a bonus in battles against lancers.
- [0 (base)] **Shield** (Щит) | type: assist | cost: 1 | range: 3 | area: Single | cd: 1
  [Assist] Active skill. Units' DEF is increased by 20%. Immune to the effects of reducing DEF and MDEF and negative healing debuffs. Lasts 2 turns.
- [1A] **ATK Support (L)** (Поддержка АТК (Б)) | type: passive | cost: 2 | range: - | area: - | cd: -
  [Passive] After the action ends, increases the damage dealt to 2 friendly units within a 2 cell radius by 15%. Immunity to ATK and INT reduction, deactivates active skills. Lasts 1 turn.
- [1B] **DEF Break** (Прорыв ЗАЩ) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Before battle, has a 50% chance to reduce the enemy's DEF by 20%. Lasts 1 turn.
- [1C] **Wind Pressure** (Давление ветра) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] After dealing damage with this unit, deals damage to enemies within a radius of 2 tiles (0.1x hero's ATK). Has a 50% chance to apply a random debuff to each target.
- [2A] **Surprise Attack** (Внезапная атака) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Before initiating a battle, if your SKILL is 2 times more than the enemy's SKILL the next attack will ignore the effect of the enemy's guard. If your SKILL is 3 times more than your opponent's SKILL you can deal direct damage to the hero.
- [2A] **Savage Attack** (Свирепая атака) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 3
  [Physical Damage] Attacks one enemy, dealing 1.2x damage. When this unit is in defensive terrain, applies Stun to enemies before the start of battle. Lasts 1 turn.
- [2B] **Blue Dragon Strike** (Удар синего дракона) | type: physical damage | cost: 3 | range: 1 | area: one target | cd: 5
  [Phys. damage]Attacks one enemy, dealing 1.7x damage. After combat and after performing an action, deals 0.3x AoE damage to all enemies within 1 ring and activates the [Teleport] effect: Enemies hit are teleported to another location on the battlefield and receive a debuff.
- [2B] **Thousand Arrows** (Тысяча стрел) | type: phys. dmg | cost: 2 | range: 3 | area: 3 | cd: 2
  [Phys. damage] Deals 0.3x AoE damage to all enemies within range. Inflicts additional damage to flyers. Removes 1 buff. After an attack, it gives you a chance to move another 3 cells.
- other personal skills (3C / transformed / not slotted):
  - **Imperial Charge** (Имперское нападение) | type: fusion power | cost: 2 | range: on self | area: all | cd: 3
  [Fusion Power] As an active skill, greatly increases the ATK and DEF of all Empire's Honor allies. Before making an attack, gives 5% damage for every 1 square passed (up to a maximum of 15%). Lasts 4 turns. (This effect does not stack with other Fusion Power skills.)

## SP skills (EN)
- **Netherflame Stampede** (Паническое бегство Пламени Пустоты) | type: physical damage | cost: 2 | range: self | area: 2 | cd: 3
  [Physical Damage] Deals 0.33x AoE damage to all enemies within 2 blocks. Also applies "cannot heal" to [infantry] units for 2 turns. After using the skill, a special effect [Void Flame] is applied to all affected blocks for 2 turns.
- **True Blue Dragon Soul** (Истинная душа Синего дракона) | type: passive | cost: 2 | range:  | area:  | cd: 
  [Command] All allied cavalry units receive a 15% increase ATK and INT. They also receive a 10% increase ATK when starting battles against lance soldiers and First Strike when starting battles against infantry units. When Leon has exclusive equipment, all allied cavalry units can move without restrictions on terrain. 
[Passive] For every 1 block moved, the hero's normal attack damage is increased by 6%, up to 30%.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **突擊** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1倍傷害，並使得敵軍“無法被治療”，持續1回合。攻擊前每移動一格，傷害提升20%。（最多提升60%）
- **青龍破陣** | 物理傷害 | cost 3 | cd 5 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.7倍的傷害。戰鬥後，在行動結束時，對自身周圍1圈內的所有敵軍造成0.3倍範圍傷害，並造成[傳送]效果:令命中的敵軍位置發生變化，同時施加隨機的弱化效果。
- **整軍** | 被動 | cost 1 | cd None | range None | area None
  [被動]部隊生命值高於90%時，攻擊、防禦提升10%。
- **破攻** | 被動 | cost 1 | cd None | range None | area None
  [被動]進入戰鬥前，50%的機率使得敵軍的攻擊、智力降低20%，持續1回合。
- **帝國衝鋒** | 超絕強化 | cost 2 | cd 3 | range 自身 | area 全場
  [超絕強化]主動使用，範圍內所有“帝國之輝”友軍，攻防能力大幅提升，攻擊前每移動1格，造成傷害提升5%（最多15%）。持續4回合。（該效果無法和其他的超絕強化技能疊加）
- **千騎** | 物理傷害 | cost 2 | cd 5 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.7倍傷害。戰後，使對方移動力-2，且無法進行護衛，持續2回合，無法被驅散。
- **猛撞** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.4倍傷害，並造成[位移]效果:將目標撞開2格，同時使"防禦"降低20%，且無法進行護衛，持續2回合。
- **氣浪** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動進入戰鬥時，如果部隊生命值大於80%，戰鬥中遭受傷害降低30%。
- **騎士精神** | 支援 | cost 2 | cd 4 | range 自身 | area 單體
  [支援]主動使用，使自身部隊攻擊提升30%，並同時獲得[免疫]、[氣浪]和[增援]效果。持續2回合。使用後可以額外行動3格，可再次攻擊。
- **壓制** | 被動 | cost 1 | cd None | range None | area None
  [被動]當部隊生命百分比高於敵軍時，進入戰鬥時攻擊提升12%。
- **冥火碎踏** | 物理傷害 | cost 2 | cd 3 | range 自身 | area 2格
  [物理傷害]對自身周圍2格內的所有敵軍造成0.33倍範圍傷害，對[步兵]額外施加“無法遭受治療”，持續2回合。技能釋放後使命中的地形獲得2回合的特殊效果[冥火]。
- **青龍的真魂** | 被動 | cost 2 | cd None | range None | area None
  [指揮]全場友軍騎兵部隊攻擊，智力提升15%，與槍兵士兵交戰時攻擊提升10%，主動與步兵英雄戰鬥時先攻。利昂攜帶專屬裝備時，所有友軍騎兵部隊移動不受地形限制。[被動]每移動1格，英雄普通攻擊傷害提升6%，最多提升30%。

## Exclusive equipment
- EN: **Blue dragon carapace** (body) HP 25, DEF 6 — DEF +10%. After taking damage, gain "Movement is not affected by terrain". Lasts 1 turn.
  - unique/forge skill: [Chivalry] lasts +2 rounds. After using this skill, the ATK and INT of all [Cavalry] class allies will increase by 20% and they will gain [Immunity], [Burst] and [Reinforcement] for 2 rounds.
- EN alt: **Blue dragon carapace** (body) HP 437, DEF 65 — DEF +10%. After taking damage, gain 'Movement is not affected by terrain'. Lasts 1 turn.
- ZH: **青龍之胄** (護甲) lv1 {'生命': 25, '防禦': 6} — 天翔游龍: 防禦+2%。受到傷害後，獲得效果“移動不受地形限制”，持續1回合。

## Rune / 鑄紋 skill (ZH)
- **騎士楷模** — [騎士精神]施加的效果持續回合+2，使用後全場友軍騎兵部隊攻擊、智力提升20%，並同時獲得[免疫]、[氣浪]和[增援]效果，持續2回合。

## Soldiers
- EN: Elite Infantry, Warrior, Berserker, Guardian Infantry, Gallant Duelist, Tusk Guardian, Elite Lancer, Elite Cavalry, Horned Dino, Bone Dino, Guardian Cavalry, Royal Cavalry, Scorpio, Mechanical Knight, Flame cavalry, Lesser Imp, Vampire Bat, Angel, War Falcon, Ecliptic Dragon Rider, Jungle chain dancer, Fang subjugator, Mechanical Dragon Knight SP, Jungle Centaur, Griffin Knight SP, Hell Hound SP, Knight of the Royal Guard
- extra in SP: Steelmane Werewolf
- soldier bonus from hero: HP 40% ATK 40% DEF 10% MDEF 10%
- ZH: 鋼鬃狼人, 地獄犬SP, 天使, 皇家騎兵, 狂戰士, 魔蠍, 機械騎士, 金騎士, 華鎧決鬥者, 陽冠戰隼, 烈焰踐行者, 獠牙衛隊, 黯晶龍騎兵, 煉獄魔核, 獠牙懾服者, 密林半人馬, 皇家騎兵SP

## Bonds
- DEF bond partner: Laird | ATK bond partner: Elwin
- this hero is the DEF-bond for: Bernhardt, Lana; ATK-bond for: Laird, Rohga, Werner Dime, Precia
- heart bond lv4 (ZH): 突擊騎士：部隊血量低於70%時，進入戰鬥後遭受傷害降低10%。 / 皇家騎士：被血量百分比高於自身的部隊攻擊時，進入戰鬥後遭受傷害降低10%。 / 湮暗青龍：主動攻擊進入戰鬥時，部隊遭受傷害降低10%。
- heart bond lv7 (ZH): 突擊騎士：部隊血量低於70%時，進入戰鬥後傷害提升10%。 / 皇家騎士：主動攻擊血量百分比高於自身的部隊時，進入戰鬥後傷害提升10%。 / 湮暗青龍：受到近戰攻擊進入戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Rough Sea, Full Moon, Breeze
- stars PvE/PvP: 5/3
- weapon: Seal Guardian, Dragonslayer Gram, Cursed Lance, Balanced Blade
- armor: Leon (exclusive)
- helm: Fury of Tyr, Reaper Breath, Vampire's Mask
- accessory: Slayer's Emblem, Winged Shin Guards, Twilight Star
- soldiers: Guardian Infantry, Mechanical Knight, Angel

## Recommended SP build (bannernews)
- enchant sets: Breeze, Full Moon
- stars PvE/PvP: 4/4
- weapon: Balanced Blade, Seal Guardian, Cursed Lance, Routing Light
- armor: Leon (exclusive)
- helm: Fury of Tyr
- accessory: Swordsmith's Medal
- soldiers: Mechanical Knight, Godlen Knight, Bone Dino, Angel, Steelmane Werewolf

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 超絕(帝國之輝), 指揮(騎兵兵種), 再行動, 再移動, 位移(撞開), 禁護衛, 物理減傷, 固定傷害, 地形效果
- 騎兵物理輸出：攻擊 623 是目前讀過最高，傷害 +30%、物理減傷 30%（主動攻擊時翻倍），攻擊後再移動 3 格並在走過的格子留[冥火]；猛撞把人撞開 2 格並讓他不能護衛。從文字推的，沒在戰鬥裡驗過
