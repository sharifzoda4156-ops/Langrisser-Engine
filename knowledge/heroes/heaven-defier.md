# Heaven Defier / Непокорная небесам / 輝黯逆命者

names: Heaven Defier | Непокорная небесам | 輝黯逆命者
rarity: LLR
unit_type: Cavalry / 騎兵
factions: Glory of Light / 光輝軍團, Dark Reincarnation / 黑暗輪迴, Langrisser Reincarnation / 夢幻轉生
gender: female
series_part:  | forge(Ковка): - | SP: -
forge_weapon_types: sword, lance | forge_armor: heavy
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Twilight's balance** — ATK and DEF increase by (15, 20, 25, 30)%. At the start of battle, if the hero is a Demon, gain 1 stack of [Lightborne Power]: Normal attack range +1, combat damage multiplier increased by (0.2, 0.2, 0.3, 0.3). If the hero is a different class then unit is not affected by melee damage reduction and gains [Shadowborne Power]: Mobility +1 and HP recovery equal to (8, 10, 15, 15)% of damage dealt when actively attacking and entering combat. [Lightborne Power] and [Shadowborne Power] can accumulate up to 3 stacks and cannot be immuned or removed. After a normal attack hero gains 1 stack of [Lightborne Power]; after using a skill to attack gains 1 stack of [Shadowborne Power]; after the death of an enemy gains 1 stack of the Power they have less of (if the two are tied gains [Lightborne Power]) and the hero can act again if they have already performed an action (if enemy died not during an active attack by this hero, can only be triggered once per turn). Initially, the hero has the ability to avoid death from physical or magical damage once, instead restoring 20% of HP and losing all levels of [Lightborne Power] (for physical damage) or [Shadowborne Power] (for magical damage). When the corresponding Power reaches its maximum again the fatal blow resistance effect is restored.
- ZH: **輝黯定衡** — 攻擊、防禦提升30%。戰鬥開始時若為「魔物」獲得1層[輝之力]：普通攻擊射程+1，英雄戰鬥內傷害倍率提升0.3；反之主動攻擊時部隊不受近戰傷害減免影響且獲得[黯之力]：移動力+1，主動進入戰鬥後恢復造成傷害的15%的生命值（每種[輝黯之力]最大3層，無法免疫，不可驅散）。主動普通攻擊後，獲得1層[輝之力]，技能攻擊後，獲得1層[黯之力]；敵方死亡時，獲得1層較少的[輝黯之力]，若已經行動過，可再次行動（再行動效果每回合僅觸發1次）。初始擁有不會被物理或魔法傷害各致命一擊1次的機會，之後恢復20%生命，並移除所有[輝之力]或[黯之力]（對應[輝黯之力]恢復滿層後可再次觸發）。

## Classes (max-level base stats)
-  [demon] HP 4655 ATK 605 INT 240 DEF 320 MDEF 284 SKL 160 | range 2 | move 4 (ходьба)
  - bond lv4: When a unit's HP is 100%, damage taken is reduced by 10%. | bond lv7: When fighting an enemy with a debuff, damage dealt is increased by 10%.
-  [cavalry] HP 4348 ATK 605 INT 240 DEF 301 MDEF 319 SKL 110 | range 1 | move 5 (парение)
  - bond lv4: When HP is below 70%, damage taken after entering combat is reduced by 10%. | bond lv7: For each tile passed before the attack, the damage dealt increases by 3% (up to a maximum of 15%).
- ZH 魔淵主宰: HP 4655 ATK 605 INT 240 DEF 320 MDEF 284 SKL 160 | move 4 range 2
- ZH 定衡者: HP 4348 ATK 605 INT 240 DEF 301 MDEF 319 SKL 110 | move 5 range 1
- ZH 魔淵統領 (lower class)
- ZH 逆理者 (lower class)
- ZH 臨淵者 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Paradox Divide** (Разделение Парадокса) | type: physical damage | cost: 3 | range: 2 | area: one target | cd: 5
  [Passive] When fighting the demon class enemies all stats except HP are increased by 20%. For each stack of [Lightborne Power] or [Shadowborne Power] damage dealt is increased by 10% (up to 30%). If the hero has 3 stacks of any Power, enemy cannot activate lethal damage resistance effects when hero actively attacking and entering combat (only valid in PvP). [Physical Damage] Attacks one enemy, dealing 1.6x damage. Before combat removes 5 buffs from the target. After combat deals an additional 0.3x AoE damage to the target based on damage dealt in combat and applies a 'Curse of Wounding' (any healing deals 30% of the healing) for 2 turns, which cannot be removed. When using this skill, for each stack of [Lightborne Power] or [Shadowborne Power], the skill's AoE radius increases by 1 tile (up to a maximum of +3 tiles). This skill ignores melee damage reduction and melee soldiers will also attack.
