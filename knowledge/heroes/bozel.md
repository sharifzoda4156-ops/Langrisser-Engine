# Bozel / Бозел / 波贊魯

names: Bozel | Бозел | 波贊魯
rarity: SP
unit_type: Demon / 魔物
factions: Dark Reincarnation / 黑暗輪迴, Mythical Realm / 超凡領域
gender: male
series_part: Л13 | forge(Ковка): forge | SP: SP
forge_weapon_types: staff | forge_armor: cloth
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Ancient evil** — Replaces INT with 1.5x MDEF. After dealing damage to an enemy, there is a (50,60,80,100)% chance to apply 1 random debuff.
- ZH: **黯魔主宰** — 攜帶技能無視COST限制。部隊無視兵種克制，將自身魔防的1.5倍代替智力。釋放技能時，全場擁有3個及以上弱化效果的敵軍，其所在位置均視為自身技能可達射程，且攻擊時遠程士兵會一同攻擊。對敵軍造成傷害後，對其施加1個隨機的弱化效果。
- SP talent EN: **Dark Magic Master** — No skill cost limit. The unit ignores class disadvantage and INT is equal to 1.5x MDEF. When using skills all enemies with a minimum of (4, 4, 3, 3) debuff can be targeted (including 3C) and ranged soldiers will also attack along with the hero. When dealing damage to an enemy apply 1 debuff on them. (note: Владыка Тёмной Магии)

## Classes (max-level base stats)
- Владыка смерти [demon] HP 4737 ATK 278 INT 407 DEF 309 MDEF 387 SKL 88 | range 2 | move 3 (полет)
  - bond lv4: When forced into battle by an enemy with a debuff, damage taken is reduced by 10%. | bond lv7: When forced into battle during a magic attack, damage dealt is increased by 10%
- Темный принц [mage] HP 4096 ATK 287 INT 407 DEF 288 MDEF 377 SKL 88 | range 2 | move 3 (полет)
  - bond lv4: When forced into battle by a ranged attack, physical damage taken is reduced by 10% upon entering combat | bond lv7: When forced into battle during a physical attack, damage is increased by 10%
-  [demon] HP 4925 ATK 274 INT 410 DEF 316 MDEF 411 SKL 91 | range 2 | move 3 (полет)
  - bond lv4: When actively attacking and entering combat, physical damage received in combat is reduced by 10%. | bond lv7: When fighting enemies with the debuff, damage dealt is increased by 10%.
- ZH 至黯魔王: HP 4925 ATK 274 INT 410 DEF 316 MDEF 411 SKL 91 | move 3 range 2
- ZH 死神領主: HP 4737 ATK 287 INT 407 DEF 309 MDEF 387 SKL 88 | move 3 range 2
- ZH 黑暗王子: HP 4096 ATK 287 INT 407 DEF 288 MDEF 377 SKL 88 | move 3 range 2
- ZH 死神 (lower class)
- ZH 黑暗法師 (lower class)
- ZH 召喚師 (lower class)
- ZH 魔術師 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Riposte** (Ответный удар) | type: phys. dmg | cost: 2 | range: 2 | area: Single | cd: 2
  [Phys. damage] Ignores the guard's effect and attacks one target, dealing 1.2x damage. Crit increases by 20%.
- [0 (base)] **Salvation** (Спасение) | type: heal | cost: 1 | range: 1 | area: Single | cd: -
  [Healing] Active skill. Restores HP of one friendly unit. The amount of healing is equal to 3.5x the caster's ATK. Removes 2 debuffs.
- [1A] **Back Stab** (Удар в спину) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When you attack, if the target has 100% HP, deals fixed damage once. (Damage is equal to 2x ATK of the hero).
- [1B] **Shadow Raid** (Теневой рейд) | type: phys. dmg | cost: 2 | range: 2 | area: Single | cd: 2
  [Phys. damage] Ignores the guard effect and directly attacks the enemy hero, dealing 1.3x damage.
- [1C] **Summon Flaming Bone Archer** (Призыв пламенного костяного лучника) | type: summon | cost: 2 | range: 3 | area: Single | cd: 5
  [Summon] Summons a flame bone archer
- [2A] **Move Again** (Повторное движение) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When you attack, your damage increases by 10%. If the remaining mobility is not zero, it can move again after an attack.
- [2A] **Fair Fight** (Честный бой) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] If you have more than 90% HP before the battle and your DEF is higher than the enemy's, you can attack first.
- [2B] **Awakening Descent of Chaos** (Падение Хаоса) | type: magical damage | cost: 3 | range: on self | area: 5 | cd: 
  [Mag. Damage] Deals 0.33x AoE damage to all enemies within a 5 cell radius and applies 2 random debuffs. After dealing damage to an enemy, the next activation of this skill increases the damage multiplier of this skill by 0.05, and also applies an additional 1 random debuff to the enemy and increases CD for 1 turn. (Increases damage multiplier by 0.1, applies up to 2 random debuffs and increases CD for 2 turns).
