# Lanford / Ленфорд / 蘭芳特

names: Lanford | Ленфорд | 蘭芳特
rarity: SP
unit_type: Flier / 飛兵
factions: Strategic Masters / 戰略大師, Yeless Legends / 傳說彼端
gender: male
series_part: Л45 | forge(Ковка): forge | SP: SP
forge_weapon_types: sword, knife | forge_armor: heavy
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Integrity** — Increases the stats of allies within a radius of 2 tiles by (5,8,11,15)% (except for HP). The effect does not stack with the effects of the "Command" skill.
- ZH: **賢威元帥** — 攜帶技能無視cost限制。造成傷害提升20%。周圍2格範圍內友軍除生命外全屬性提升15%，[混合部隊]友軍額外提升5%且主動攻擊進入戰鬥時先於敵軍進行攻擊。行動結束時，可以選擇將英雄兵種變為[槍兵]，移動方式變為步行且移動力-2，同時遭受傷害降低20%（不可驅散，無法免疫）。（再次釋放該技能後取消）
- SP talent EN: **Marshal** — Ignores skill cost limit. Damage increased by (10%, 13%, 16%, 20%). All stats except HP of friendly unit within 2 tiles around are increased by (5%, 8%, 11%, 15%); if the allies consist of [Mixed Troops] the stats are additionally increased by (1%, 2%, 3%, 5%) and when actively attacks, in battle attacks before the enemy. At the end of the action, can choose to change the hero’s class to [lancer], the movement mode changes to walking and mobility is reduced by 2, and the damage received is reduced by 20% (cannot be dispelled, cannot be immunized). (Cancels after using the skill again) (note: Маршал)

## Classes (max-level base stats)
-  [sword] HP 4691 ATK 582 INT 271 DEF 307 MDEF 276 SKL 251 | range 1 | move 3 (ходьба)
  - bond lv4: When attacking and entering battle, the damage taken by unit is reduced by 10%. | bond lv7: When battling enemy that has a lower % of HP than you, damage dealt increases by 10% after entering the battle.
-  [cavalry] HP 4691 ATK 551 INT 247 DEF 307 MDEF 276 SKL 147 | range 1 | move 5 (всадник)
  - bond lv4: For every 1 square this unit moves before attacking, damage taken is reduced by 3%. (Max. 15%.) | bond lv7: When battling enemy that has a lower % of HP than you, damage dealt increases by 10% after entering the battle.
-  [fly] HP 4656 ATK 554 INT 247 DEF 302 MDEF 332 SKL 231 | range 1 | move 5 (полет)
  - bond lv4: When forced into battle, magical damage taken reduced by 10% | bond lv7: When actively attacking and entering battle against an enemy whose HP % is lower than yours, the damage dealt increases by 10% after entering battle
- ZH 崇輝智將: HP 4656 ATK 554 INT 247 DEF 302 MDEF 332 SKL 231 | move 5 range 1
- ZH 劍聖: HP 4691 ATK 582 INT 271 DEF 307 MDEF 276 SKL 251 | move 3 range 1
- ZH 騎士統帥: HP 4691 ATK 551 INT 247 DEF 307 MDEF 276 SKL 147 | move 5 range 1
- ZH 劍士 (lower class)
- ZH 騎士長 (lower class)
- ZH 龍騎士 (lower class)
- ZH 騎士 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Surprise Attack** (Внезапная атака) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Before initiating a battle, if your SKILL is 2 times more than the enemy's SKILL the next attack will ignore the effect of the enemy's guard. If your SKILL is 3 times more than your opponent's SKILL you can deal direct damage to the hero.
- [0 (base)] **Discipline** (Дисциплина) | type: mag. dmg | cost: 2 | range: 2 | area: Single | cd: 1
  [Mag Damage] Attacks an enemy unit, dealing 1.5x damage. After the battle, restores HP in the amount of 20% of the damage dealt. If you have melee soldiers, they will also take part in the attack. (Melee damage reduction does not affect this skill)
- [1A] **Regenerate** (Регенерация) | type: assist | cost: 1 | range: 2 | area: Single | cd: 1
  [Support] Active skill. Restores 10% HP to one friendly unit after each battle. Lasts 2 turns.
- [1B] **Strengthen** (Усиление (2)) | type: assist | cost: 1 | range: 3 | area: Single | cd: 1
  [Assist] Active skill. The unit's ATK and INT increase by 20%. Grants immunity to reductions ATK and INT, as well as block active skills. Lasts 2 turns.
- [1C] **MDEF Break** (Прорыв МЗАЩ) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Before battle, there is a 50% chance to reduce the enemy's MDEF by 25%. Lasts 1 turn.
- [2A] **Ace Tactics** (Выдающаяся тактика) | type: fusion power | cost: 2 | range: on self | area: all | cd: 3
  [Fusion Power] Active skill. Significantly increases the ATK and DEF of all allied Strategy Masters. If the caster is a [mixed unit] (hero and soldiers are of different types), the damage dealt is increased by 15%. The effect lasts 4 turns. (The effect does not stack with other Fusion Power skills.)