- [0 (base)] **Wind Pressure** (Давление ветра) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] After dealing damage with this unit, deals damage to enemies within a radius of 2 tiles (0.1x hero's ATK). Has a 50% chance to apply a random debuff to each target.
- [1A] **Eye of Scorching Insight** (Око Пламенного Познания) | type: active | cost: 1 | range: self | area: one target | cd: 3
  [Passive] When actively attacking and entering combat, if the enemy's DEF is equal to or higher than their MDEF all damage in that combat will be considered magical. If the hero enters combat with a skill, gain the effect 'When attacked by a skill and enters combat, hero becomes invulnerable to all damage.' This effect cannot be removed and disappears after the hero enters combat while being attacked. [Active] When used, restores 30% of maximum HP. For each stack of [Lightborne Power] or [Shadowborne Power] removes one debuff from herself. After use, hero gains 1 stack of the Power they have less of, allowing to move 3 more tiles and attack again (the number of buff turns on the hero is not reduced).
- [1C] **Twilight Helix** (Сияющая темная спираль) | type: physical damage | cost: 2 | range: 2 | area: one target | cd: 3
  [Passive] With both Powers, if the hero is actively attacking and entering combat, she attack first. After combat, if has both Power, can teleport to any tile within 3 tiles of her current position. [Phys. Damage] Attacks one enemy dealing 1.4x damage. For each stack of [Lightborne Power] or [Shadowborne Power] before combat one debuff is applied to the target. This skill ignores melee damage reduction and melee soldiers will also attack.
- [2A] **ATK Support** (Поддержка АТК) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] After performing an action, the ATK and INT of 1 nearby allied unit are increased by 15%. Give immunity to ATK and INT reduction, deactivates active skills. Lasts 1 turn.
- [2A] **Freeze Strike** (Ледяной удар) | type: mag. dmg | cost: 1 | range: 2 | area: Single | cd: 1
  [Mag. damage] Attacks one enemy, dealing 1.5x damage, with a bonus in battles against lancers.
- [2C] **Thousand Arrows** (Тысяча стрел) | type: phys. dmg | cost: 2 | range: 3 | area: 3 | cd: 2
  [Phys. damage] Deals 0.3x AoE damage to all enemies within range. Inflicts additional damage to flyers. Removes 1 buff. After an attack, it gives you a chance to move another 3 cells.
- [2C] **Shield** (Щит) | type: assist | cost: 1 | range: 3 | area: Single | cd: 1
  [Assist] Active skill. Units' DEF is increased by 20%. Immune to the effects of reducing DEF and MDEF and negative healing debuffs. Lasts 2 turns.
- other personal skills (3C / transformed / not slotted):
  - **Abyssal Calling** (Зов Бездны) | type: fusion power | cost: 1 | range:  | area:  | cd: 
  [Passive] After performing the first action or the death of any unit increases the offensive and defensive capabilities of all 'demon' allies and also grants the following effects: when actively attacking and entering combat damage dealt is increased by 15%; troops ignore class disadvantages. Lasts 4 turns.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **輝黯螺旋** | 物理傷害 | cost 2 | cd 3 | range 2格 | area 單體
  [被動]同時擁有2種[輝黯之力]時，主動攻擊進入戰鬥先於敵方進行攻擊，戰後可以使自身部隊傳送到3格範圍內任意的一個格子上。[物理傷害]攻擊單個敵軍，對其造成1.4倍傷害，每擁有1層[輝黯之力]時，戰前對目標施加1個隨機弱化效果（該技能不受近戰傷害減免影響，攜帶近戰士兵時，士兵也會同時進行攻擊）。
- **逆理之斬淵** | 物理傷害 | cost 3 | cd 5 | range 2格 | area 單體
  [被動]與「魔物」交戰時，除生命外，全屬性提升20%；每層[輝黯之力]，使自身造成傷害提升10%(最大提升30%)，擁有3層[輝黯之力]時，主動攻擊進入戰鬥時目標無法觸發[抵擋致命傷害]的效果（無法[抵擋致命傷害]的效果只在競技模式中生效）。[物理傷害]攻擊單個敵軍，造成1.6倍傷害，戰前驅散目標5個強化效果，戰後對目標造成0.3倍的範圍傷害並施加[傷口詛咒]：“被施加的治療轉變為治療量30%的傷害”，不可驅散，持續2回合。使用技能時每有1層[輝黯之力]，戰後範圍傷害的範圍+1，最大+3（該技能不受近戰傷害減免影響，攜帶近戰士兵時，士兵也會同時進行攻擊）。
