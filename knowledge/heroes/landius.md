# Landius / Лэндиус / 蘭迪烏斯

names: Landius | Лэндиус | 蘭迪烏斯
rarity: SP
unit_type: Cavalry / 騎兵
factions: Protagonist Halo / 主角光環, Yeless Legends / 傳說彼端
gender: male
series_part: Л45 | forge(Ковка): forge | SP: SP
forge_weapon_types: sword, axe | forge_armor: heavy
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Single will** — After performing the action, increases ATK by (10,13,16,20)% and adds (5,8,11,15)% ATK to DEF and MDEF if there is an ally within the radius of (1,2,2,3) cells. Lasts 1 turn. When forced into battle by a ranged attack, reduces damage taken by (10,14,16,20)% and counterattack within a 2 cell radius.
- ZH: **魔導聖壁** — 技能攜帶無視COST限制。攻擊提升20%，並將攻擊的15%增加到防禦和魔防上。受到致命傷害時不會死亡，之後生命值恢復50%，該效果每場戰鬥最多觸發1次。行動結束時若周圍3格範圍內存在友軍，自身獲得1層[榮耀共鳴]：“遭受遠端傷害降低10%，被攻擊進入戰鬥時反彈部隊受到傷害的10%”，可累積3層，持續2回合。
- SP talent EN: **Magic Holy Barrier** — No skill cost limit. ATK increases by (10, 13, 16, 20)% and adds (5, 8, 11, 15)% of ATK to DEF and MDEF. Does not die when receiving fatal damage, instead restores (20, 30, 40, 50)% of HP. Can only trigger once per battle. At the end of the action, if there is an ally within 3 tiles, gains 1 layer of [Glory Resonance]: 'Received ranged damage is reduced by 10% and reflects 10% of received damage when attacked and entered battle'. Can be stacked up to 3 times, lasts 2 turns. (note: Волшебный Святой барьер)

## Classes (max-level base stats)
- Главнокомандующий [lance] HP 5344 ATK 534 INT 247 DEF 341 MDEF 211 SKL 118 | range 1 | move 3 (ходьба)
  - bond lv4: When a unit's HP is below 70%, damage taken is reduced by 10% when entering combat. | bond lv7: When a unit's HP is below 70%, damage dealt in battle increases by 10%
- Королевский рыцарь [cavalry] HP 5032 ATK 563 INT 247 DEF 295 MDEF 265 SKL 132 | range 1 | move 5 (всадник)
  - bond lv4: When forced into battle, physical damage taken is reduced by 10%. | bond lv7: When actively attacking and entering battle, damage dealt increases by 10%.
- ZH 魔能聖騎: HP 5494 ATK 581 INT 247 DEF 330 MDEF 267 SKL 135 | move 5 range 1
- ZH 大元帥: HP 5344 ATK 534 INT 247 DEF 341 MDEF 211 SKL 118 | move 3 range 1
- ZH 皇家騎士: HP 5032 ATK 563 INT 247 DEF 295 MDEF 265 SKL 132 | move 5 range 1
- ZH 將軍 (lower class)
- ZH 騎士長 (lower class)
- ZH 劍士 (lower class)
- ZH 騎士: HP 339 ATK 53 INT 26 DEF 26 MDEF 23 SKL 28 | move 5 range 1

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Smash** (Погром) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. Damage] Attacks an enemy unit, dealing 1.4x damage and applying [displacement]: Pushes the target back 2 squares, reducing their DEF by 20% and preventing them from using the Guard effect for 2 turns.
- [0 (base)] **Demolish** (Разрушение) | type: mag. dmg | cost: 2 | range: 3 | area: 3 | cd: 3
  [Magic Damage] Increases crit by 15%. Deals 0.3x damage to enemies around and dispels 1 buff. Effective against [Demons].