- [2A] **Bloodbath** (Мясорубка) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] If a unit's HP is lower than the enemy's when entering battle, ATK and DEF are increased by 10%.
- [2B] **Fearless Strike** (Бесстрашный удар) | type: physical damage | cost: 3 | range: 1 | area: one target | cd: 5
  [Command] All [mixed units] allied units within the range of your talent's "Command" are immune to stat-reducing effects. [Phys. damage] Attacks one enemy, dealing 1.6x damage, crit increases by 20%. Before the battle, removes 2 buffs from the enemy. When you successfully destroy a target, the CD of this skill is reduced by 4 turns. If the target is not destroyed, but you done a critical hit, the cooldown of this skill is reduced by 3 turns.
- [2B] **Savage Attack** (Свирепая атака) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 3
  [Physical Damage] Attacks one enemy, dealing 1.2x damage. When this unit is in defensive terrain, applies Stun to enemies before the start of battle. Lasts 1 turn.
- other personal skills (3C / transformed / not slotted):
  - **Chain Lightning** (Цепная молния) | type: physical damage | cost: 2 | range: 1 | area: one target | cd: 5
  [Phys. Damage] Attacks one enemy, dealing 1.4x damage. Crit increases by 20%. If an enemy is killed using this skill, CD is reduced by 4 turns. Deals fixed damage before the unit attacks. When applying a crit. hit, the skill deals fixed damage (equal to 1x hero's ATK).

## SP skills (EN)
- **Defense** (Оборона) | type: active | cost: 2 | range: на себя | area: одна цель | cd: 3
  [Passive] Takes all attacks instead of nearby friendly units. Immune to displacement effects and the "cannot use active skills" effect. [Active] Defense range is increased to command range, damage taken is reduced by 20%, and 15% ATK is added to DEF and MDEF. Lasts 4 turns.
- **Make a decision** (Принять решение) | type: passive | cost: 2 | range:  | area:  | cd: 
  [Passive] Increases critical strike chance and critical strike damage by 20%. During an active attack, if there is a friendly unit with [Mixed Troops] within 3 tiles around, the effect of the guard in this battle will be ignored. When attacking and dealing a critical hit, receives a "30% reduction in damage taken" that lasts for 1 round.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **投槍** | 物理傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [物理傷害]攻擊單個敵軍，造成0.8倍傷害。攻擊前每移動一格，傷害提升20%（最多提升60%）。戰鬥後，可以獲得再次移動2格的機會。攜帶近戰士兵時，士兵也會同時進行攻擊。（該技能不會受到近戰傷害減免影響）
- **領戰迅擊** | 物理傷害 | cost 3 | cd 5 | range 1格 | area 單體
  [指揮]天賦的指揮範圍內的所有[混合部隊]友軍免疫屬性降低。[物理傷害]攻擊單個敵軍，造成1.6倍傷害，暴擊率提升20%。戰前驅散敵軍2個強化狀態。擊殺目標後，該技能冷卻時間減少4回合，如果未擊殺目標且發生暴擊，則該技能的冷卻時間減少3回合。
- **氣浪** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動進入戰鬥時，如果部隊生命值大於80%，戰鬥中遭受傷害降低30%。
- **大喝** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.3倍傷害。戰前驅散敵軍2個強化效果。並使其“攻擊、智力”降低20%，持續1回合。
- **心眼** | 被動 | cost 1 | cd None | range None | area None
  [被動]暴擊率提升15%。進入戰鬥時若發生暴擊，戰後使得敵軍所有被動技能無法生效，持續2回合。
- **連閃** | 物理傷害 | cost 2 | cd 5 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.4倍傷害，暴擊率提升20%。成功消滅敵軍時，該技能的冷卻時間減少4回合。戰鬥前，對敵方造成一次[固定傷害]；如果發生暴擊，戰鬥後，再造成一次[固定傷害]。（傷害數值為英雄攻擊的1倍）
- **堅守** | 被動 | cost 1 | cd None | range None | area None
  [被動]進入戰鬥時，防禦提升7%。
- **王牌戰法** | 超絕強化 | cost 2 | cd 3 | range 自身 | area 全場
  [超絕強化]主動使用，範圍內所有“戰略大師”友軍，攻防能力大幅提升，如果自己是[混合部隊]（英雄與士兵兵種不同），戰鬥中傷害額外提升15%。持續4回合。（該效果無法和其他的超絕強化技能疊加）
- **騎士精神** | 支援 | cost 2 | cd 4 | range 自身 | area 單體
  [支援]主動使用，使自身部隊攻擊提升30%，並同時獲得[免疫]、[氣浪]和[增援]效果。持續2回合。使用後可以額外行動3格，可再次攻擊。
- **破甲** | 被動 | cost 1 | cd None | range None | area None
  [被動]進入戰鬥前，50%的機率使得敵軍的防禦降低20%，持續1回合。
- **守勢** | 主動 | cost 2 | cd 3 | range 自身 | area 單體
  [被動]替相鄰友軍承受所有攻擊。免疫位移效果，免疫“無法使用主動技能”。[主動]護衛範圍提升至天賦的指揮範圍，遭受傷害降低20%，並將攻擊的15%增加到防禦、魔防上，持續4回合。
- **謀定** | 被動 | cost 2 | cd None | range None | area None
  [被動]暴擊率、暴擊傷害提升20%。主動攻擊時若周圍3格範圍內存在[混合部隊]友軍，本次戰鬥無視護衛。主動攻擊暴擊後獲得“遭受傷害降低30%”，持續1回合。

## Exclusive equipment
- EN: **Lanford's second election** (helm) HP 34, MDEF 4 — DEF +10%. Hero's Talent Span +1.
  - unique/forge skill: Allies within the talent's command range gain critical damage +10% and restore 20% of damage dealt in battle as HP when crit.
- EN alt: **Lanford's second election** (hat) HP 583, MDEF 48 — DEF +10%. Hero's Talent Span +1.
- ZH: **蘭芳特的次選** (頭盔) lv1 {'生命': 34, '魔防': 4} — 戰地統帥: 防禦+2%。英雄天賦範圍+1。

## Rune / 鑄紋 skill (ZH)
- **領戰之威** — 天賦指揮範圍內的友軍，暴擊傷害+10%，主動攻擊進入戰鬥暴擊後恢復造成傷害20%的生命值。

## Soldiers
- EN: Warrior, Berserker, Guardian Infantry, Barbarian Warrior, Gallant Duelist, Tusk Guardian, Amazon, Amazon Champion, Vanguard Lancer, State Guard, Flame cavalry, Griffin Rider, Lesser Imp, Griffin Knight, Steel Wing Warrior, Mechanical Dragon Knight, Ecliptic Dragon Rider, Fang subjugator, Royal Cavalry SP, Templar Knight SP, Ashen Defender
- extra in SP: Starprisma Pegasus
- soldier bonus from hero: HP 40% ATK 40% DEF 10% MDEF 10%
- ZH: 星虹天馬, 聖殿騎士SP, 皇家騎兵SP, 天琴親衛, 姬武神, 狂戰士, 鋼翼勇士, 機械騎士, 蠻族勇士, 教國禁衛, 機械龍騎士, 華鎧決鬥者, 烈焰踐行者, 獠牙衛隊, 黯晶龍騎兵, 獠牙懾服者

## Bonds
- DEF bond partner: Shelfaniel | ATK bond partner: Landius
- this hero is the DEF-bond for: Knight of Mystery, Rozenciel; ATK-bond for: Wiler
- heart bond lv4 (ZH): 劍聖：主動攻擊進入戰鬥時，部隊遭受傷害降低10%。 / 騎士統帥：攻擊前每移動1格，部隊遭受傷害降低3%。（上限15%） / 崇輝智將：受到攻撃進入戰鬥時，遭受魔法傷害降低10%。
- heart bond lv7 (ZH): 劍聖：與血量百分比低於自身的部隊交戰時，進入戰鬥後傷害提升10%。 / 騎士統帥：與血量百分比高於自身的部隊交戰時，進入戰鬥後傷害提升10%。 / 崇輝智將：主動攻擎血量百分比低於自身的部隊時，進入戰鬥後傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Full Moon, Breeze
- stars PvE/PvP: 4/2
- weapon: Mjolnir, Seal Guardian
- armor: Mirror Armor, Bloodline Magic Armor, Aeolus' Battle Armor
- helm: Lanford (exclusive)
- accessory: Slayer's Emblem, Apex Boots
- soldiers: Berserker, Griffin Knight, Steel Wing Warrior

## Recommended SP build (bannernews)
- enchant sets: Full Moon, Blazing Sun
- stars PvE/PvP: 3/3
- weapon: Ragnarok, Crystal Stinger, Allegiance Blade, Dragonslayer Gram
- armor: Last Rites, Tiamat's Blessing
- helm: Lanford (exclusive)
- accessory: Winged Shin Guards, The Edge of Memories., Swordsmith's Medal, Bond of Arashi
- soldiers: Mechanical Dragon Knight, Starprisma Pegasus, Guardian Infantry, Tusk Guardian

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 超絕(戰略大師,2C主動), 全屬性光環(周圍2格), 暴擊, 再行動, 再移動, 驅散強化, 被動失效, 固定傷害, 可變兵種(槍兵), 護衛(可選), 看混合部隊
- 飛行的物理輸出兼指揮官：天賦讓周圍 2 格友軍除生命外全屬性 +15%（混合部隊再 +5% 並先攻），這是指揮不是超絕、照字面可以跟超絕並存；自己暴擊流、殺敵減冷卻。能把兵種切成槍兵（步行、移動 -2、減傷 20%）。新名詞[混合部隊]＝英雄與士兵兵種不同（王牌戰法的括號寫的）。從文字推的，沒在戰鬥裡驗過