- [2B] **Searing Void** (Испепеляющая бездна) | type: mag. dmg | cost: 2 | range: Self | area: 3 | cd: 5
  [Mag. damage] Deals 0.33x AoE damage to all enemies within a range of 3 rings. Particularly effective against [infantry]. Inflicts [Burn]: After performing an action on the next turn, takes fixed damage equal to 2x the caster's INT. Lasts 2 turns.
- other personal skills (3C / transformed / not slotted):
  - **Dark Waltz** (Темный вальс) | type: fusion power | cost: 2 | range: on self | area: all | cd: 3
  [Fusion Power] Active skill. The ATK and DEF of all Dark Reincarnation allies are increased significantly. Applies a buff: In battle against an enemy who has 3 or more debuffs, the damage dealt is increased by 15%. Lasts 4 turns.

## SP skills (EN)
- **Demonic Sword Breath** (Дыхание демонического меча) | type: magical damage | cost: 2 | range: 2 | area: one target | cd: 2
  [Mag. Damage] Attacks one enemy dealing 1.6x damage. Before combat apply a special effect [Shadow of Chaos] on the tile where the enemy is located: reduces the defensive effect of the area by 20%, lasts 2 turns. If the enemy ends action on such a tile he receives 1 debuff.
- **Chaos Wave** (Волна Хаоса) | type: magical damage | cost: 2 | range: 3 | area: 4 | cd: 5
  [Mag. Damage] Attacks multiple enemies within an area dealing 0.36x AoE damage. Removes 1 buff from enemies and converts it into 1 random debuff. Additionally affected enemies are inflicted with [Chaos Phantom]: Received buffs are converted into random debuffs, lasts 2 turns. When debuffs are dispelled, [Chaos Phantom] is removed last.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **夢魘** | 魔法傷害 | cost 2 | cd 3 | range 2格 | area 1格
  [魔法傷害]直接在戰場上對單個敵軍造成0.25倍的範圍傷害，驅散3個強化狀態，並使其下回合無法行動。（該效果不可驅散）
- **混沌降臨** | 魔法傷害 | cost 3 | cd 0 | range 自身 | area 5格
  [魔法傷害]對自身周圍5格範圍內的所有敵軍造成0.33倍的範圍傷害，並施加2個隨機弱化效果。對敵軍造成傷害後，下一次施放時該技能傷害倍率提升0.05，並額外為敵軍施加1個隨機弱化效果，冷卻時間增加1回合。（最多提升0.1倍傷害倍率，額外施加2個隨機弱化效果，冷卻時間增加2回合）
- **火球** | 魔法傷害 | cost 1 | cd 1 | range 2格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.5倍傷害，對「步兵」有特效。
- **暗鐮** | 魔法傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.3倍傷害。無視敵軍30%的魔防。戰後，恢復造成傷害的50%的生命值。
- **暗之輪舞** | 超絕強化 | cost 2 | cd 3 | range 自身 | area 全場
  [超絕強化]主動使用，範圍內所有“黑暗輪迴”友軍，攻防能力大幅提升，並獲得效果:戰鬥中，如果敵軍身上有3個以上的弱化效果，本部隊造成傷害提升15%。持續4回合。（該效果無法和其他的超絕強化技能疊加）
- **大地震** | 魔法傷害 | cost 2 | cd 5 | range 3格 | area 4格
  [魔法傷害]對大範圍內多個敵軍，造成0.4倍的範圍傷害。傷害對“飛兵”無效。並使敵軍的“攻擊、智力、防禦”降低20%，持續2回合。
- **凋零** | 魔法傷害 | cost 2 | cd 3 | range 3格 | area 3格
  [魔法傷害]攻擊範圍內多個敵軍，造成0.3倍的範圍傷害。並使得敵軍“無法遭受任何強化狀態”，持續2回合。
- **封印** | 被動 | cost 1 | cd None | range None | area None
  [被動]對敵軍造成傷害時，50%使得敵軍無法使用主動技能，持續2回合。
- **黑洞** | 魔法傷害 | cost 2 | cd 5 | range 3格 | area 4格
  [魔法傷害]攻擊範圍內多個敵軍，造成0.36倍的範圍傷害。對每個部隊分別造成2個隨機的弱化效果。
