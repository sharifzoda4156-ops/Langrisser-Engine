# Oboro / Оборо / 朧

names: Oboro | Оборо | 朧
rarity: SSR
unit_type: Lancer / 槍兵
factions: Origin of Light / 光之起源, Yeless Legends / 傳說彼端, Mythical Realm / 超凡領域
gender: male
series_part: М3 | forge(Ковка): forge | SP: -
forge_weapon_types: lance, axe | forge_armor: light
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Dragon Rebirth** — At the beginning of the battle, damage dealt increases by (10,12,15,20)%. If this hero has no soldiers, then before entering battle, the damage of enemy soldiers is reduced by 90%, and this hero, after performing the action, receives [Shield], which can block damage equal to 25% of the hero's maximum HP. Cannot be dispelled. When a hero dies, he deal (0.25,0.3,0.4,0.5)x AoE damage to enemy from which the lethal taken, and permanently increases the damage he takes by 20%. Cannot be dispelled.
- ZH: **龍之轉生** — 主動進入戰鬥時，造成傷害提升12%。自身沒有士兵時，進入戰鬥前使得敵軍士兵造成傷害降低90%，行動結束時自身獲得[護盾]：“可以抵擋英雄最大生命25%的傷害”，不可驅散。英雄死亡時，對傷害來源造成0.3倍的範圍傷害，並使其遭受傷害永久提升20%，不可驅散。

## Classes (max-level base stats)
- Бог битвы [lance] HP 4456 ATK 566 INT 233 DEF 328 MDEF 242 SKL 174 | range 1 | move 3 (ходьба)
  - bond lv4: When a unit has less than 50% HP, damage taken is reduced by 10%. | bond lv7: When a unit has less than 50% HP, damage increases by 10%.
- Посланник Дракона духа [dragon] HP 4770 ATK 566 INT 256 DEF 302 MDEF 308 SKL 101 | range 1 | move 3 (ходьба)
  - bond lv4: When attacking and entering battle, the damage taken by unit is reduced by 10%. | bond lv7: When forced into battle damage dealt increases by 10%.
- ZH 鬥神: HP 4456 ATK 566 INT 233 DEF 328 MDEF 242 SKL 174 | move 3 range 1
- ZH 靈龍轉生使: HP 4770 ATK 566 INT 256 DEF 302 MDEF 308 SKL 101 | move 3 range 1
- ZH 鬥士: HP 3672 ATK 463 INT 182 DEF 267 MDEF 201 SKL 101 | move 3 range 1
- ZH 龍胤繼承者: HP 3917 ATK 463 INT 199 DEF 246 MDEF 253 SKL 61 | move 3 range 1
- ZH 龍之子: HP 3645 ATK 431 INT 182 DEF 230 MDEF 237 SKL 45 | move 3 range 1

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Spirit Breath** (Дыхание духа) | type: physical damage | cost: 2 | range: 1 | area: one target | cd: 2
  [Physical Damage] Attacks one enemy, dealing 1.5x damage. Before entering battle, if your ATK is higher than that of the enemy, then 2 random debuffs are applied to the enemy before the battle.
- [0 (base)] **Barb** (Шип) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When melee attacked and forced into battle, activates [Spike] after the battle if the unit's HP is above 50%: Deals fixed damage to the enemy once. (Damage 2.5x hero's DEF)
- [1A] **Boost** (Ускорение) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When entering battle, the unit's ATK increases by 7%.
- [1C] **Dragon Valor Fury** (Ярость драконьей доблести) | type: physical damage | cost: 3 | range: 1 | area: one target | cd: 5
  [Passive] For every 1 stack of [Dragon's Valor], this unit deals 25% damage when its talent triggers on death. When attacking and entering battle, if the enemy has no soldiers, it deals 15% more damage. [Physical Damage] Attacks one enemy, dealing 1.5x damage. After combat, deals an additional 0.33x damage to enemies within 1 cell. For every 1 stack of [Dragon's Valor], the area of this damage increases by +1.