- **壓制** | 被動 | cost 1 | cd None | range None | area None
  [被動]當部隊生命百分比高於敵軍時，進入戰鬥時攻擊提升12%。
- **魔淵的呼喚** | 被動 | cost 1 | cd None | range None | area None
  [被動]首次行動結束或任意單位死亡時，使自身以及全場範圍內所有友方「魔物」攻防能力大幅提升，主動攻擊進入戰鬥，造成傷害提升15%；部隊無視兵種克制，持續4回合（該效果無法和其他的超絕強化技能疊加）。
- **整軍** | 被動 | cost 1 | cd None | range None | area None
  [被動]部隊生命值高於90%時，攻擊、防禦提升10%。
- **攻擊大應援** | 被動 | cost 2 | cd None | range None | area None
  [被動]行動結束時，自身2格範圍內的2個其他友軍“造成傷害”提升15%，同時免疫“攻擊、智力降低”、“無法使用主動技能”，持續1回合。
- **灼識之眼** | 主動 | cost 1 | cd 3 | range 自身 | area 單體
  [被動]主動攻擊進入戰鬥時若敵軍防禦大於等於魔防，本次戰鬥造成魔法傷害；使用技能攻擊進入戰鬥後額外獲得“被技能攻擊進入戰鬥時，免疫所有傷害”，不可驅散，被攻擊進入戰鬥後移除。[主動]主動使用，恢復自身30%的最大生命值，每有1層[輝黯之力]驅散1個弱化效果。使用技能後，補充1層較少的[輝黯之力]，並且身上攜帶的強化效果回合數不會減少，可以再行動3格，可再次攻擊。
- **突擊** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1倍傷害，並使得敵軍“無法被治療”，持續1回合。攻擊前每移動一格，傷害提升20%。（最多提升60%）
- **千騎** | 物理傷害 | cost 2 | cd 5 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.7倍傷害。戰後，使對方移動力-2，且無法進行護衛，持續2回合，無法被驅散。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Skeleton Archer, Spider Demon Elf, Mist Spirit, Steelmane Werewolf, Hell core, Horned Dino, Dragoon, Bone Dino, Giant Lizard Rider, Jungle Centaur, Lesser Imp, Vampire Bat, Ecliptic Dragon Rider, Black Pegasus Knight, Witch, Sorceress, Giant Insect Demon, Knight of the Royal Guard
- soldier bonus from hero: HP 35% ATK 40% DEF 20% MDEF 15%
- ZH: 蛛魔精靈, 煉獄魔核, 巨蜥騎手, 黯晶龍騎兵, 鋼鬃狼人, 龍騎兵, 黑天馬騎士, 密林半人馬, 魔蟲巨衛, 魔女, 吸血蝙蝠SP, 迷霧幽魂SP, 蛛魔精靈SP, 魔女SP, 吸血蝙蝠

## Bonds
- heart bond lv4 (ZH): 魔淵主宰：部隊血量100%時，遭受傷害降低10%。定衡者：部隊血量低於70%時，進入戰鬥後遭受傷害降低10%。
- heart bond lv7 (ZH): 魔淵主宰：與具有“弱化效果”的部隊戰鬥時，傷害提升10%。定衡者：攻擊前每移動1格，傷害提升3%。（上限15%）
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Morning Glory
- stars PvE/PvP: 6/6
- weapon: Seething Scale, Balanced Blade, Routing Light
- armor: Tiamat's Blessing, Forbidden Defender's Armor
- helm: Fury of Tyr
- accessory: Swordsmith's Medal, Bloodthirsty Nail, Bond of Arashi, Mastermind's Insight
- soldiers: Steelmane Werewolf, Jungle Centaur, Giant Lizard Rider, Sorceress SP

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 超絕(魔物兵種), 再行動, 先手, 傳送, 驅散強化, 禁療/治療轉傷害, 免死, 物轉魔傷, 層數機制
- 物理輸出，靠[輝之力]／[黯之力]兩種層數運作：普攻疊輝、技能疊黯、殺敵可再行動；逆理之斬淵驅散 5 個強化並讓目標被補血反而受傷；灼識之眼可回血、再行動。物理與魔法致命傷各擋一次。從文字推的，沒在戰鬥裡驗過