- [1A] **Frontal Assault** (Фронтальный штурм) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 5
  [Phys. damage] Attacks one enemy, dealing 1.7x damage. Before entering battle, adds 20% ATK to DEF and disables all enemy passive skills. Lasts 2 turns. (The effect cannot be removed.)
- [1B] **Backbreaker** (Крепкий орешек) | type: phys. dmg | cost: 1 | range: 1 | area: Single | cd: 1
  [Phys. damage] When attacking a single enemy, the damage increases by 1.2. If this attack is not guarded, it will apply [displacement] after combat. Displace an enemy to an empty cell behind you.
- [1C] **Roar** (Рёв) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing damage equal to 1.3x. Removes 2 enemy buffs before battle. In addition, reduces the enemy's ATK and INT by 20%. Lasts 1 turn.
- [2A] **Forget** (Забвение) | type: mag. dmg | cost: 2 | range: 3 | area: 3 | cd: 3
  [Mag. damage] Attacks multiple enemies within range, dealing 0.3x AoE damage. Deactivates all enemy passive skills. Lasts 2 turns
- [2A] **Ninjutsu** (Ниндзюцу) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] All passable terrain is treated as "Plains". If the terrain increases DEF, ATK increases by the same amount.
- [2B] **Tranquility** (Спокойствие) | type: active | cost: 2 | range: on self | area: one target | cd: 2
  [Passive] Receives attacks from allied units within 1 cell. [Command] Reduces the chance of getting a critical hit by 30% and damage from ranged attacks by 15% for friendly units within a radius of 2 cells. [Active] The range of the guard's effect increases to 2 cells, and the range of the command's effect increases to 3 cells. Lasts 2 turns.
- [2B] **Peace of Mind** (Душевное равновесие) | type: active | cost: 3 | range: on self | area: one target | cd: 3
  [Passive] Takes all attacks instead of allies within 1 cell, cannot be displaced. [Command] All friendly units within a 2 cell radius receive 15% less damage from ranged attacks, 30% reduced chance of receiving critical hits, and increased healing effects by 15%. [Active] The range of the guard increases by 2 cells, and the range of the Command by 3. All enemy units within a radius of 2 tiles cannot use re-action effects. Lasts 3 turns.
- other personal skills (3C / transformed / not slotted):
  - **Resplendent Legend** (Прекрасная легенда) | type: fusion power | cost: 2 | range: on self | area: all | cd: 3
  [Fusion Power] Active skill. Significantly increases the attack and defense stats of all Legends of Yeless allies within range and applies the following effect to them: Damage increases by 15% when fighting units over which you do not have a class advantage. Lasts 4 turns. (This effect does not stack with other Fusion Power skills.)

## SP skills (EN)
- **Glory Guard** (Страж Славы) | type: active | cost: 2 | range: 3 | area: one target | cd: 1
  [Passive] After using [Tranquility] or [Peace of Mind], at the end of the turn, all Yeless Legends allies on the field will increase their defensive and offensive abilities. Damage dealt increases by 8%. When fighting an enemy without advantage, damage dealt is further increased by 8%. Lasts for 4 turns. [Active] Use actively. Grants the target ally 1 layer of [Glory Resonance]: 'Ranged damage taken is reduced by 10% and reflects 10% of damage taken when attacked and entered battle'. Can be stacked up to 3 times, lasts for 2 turns.
