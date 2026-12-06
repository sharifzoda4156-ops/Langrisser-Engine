# Ora / Ора / 奧拉

names: Ora | Ора | 奧拉
rarity: SSR
unit_type: Demon / 魔物
factions: Origin of Light / 光之起源, Meteor Strike / 流星直擊, Mythical Realm / 超凡領域
gender: female
series_part: Т | forge(Ковка): - | SP: -
forge_weapon_types: sword, lance | forge_armor: heavy
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Wild Law** — ATK and DEF increase by (10, 15, 20, 25)%. Ora has various combat stances. If her class is a demon at the start of combat, she gains the [Defense] stance; otherwise she gains the [Support] stance. At the end of the action she can select and switch to any other stance. Stances cannot be immune or removed. [Defense]: When any ally is attacked Ora deals a fixed damage equal to 1x ATK to all enemies within 2 tiles around her. [Support]: After taking damage from an attack, she restores HP to all allies within 2 tiles equal to 30% of their lost HP. [Intimidation]: When actively attacking an enemy with no other allies nearby (within a 1-tile radius) stuns them for 1 turn after the battle (this skill has a 2-turn cooldown). [Hunt]: After actively dealing damage, at the end of the action deals 0.12x AoE damage to a random enemy within 2 tiles, repeating 4 times. When entering any stance gain [Instinct]: Mobility +1, Damage Dealt +6%. Can stack up to 5 times, lasts 2 turns and cannot be removed.
- ZH: **野性法則** — 攻擊、防禦提升10%。奧拉擁有不同戰姿，戰鬥開始時若為「魔物」，則處於[守御]，反之處於[哺濟]。行動結束時可以選擇切換為任意其他戰姿。戰姿無法免疫，不可驅散。[守御]：任意一名友軍被敵軍攻擊後，對周圍2格範圍所有敵軍造成自身攻擊1倍的[固定傷害]（該效果無法免疫）；[哺濟]：被攻擊受到傷害後，恢復周圍2格範圍所有友軍30%已損失生命值；[威嚇]：主動對周圍1格沒有其他友軍的目標造成傷害後，使其“眩暈”1回合；（[觸發冷卻]該效果需要間隔2回合才能再次觸發）[狩襲]：主動造成傷害行動結束時，對周圍2格範圍內隨機1個敵軍造成0.12倍範圍傷害，重複4次。觸發戰姿效果時獲得[本能]：移動力+1，造成傷害提升6%，可疊加，最多5層，持續2回合，不可驅散。

## Classes (max-level base stats)
-  [demon] HP 4790 ATK 592 INT 245 DEF 355 MDEF 280 SKL 155 | range 1 | move 4 (ходьба)
  - bond lv4: When a unit's HP is below 70%, damage taken in battle is reduced by 10%. | bond lv7: When fighting enemies with the debuff damage dealt is increased by 10%.
-  [cavalry] HP 4790 ATK 592 INT 245 DEF 316 MDEF 291 SKL 130 | range 1 | move 5 (всадник)
  - bond lv4: When a unit's HP is 100% damage taken in battle is reduced by 10%. | bond lv7: When unit is engaged in battle damage dealt is increased by 10%.
- ZH 森羅霸主: HP 4790 ATK 592 INT 245 DEF 355 MDEF 280 SKL 155 | move 4 range 1
- ZH 千峰怒神: HP 4790 ATK 592 INT 245 DEF 316 MDEF 291 SKL 130 | move 5 range 1
- ZH 山林守望 (lower class)
- ZH 巖鎧戰獸 (lower class)
- ZH 血手仔熊 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Path to Survival** (Путь к выживанию) | type: active | cost: 2 | range: - | area: - | cd: -
  Depending on the current combat stance this skill changes to another active skill. The cooldown of this skill inherits the cooldown of the skill currently in use. [Defense] or [Support]: The skill changes to [Stabilization]: [Assist] reduces damage taken by allies within the damage radius by 15%, lasts 2 turns, and grants 2 stacks of [Stabilization]: 'Immunity to next debuff', can stack up to 2 times and cannot be dispelled. [Intimidation] or [Hunt]: The skill changes to [Crush]: [Phys. Damage] Deals 0.3x AoE damage to all enemies within a 2-tile radius and applies the 'Reflects 20% of damage taken when entering combat' buff to the unit for 3 turns.