- [2A] **Gospel** (Проповедь) | type: assist | cost: 2 | range: 3 | area: Single | cd: 2
  [Assist] Active skill. Increases ATK, INT and DEF of one unit by 20% and gives it immunity to debuffs. Lasts 2 turns.
- [2A] **Forget** (Забвение) | type: mag. dmg | cost: 2 | range: 3 | area: 3 | cd: 3
  [Mag. damage] Attacks multiple enemies within range, dealing 0.3x AoE damage. Deactivates all enemy passive skills. Lasts 2 turns
- [2C] **Sleep** (Сон) | type: mag. dmg | cost: 2 | range: 2 | area: 1 | cd: 3
  [Mag. damage] Deals 0.25x AoE damage to target, removing 3 buffs from it and blocking its next move. (This effect cannot be removed.)
- [2C] **Ice Dragon Breath** (Дыхание ледяного дракона) | type: mag. dmg | cost: 2 | range: 5 | area: Straight line | cd: 5
  [Mag. damage] Attacks all enemies in 3 straight lines, dealing 0.36x AoE damage. Particularly effective against [lancers]. Also reduces enemy mobility by 1 for 2 turns.
- other personal skills (3C / transformed / not slotted):
  - **Elemental Amassing** (Элементарное накопление) | type: active | cost: 1 | range: on self | area: one target | cd: 
  [Active] Use to gain [Elemental Amassing]: Cannot attack, move or use any skills other than [Dragon Morph]. After performing the action, restores 20% HP and receives [Dragon Valor]: Mobility +1, as well as ATK, DEF and MDEF of the hero +7%. Can stack up to 4 times. Each stack of [Draconic Valor] between 1 and 4 causes the following effects: Once the battle begins, restores HP equal to 25% of the damage dealt; Unit range +2; [Immunity]; Damage is increased by 15% and attacks ignore guard. [Dragon Morph] Teleports to any block within the area and loses [Elemental Amassing]. The hero sacrifices all his soldiers to permanently gain +30% maximum HP and restore 50% HP. When entering battle, the hero can attack 1 additional time, HP is reduced to 90%, cannot receive healing, and the movement type changes to “Flying”. The hero can act again after use with additional mobility equal to the number of his [Draconic Valor] stacks. (After use, [Elemental Amassing] is replaced by [Dragon Morph]. All effects of [Elemental Amassing], [Dragon Valor], and [Dragon Morph] cannot be dispelled and ignore immunity.)

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **聚元** | 主動 | cost 1 | cd 0 | range 自身 | area 單體
  [主動]使用後獲得[聚元]:"無法攻擊、移動、被位移,無法使用除[化龍]以外的技能，行動結束時恢復20%生命並獲得[龍威]:移動力+1,英雄攻防,魔防提升7%,可疊加,最多累積4個。當[龍威]累積1到4個時,分別啟動:“主動攻擊戰後恢復造成傷害25%的生命”;“部隊射程+2”;[免疫];“傷害提升15%和攻擊無視護衛”[化龍]傳送到範圍內任意格子上,並失去[聚元]，獻祭所有士兵且永久獲得“英雄生命提升30%並恢復自身50%生命，進入戰鬥會額外攻擊1次,士兵生命降低90%且無法遭受治療,移動方式變為「飛行」”。使用後可再次行動,此次行動的移動力為[龍威]的累積數量。（聚元使用後替換為[化龍]，[聚元]、[龍威]和[化龍]施加的所有效果無法被驅散和免疫）
- **風語** | 物理傷害 | cost 2 | cd 2 | range 自身 | area 1圈
  [物理傷害]對自身周圍1圈的所有敵軍造成0.3倍的範圍傷害，並對每個目標施加隨機的弱化效果。
- **物靈吐息** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍傷害。進入戰鬥前，如果自身攻擊力高於敵軍，戰前對敵軍施加2個隨機的弱化效果。
- **死鬥** | 被動 | cost 1 | cd None | range None | area None
  [被動]進入戰鬥時，部隊攻擊、技巧提升12%，防禦、魔防降低7%。