- **Knight's Wrath** (Гнев Рыцарей) | type: active | cost: 2 | range: self | area: one target | cd: 2
  [Passive] Damage taken when melee attacked and entering combat is reduced by 10%. For each layer of [Glory Resonance], damage is further reduced by 5%. [Active] Use actively. For each ally within 3 tiles, gain [Knight's Wrath]: 'When attacked and entering combat, attack range +1. When displeling buffs, [Knight's Wrath] has dispel priority. Can be stacked up to 5 times, lasts 2 turns'.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **破陣** | 物理傷害 | cost 2 | cd 3 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1倍傷害。並造成[位移]效果:將目標撞開2格，同時使其下回合無法行動。
- **明鏡止水** | 主動 | cost 3 | cd 3 | range 自身 | area 單體
  [被動]替相鄰友軍承受所有攻擊，且無法被位移。[指揮]周圍2格以內的所有友軍部隊遭受暴擊率降低30%，遭受遠端傷害降低15%，遭受治療效果提升15%。[主動]護衛範圍提升為2格，指揮範圍提升為3格；周圍2格以內的所有敵軍部隊無法觸發“再移動”效果。持續3回合。
- **再移動** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動進入戰鬥時，傷害提升10%。只要有剩餘的移動力，攻擊後可以再次移動。
- **反擊** | 被動 | cost 1 | cd None | range None | area None
  [被動]替相鄰友軍承受物理攻擊。被攻擊進入戰鬥時，攻擊提升12%。
- **璀璨的傳說** | 超絕強化 | cost 2 | cd 3 | range 自身 | area 全場
  [超絕強化]主動使用，範圍內所有“傳說彼端”友軍，攻防能力大幅提升，並獲得效果:與不發生剋制關係的部隊交戰時，傷害額外提升15%。持續4回合。（該效果無法和其他的超絕強化技能疊加）
- **止水** | 主動 | cost 2 | cd 2 | range 自身 | area 單體
  [被動]替相鄰友軍承受所有攻擊。[指揮]周圍2格以內的所有友軍部隊遭受暴擊率降低30%，遭受遠程傷害降低15%。[主動]護衛範圍提升為2格，指揮範圍提升為3格。持續2回合。
- **斬陽** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍傷害。戰鬥後，恢復傷害數值30%的生命。
- **槍陣** | 主動 | cost 2 | cd 2 | range 自身 | area 單體
  [被動]替相鄰友軍承受物理攻擊。[主動]護衛範圍提升為2格，防禦提升20%。近戰戰鬥結束後，必定觸發[倒刺]的[固定傷害]，持續2回合。
- **鐵盔** | 被動 | cost 2 | cd None | range None | area None
  [被動]被遠端攻擊，進入戰鬥時25%機率觸發，部隊受到所有傷害降低50%。
- **不屈** | 被動 | cost 1 | cd None | range None | area None
  [被動]抵擋一次致命傷害，並且生命值恢復20%。每場戰鬥最多觸發一次。
- **榮耀的護衛** | 主動 | cost 2 | cd 1 | range 3格 | area 單體
  [被動]釋放“止水”或“明鏡止水”後，行動結束時全場所有“傳說彼端”友軍，攻防能力大幅提升，並獲得效果：造成傷害提升8%，與不發生剋制關係的部隊交戰時，傷害額外提升8%，持續4回合。（該效果無法和其他的超絕強化技能疊加）[主動]主動使用，為目標友軍施加1層[榮耀共鳴]：“遭受遠端傷害降低10%，被攻擊進入戰鬥時，反彈部隊受到傷害的10%”，可累積3層，持續2回合。
- **騎士團之怒** | 主動 | cost 2 | cd 2 | range 自身 | area 單體
  [被動]被近戰攻擊進入戰鬥遭受傷害降低10%，每擁有1層[榮耀共鳴]額外降低5%。[主動]主動使用，周圍3格範圍內每存在1個部隊，獲得1層[騎士團之怒]：“被攻擊進入戰鬥時部隊射程+1，被驅散強化效果時優先驅散[騎士團之怒]”，最多可累積5層，持續2回合。

## Exclusive equipment
- EN: **Defender's memories** (weapon) HP 34, ATK 7 — ATK +10%. When forced into battle, if there are any allies within 2 blocks of this unit, then for every block between this unit and the attacker, this unit takes 5% less damage, up to 15%.
  - unique/forge skill: Immune to passive block. For every 1 ally within 3 blocks, DEF +3% (up to 12%).
- EN alt: **Defender's memories** (weapon) HP 583, ATK 85 — ATK +10%. When forced into battle, if there are any allies within 2 blocks of this unit, then for every block between this unit and the attacker, this unit takes 5% less damage, up to 15%.
- ZH: **守護者的追憶** (武器) lv1 {'生命': 34, '攻擊': 7} — 傳說彼端: 攻擊+2%。被攻擊進入戰鬥時，如果自身2格範圍內有友軍部隊，則與敵軍距離每增加1格，部隊遭受傷害降低5%，最多降低15%。

## Rune / 鑄紋 skill (ZH)
- **團結之志** — 免疫被動技能失效；周圍3格每有1個其他友軍，防禦提升3%，最高提升12%。

## Soldiers
- EN: Elite Infantry, Maid, Guardian Infantry, Dark Guard, Elite Lancer, Amazon, Heavy Centurion, Vanguard Lancer, Treant Guard, Elven Spear Thrower, Aegis Garde, Elite Cavalry, Paladin, Templar Knight, Guardian Cavalry, Royal Cavalry, Godlen Knight, Tide caller, Dark Centurion SP, Amazon Champion SP, Highland Warrior SP, Knight of the Royal Guard
- extra in SP: Tusk Guardian
- soldier bonus from hero: HP 20% ATK 35% DEF 35% MDEF 10%
- ZH: 獠牙衛隊, 姬武神SP, 暗影百夫長SP, 高地勇士SP, 皇家騎兵, 暗黑衛隊, 重戟百夫長, 樹人守衛, 金騎士, 精靈擲矛手, 聖盾親衛, 喚潮者, 精靈擲矛手SP, 近衛步兵

## Bonds
- DEF bond partner:  | ATK bond partner: Rachel
- this hero is the DEF-bond for: ; ATK-bond for: Knight of Mystery, Lanford, Listell, Rachel, Ricky, Roland
- heart bond lv4 (ZH): 大元帥：部隊血量低於70%時，進入戰鬥後遭受傷害降低10%。皇家騎士：受到攻擊進入戰鬥時，遭受物理傷害降低10%。魔能聖騎：部隊血量100%時，遭受傷害降低10%。
- heart bond lv7 (ZH): 大元帥：部隊血量低於70%時，進入戰鬥後傷害提升10%。皇家騎士：主動攻擊進入戰鬥時，傷害提升10%。魔能聖騎：本部隊有5個以上的強化狀態時，戰鬥中傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Thorns, Full Moon, Steel
- stars PvE/PvP: 3/4
- weapon: Seal Guardian, Dragonslayer Gram, Throne Guardian, Ragnarok, Peacemaker
- armor: Mirror Armor, Bloodline Magic Armor
- helm: Aeneas' Helmet
- accessory: Overlord Badge, Blood Pact, Swordsmith's Medal
- soldiers: Guardian Infantry, Heavy Centurion, Treant Guard, Royal Cavalry, Templar Knight

## Recommended SP build (bannernews)
- enchant sets: Full Moon, Thorns
- stars PvE/PvP: 2/3
- weapon: Landius (exclusive)
- armor: Tiamat's Blessing, Sun Praiser`s Chainmail, Mirror Armor
- helm: Fury of Tyr, Winged Helm of Twilight, Aeneas' Helmet
- accessory: Overlord Badge, Holy Ark, Blood Pact
- soldiers: Godlen Knight, Tusk Guardian, Elven Spear Thrower

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 超絕(傳說彼端,2C觸發), 護衛, 免死, 遠程減傷(友軍), 封敵軍再移動, 反彈傷害, 位移(撞開), 指揮
- 護衛坦兼傳說彼端的超絕手：替相鄰（放技能後 2 格）友軍承受所有攻擊，周圍友軍被暴擊率 -30%、遠程減傷 15%，周圍 2 格敵人不能再移動；一次免死。從文字推的，沒在戰鬥裡驗過