- [0 (base)] **Regenerate** (Регенерация) | type: assist | cost: 1 | range: 2 | area: Single | cd: 1
  [Support] Active skill. Restores 10% HP to one friendly unit after each battle. Lasts 2 turns.
- [1A] **Roar** (Рёв) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing damage equal to 1.3x. Removes 2 enemy buffs before battle. In addition, reduces the enemy's ATK and INT by 20%. Lasts 1 turn.
- [1C] **Surprise Attack** (Внезапная атака) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Before initiating a battle, if your SKILL is 2 times more than the enemy's SKILL the next attack will ignore the effect of the enemy's guard. If your SKILL is 3 times more than your opponent's SKILL you can deal direct damage to the hero.
- [2A] **Holy Dragon Breath** (Дыхание священного дракона) | type: mag. dmg | cost: 2 | range: 5 | area: Straight line | cd: 5
  [Mag. damage] Attacks all enemies in 3 straight lines, dealing 0.36x AoE damage. Particularly effective against [demons]. Also removes 1 buff
- [2A] **ATK Support** (Поддержка АТК) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] After performing an action, the ATK and INT of 1 nearby allied unit are increased by 15%. Give immunity to ATK and INT reduction, deactivates active skills. Lasts 1 turn.
- [2C] **Absolute Hunt - Obliteration** (Абсолютная охота - Истребление) | type: physical damage | cost: 3 | range: 1 | area: one target | cd: 5
  [Passive] At the start of the turn if [Instinct] has 5 stacks refreshes the cooldowns of all skills. [Physical Damage] Attacks one enemy dealing 1.6x damage. If the enemy is killed applies 2 debuffs to the nearest enemy: 'damage dealt reduced by 30%' and 'damage taken increased by 20%' for 1 turn. Otherwise restores 15% of maximum HP. For each stack of [Instinct] this damage is increased by 6%; If the enemy is killed the number of targets affected by debuffs increases by 1; if the enemy is not killed the amount of HP restored is doubled.
- [2C] **Thousand Arrows** (Тысяча стрел) | type: phys. dmg | cost: 2 | range: 3 | area: 3 | cd: 2
  [Phys. damage] Deals 0.3x AoE damage to all enemies within range. Inflicts additional damage to flyers. Removes 1 buff. After an attack, it gives you a chance to move another 3 cells.
- other personal skills (3C / transformed / not slotted):
  - **Wild Blast** (Дикий взрыв) | type: active | cost: 1 | range: self | area: one target | cd: 4
  [Passive] Gain 1 stack of [Instinct] when switching stances. When gaining [Instinct] also gains [Shield]: Can block damage equal to 10% of the unit's maximum HP (stacks up to 3 times, for a maximum of 30% shield). When [Instinct] has 3 or more stacks unit does not die when receiving a fatal damage, but instead recovers 20% of HP (can only be triggered once per battle). [Active] Improves all stances. Cannot be immune, cannot be removed and is removed after 3 attacks. After using this skill unit can move an additional 3 tiles and attack again. The number of buff turns is not reduced. [Improved Defense]: Steals an additional buff when triggered. [Improved Support]: Removes 2 debuffs when triggered. [Improved Intimidation]: Applies 2 debuffs. [Improved Hunt]: When triggered, converts 1 buff to a debuff.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **野性迸發** | 主動 | cost 1 | cd 4 | range 自身 | area 單體
  [被動]切換戰姿時獲得1層[本能]，獲得[本能]時自身獲得[護盾]：可以抵擋部隊最大生命10%的傷害，不可驅散，最高不超過最大生命的30%。若擁有不少於3層[本能]時遭受致命傷害不會死亡，並恢復20%生命。（每場戰鬥最多觸發1次）[主動]強化自身所有戰姿，戰姿強化效果無法免疫，不可驅散，被攻擊受到3次傷害後移除。使用此技能後可額外行動3格，可再次攻擊，並且身上攜帶的強化效果回合數不會減少。戰姿強化效果：[強化守御]：觸發時偷取1個強化效果；[強化哺濟]：觸發時先驅散2個弱化效果；[強化威嚇]：觸發時先施加2個隨機弱化效果；[強化狩襲]：觸發時額外使目標1個強化效果轉為隨機弱化效果。