- **龍息** | 物理傷害 | cost 2 | cd 5 | range 自身 | area 2格
  [物理傷害]對自身周圍2格內的所有敵軍造成0.36倍的範圍傷害，並對每個目標施加隨機的弱化效果。戰後獲得[禦風]:生命大於50%進入戰鬥時，遭受傷害降低15%。持續2回合。
- **增援** | 被動 | cost 1 | cd None | range None | area None
  [被動]行動結束時，恢復自身部隊20%生命。
- **穿甲** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍的戰鬥傷害。戰鬥後，降低敵軍防禦30%，持續2回合。
- **鐵盔** | 被動 | cost 2 | cd None | range None | area None
  [被動]被遠端攻擊，進入戰鬥時25%機率觸發，部隊受到所有傷害降低50%。

## Exclusive equipment
- EN: **Aether phantasm** (helm) HP 25, MDEF 5 — HP +10%. When using [Focus Elements] if this unit has a special effect from a Fusion Power, then gain 1 extra stack of Dracomorph. When attacking and entering battle, damage taken and reflect damage taken -30%.
  - unique/forge skill: The skill damage is increased by 10%. When using [Dragon Might One Wrath] to kill an enemy, if you are in the state of [Dragon Transformation] and the number of [Dragon Might] has not reached the upper limit, you will get 1 [Dragon Might] at the end of the action.
- EN alt: **Aether phantasm** (hat) HP 437, MDEF 59 — HP +10%. When using [Focus Elements]. if this unit has a special effect from a Fusion Power, then gain 1 extra stack of Dracomorph. When attacking and entering battle, damage taken and reflect damage taken -30%.
- ZH: **靈息法相** (頭盔) lv1 {'生命': 25, '魔防': 5} — 潛龍靈佑: 生命+2%。使用[聚元]時，若自身擁有超絕強化特殊效果，則直接獲得1個[龍威]。主動攻擊進入戰鬥時，遭受傷害與反彈傷害降低30%。

## Rune / 鑄紋 skill (ZH)
- **翔龍靈威** — 

## Soldiers
- EN: Warrior, Berserker, Amazon, Heavy Centurion, Amazon Champion, Dark Centurion, Aegis Garde, Griffin Rider, Pegasus Rider, Griffin Knight, Holy Pegasus, Steel Wing Warrior, Dragon Trooper, Elven Spear Thrower SP, Vampire Bat SP
- soldier bonus from hero: HP 10% ATK 35% DEF 25% MDEF 30%
- ZH: 吸血蝙蝠SP, 精靈擲矛手SP, 鋼翼勇士, 龍裔戰士, 暗影百夫長, 重戟百夫長, 聖盾親衛

## Bonds
- DEF bond partner: Emperor Lovina | ATK bond partner: Mariandel
- this hero is the DEF-bond for: ; ATK-bond for: Azusa
- heart bond lv4 (ZH): 鬥神：部隊血量低於50%時，遭受傷害降低10%。 / 靈龍轉生使：主動攻擊進入戰鬥時，部隊遭受傷害降低10%。
- heart bond lv7 (ZH): 鬥神：部隊血量低於50%時，傷害提升10%。 / 靈龍轉生使：受到攻擊進入戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Full Moon, Steel
- stars PvE/PvP: 2/3
- weapon: Bone-Crusher's Hammer, Ragnarok
- armor: Last Rites, Azure's Legend
- helm: Njord's Feathered Crown, Doomsday Herald
- accessory: Winged Shin Guards, Overlord Badge
- soldiers: Heavy Centurion, Steel Wing Warrior

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 物理輸出, 槍兵, 蓄力型(聚元→化龍), 傳送自身, 無視護衛(疊滿), 免疫(疊滿), 護盾, 獻祭士兵, 4星, 養成度低
- 槍兵物理輸出，先蓄力再爆發：聚元期間不能動、每回合疊[龍威]（最多 4 層，依序開吸血、射程 +2、免疫、傷害 +15% 加無視護衛），然後化龍傳送出去打。4 星、戰力 5904——還沒練。沒有超絕。從文字推的，沒在戰鬥裡驗過