- **召喚亡靈** | 支援 | cost 2 | cd 4 | range 3格 | area 單體
  召喚1個亡靈法師部隊。
- **魔劍的吐息** | 魔法傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.6倍傷害，戰前對敵軍所在地形施加2回合的特殊效果[無序之陰影]：敵軍所處地形的防禦效果降低20%，當敵軍移動至其上，行動結束時獲得1個隨機的弱化效果。（[無序之陰影]擁有較高的地形覆蓋優先順序）
- **混沌戰潮** | 魔法傷害 | cost 2 | cd 5 | range 3格 | area 4格
  [魔法傷害]攻擊範圍內多個敵軍，造成0.36倍的範圍傷害，將敵軍1個強化效果轉化為隨機弱化效果，並施加[混沌怨靈]：“獲得的強化效果轉化為隨機弱化效果。被驅散弱化效果時[混沌怨靈]不會被優先驅散”，持續2回合。

## Exclusive equipment
- EN: **Blessing of Chaos** (body) HP 34, DEF 4 — MDEF +10%. After dealing damage to enemies, inflict 1 random debuff.
  - unique/forge skill: DEF and MDEF +5%. When battling units with at least 2 debuffs, DEF and MDEF +10%.
- EN alt: **Blessing of Chaos** (body) HP 583, DEF 54 — MDEF +10%. After dealing damage to enemies, inflict 1 random debuff.
- ZH: **卡奧斯的賜福** (護甲) lv1 {'生命': 34, '防禦': 5} — 幽暗低語: 魔防+2%。主動對敵軍造成傷害後，對其施加1個隨機的弱化效果。

## Rune / 鑄紋 skill (ZH)
- **混沌侵壓** — 防禦，魔防提升5%；與具有2個及以上“弱化效果”的部隊交戰時，防禦、魔防額外提升10%。

## Soldiers
- EN: Rock Golem, Stone Colossus, Ballista, Dark Elf Sniper, Catapult, Ambusher, Traumaturge, Wizard, Sorceress, Crystal Warlock, Poison Bat Mage, Skeleton Warrior, Skeleton Archer, Skeleton Knight, Hellfire Archer, Mist Spirit, Giant Insect Demon, Crystal Elemental
- extra in SP: Spider Demon Elf
- soldier bonus from hero: HP 40% ATK 10% DEF 10% MDEF 40%
- ZH: 蛛魔精靈, 投石車, 魔女, 火焰骷髏弓手, 魔晶術士, 毒蝠術師, 迷霧幽魂, 禁林通靈師, 魔蟲巨衛, 融晶魔靈

## Bonds
- DEF bond partner: Egbert | ATK bond partner: Feraquea
- this hero is the DEF-bond for: Feraquea, Patsyr, Wehttam; ATK-bond for: Ares, Bernhardt, Egbert, Gustav, Licorice
- heart bond lv4 (ZH): 黑暗王子：受到遠端攻擊時，遭受物理傷害降低10%。死神領主：受到具有“弱化效果”的部隊攻擊進入戰鬥時，遭受傷害降低10%。至黯魔王：受到攻擊進入戰鬥時，遭受物理傷害降低10%。
- heart bond lv7 (ZH): 黑暗王子：受到物理攻擊進入戰鬥時，傷害提升10%。死神領主：受到魔法攻擊進入戰鬥時，傷害提升10%。職至黯魔王：與具有"弱化效果"的部隊戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Clock
- stars PvE/PvP: 5/4
- weapon: Blue Moon, Miracle Staff
- armor: Bozel (exclusive)
- helm: Soul Stealer Headdress, Tiara
- accessory: Swordsmith's Medal, Divine Boots, Veil of Light
- soldiers: Stone Colossus, Crystal Warlock, Sorceress

## Recommended SP build (bannernews)
- enchant sets: 2+2 синих [ru], Thorns
- stars PvE/PvP: 3/3
- weapon: Miracle Staff, Vileweaver, Blue Moon
- armor: Bozel (exclusive)
- helm: Tennyo's Headdress, Tiara
- accessory: Swordsmith's Medal, Veil of Light
- soldiers: Crystal Warlock, Sorceress SP, Poison Bat Mage SP, Mist Spirit SP

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 超絕(黑暗輪迴), 範圍魔法, 施加弱化, 驅散強化, 控制(無法行動), 封主動技能, 強化轉弱化, 召喚, 無視剋制
- 範圍魔法兼弱化手：用魔防 ×1.5 當智力（魔防 S），混沌降臨打自身周圍 5 格並疊弱化、冷卻標「無」；敵人身上弱化滿 3 個就全場打得到。夢魘能讓單體下回合無法行動。從文字推的，沒在戰鬥裡驗過