- **大喝** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.3倍傷害。戰前驅散敵軍2個強化效果。並使其“攻擊、智力”降低20%，持續1回合。
- **氣浪** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動進入戰鬥時，如果部隊生命值大於80%，戰鬥中遭受傷害降低30%。
- **千騎** | 物理傷害 | cost 2 | cd 5 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.7倍傷害。戰後，使對方移動力-2，且無法進行護衛，持續2回合，無法被驅散。
- **生存之道** | 主動 | cost 2 | cd None | range None | area None
  [主動]根據當前戰姿，會變為不同的主動技能，本技能冷卻時間繼承使用的技能冷卻時間：[威嚇]或[狩襲]戰姿：[碎擊]：[物理傷害]對自身周圍2格範圍內所有敵軍造成0.3倍範圍傷害，自身獲得“進入戰鬥時反彈部隊受到傷害的20%”，持續3回合。[守御]或[哺濟]戰姿：[穩固]：[支援]使得範圍內多個部隊遭受傷害降低15%，持續2回合，並施加2層[穩固]：“免疫下1個遭受的弱化效果”，可疊加，最多2層，不可驅散。
- **斬陽** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍傷害。戰鬥後，恢復傷害數值30%的生命。
- **劍氣** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動戰鬥後，對自身周圍1圈的所有敵軍造成0.1倍範圍傷害。
- **攻擊大應援** | 被動 | cost 2 | cd None | range None | area None
  [被動]行動結束時，自身2格範圍內的2個其他友軍“造成傷害”提升15%，同時免疫“攻擊、智力降低”、“無法使用主動技能”，持續1回合。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Skeleton Warrior, Skeleton Knight, Steelmane Werewolf, Pact golem, Rock Golem, Stone Colossus, Treant Guard, Horned Dino, Bone Dino, Hell Hound, Jungle Centaur, Lesser Imp, Vampire Bat, Ashen Defender, Steel Wing Warrior SP
- soldier bonus from hero: HP 30% ATK 35% DEF 20% MDEF 15%
- ZH: 鋼鬃狼人, 契約魔像, 密林半人馬, 地獄犬, 樹人守衛, 吸血蝙蝠

## Bonds
- heart bond lv4 (ZH): 森羅霸主：部隊血量低於70%時，進入戰鬥後遭受傷害降低10%。千峰怒神：部隊血量100%時，遭受傷害降低10%。
- heart bond lv7 (ZH): 森羅霸主：與具有“弱化效果"的部隊戰鬥時，傷害提升10%。千峰怒神：受到攻擊進入戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Сталегривый оборотень [ru], Контрактная Тень [ru], Страж-энт SP [ru], Адский пес SP [ru]
- stars PvE/PvP: 3/3
- weapon: Scarlet Reaper, Ragnarok
- armor: Demonic Cuirass of Ruin, Flame Spirit Robe, Forbidden Defender's Armor
- helm: Fury of Tyr, Aeneas' Helmet, Star crown
- accessory: Bloodthirsty Nail, Swordsmith's Medal, Holy Ark, Winged Shin Guards
- soldiers: Steelmane Werewolf, Pact golem, Treant Guard SP, Hell Hound SP

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 姿態切換(四種), 固定傷害(反制), 被打回友軍血, 眩暈(條件), 護盾, 不死一次(條件), 再行動, 3星, 養成度低
- 魔物，四種戰姿切換（守御＝友軍被打就燒敵人、哺濟＝被打就幫友軍回血、威嚇＝暈人、狩襲＝追加範圍傷害），偏坦的多功能角色。3 星、戰力 5015。沒有超絕。名字是白的。從文字推的，沒在戰鬥裡驗過
