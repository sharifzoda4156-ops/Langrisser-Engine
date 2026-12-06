# Ranka / Ранка / 蘭卡

names: Ranka | Ранка | 蘭卡
rarity: SSR
unit_type: Holy/Cleric / 僧侶
factions: Glory of Light / 光輝軍團, Origin of Light / 光之起源, Strategic Masters / 戰略大師
gender: female
series_part: Т | forge(Ковка): - | SP: -
forge_weapon_types: staff, hammer | forge_armor: cloth
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Winds of Tranquility** — INT increases by (10, 13, 16, 20)%. When using an AoE skill, if unit is not affected by [Wind Breath] gains 1 stack of [Wind Breath] for a duration equal to the skill's cooldown. When this effect has 1 turn remaining, at the end of the action the memorized skill is automatically cast from the unit's current position (for linear skills the direction is the same as the last cast). Damage is reduced by 50% but additionally removes 1 buff from affected enemies and applies a 'Healing Received -50%' effect to them (can stack up to 2 times), lasting 2 turns. When death, the skill's autocast effect is also used. Cannot be immuned or removed. If an AoE skill does not deal damage when used the skill does not go on cooldown (does not affect skills with a radius of 1). For each stack of [Wind Breath] the unit's mobility is increased by +(1, 1, 2, 2) (maximum +(2, 2, 4, 4)). With 2 or more stacks all passable terrain is considered plains.
- ZH: **萬風歸息** — 智力提升10%。使用範圍技能時若未擁有該技能[風息]，則獲得1個持續回合等同於技能冷卻時間的[風息]：“該效果剩餘1回合時，行動結束時以自身位置為目標使用記錄的技能（直線技能方向同上次主動釋放的直線技能），傷害倍率減半但額外驅散命中敵軍1個強化效果並施加2回合可疊加2層的‘遭受治療效果降低50%’；死亡時同樣觸發該效果”，無法免疫，不可驅散。使用攜帶的範圍技能時若未造成傷害則不進入冷卻。（以上效果對範圍為1的技能無效）每擁有1個[風息]，部隊移動力+1（最高+2），擁有2個及以上[風息]時移動時所有可通過地形都視為“平地”。

## Classes (max-level base stats)
-  [holy] HP 3931 ATK 310 INT 591 DEF 278 MDEF 335 SKL 155 | range 2 | move 3 (ходьба)
  - bond lv4: When a unit's HP is 100% damage taken is reduced by 10%. | bond lv7: When unit is engaged into combat by a ranged attack damage dealt is increased by 10%.
-  [mage] HP 3625 ATK 310 INT 591 DEF 257 MDEF 362 SKL 103 | range 2 | move 3 (ходьба)
  - bond lv4: When a unit's HP is below 80% the chance of receiving a critical hit is reduced by 10%. | bond lv7: When fighting enemies with the debuff damage dealt in combat is increased by 10%.
- ZH 山罡嚮導: HP 3931 ATK 310 INT 591 DEF 278 MDEF 335 SKL 155 | move 3 range 2
- ZH 罡風御主: HP 3625 ATK 310 INT 591 DEF 257 MDEF 362 SKL 103 | move 3 range 2
- ZH 祈風聖使 (lower class)
- ZH 風馭術士 (lower class)
- ZH 聽風者 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Mountain Mist Realm** (Царство горного тумана) | type: magical damage | cost: 2 | range: self | area: 3 | cd: 5
  [Magic Damage] Attacks all enemies dealing 0.3x AoE damage. Deals 30% more damage to enemies at the edge of the skill and applies the 'inability to move and use Guar effect' to them for 1 turn before dealing damage. After cast, enemies are teleported to the edge of the skill's area.
- [0 (base)] **Thunder Dragon Breath** (Дыхание громового дракона) | type: mag. dmg | cost: 2 | range: 5 | area: Straight line | cd: 5
  [Mag. damage] Attacks all enemies in 3 straight lines, dealing 0.36x AoE damage. Particularly effective against [cavalry]. Reduces enemy DEF by 20% for 2 turns.
- [1A] **Blade of Freedom** (Клинок свободы) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks an enemy unit, dealing 1.4x damage. Before the battle, prohibits the enemy from using passive skills for 1 turn
- [1C] **Hurricane Path** (Тропа урагана) | type: magical damage | cost: 3 | range: 5 | area: straight | cd: 5
  [Magic Damage] Attacks all enemies in 3 straight lines dealing 0.3x AoE damage. Enemies in the nearest 2 rows take 30% increased damage and are afflicted with 'cannot use active skills' and 'cannot receive buffs' for 2 turns before dealing damage. After cast all affected enemies are teleported to the nearest area of effect and receive 'Mobility -2' and 'cannot use Guard effect' for 1 turn. For each enemy hit the duration of all [Wind Breath] effects is reduced by 1 turn (but not less than 1 turn). If 3 or more enemies are affected, the duration of [Wind Breath] cannot be reduced below 1 at the end of the turn.
- [2A] **Mass Resist** (Массовый отпор) | type: assist | cost: 2 | range: 3 | area: 3 | cd: 2
  [Assist] Active skill. Increases MDEF of several units within range by 30%. Immune to stun, block buffs and mobility reduction effects. Lasts 2 turns.
- [2A] **Neutralizing Fire** (Нейтрализующий огонь) | type: phys. dmg | cost: 2 | range: 2 | area: Single | cd: 2
  [Physical Damage] Attacks one enemy, dealing 1.25x damage. When this unit is in defensive terrain, deals fixed damage once before the start of battle. (Damage is equal to 1x ATK of the Hero).
- [2C] **Meditation** (Медитация) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When a unit's HP is above 90%, its INT and MDEF are increased by 10%.
- [2C] **Prayer** (Молитва) | type: heal | cost: 2 | range: 3 | area: 6 | cd: 3
  [Assist] Active skill. Heals multiple units in a large area. Restores HP equal to 4x the caster's INT and restores 20% of HP upon completion of the action. Lasts 2 turns.
- other personal skills (3C / transformed / not slotted):
  - **Wind Center** (Центр ветра) | type: active | cost: 1 | range: self | area: one target | cd: 1
  [Passive] When actively using an AoE skill or through [Wind Breath] restores HP to all allies within the skill's area of effect equal to 1.5x Int of Ranka and applies Mobility +1 to them for 1 turn. If an ally already has a mobility-increasing effect it grants Mobility +2 instead. [Command] For each stack of [Wind Breath] all allies within a 2-tile radius receive a 10% ranged damage reduction (up to 20%). [Active] Can choose 1 of 2 skill options: [Wind Gathering]: Selects one of your existing AoE skills and gains 1 stack of [Wind Breath] with a duration equal to its cooldown (if [Wind Breath] is already active increases its duration by 2); [Release]: Halves the duration of all [Wind Breaths]. After using this skill can attack again (the duration of all buffs is not reduced).

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **白龍的吹息** | 魔法傷害 | cost 2 | cd 5 | range 5格 | area 直線
  [魔法傷害]攻擊3條直線上的所有敵軍，造成0.36倍的範圍傷害。對「飛兵」有特效。並使敵軍“攻擊、智力”降低20%，持續2回合。
- **風樞** | 主動 | cost 1 | cd 1 | range 自身 | area 單體
  [被動]主動或通過[風息]使用範圍技能時，恢復技能範圍內所有友軍生命，恢復量為蘭卡智力的1.5倍，並施加“移動力+1”，持續1回合，若已有通用移動力提升效果則“移動力+2”。[指揮]每擁有1個[風息]，周圍2格範圍內所有友軍遭受遠端傷害降低10%（最多降低20%）。[主動]選擇1種技能釋放：[聚風]：指定1個自身攜帶的範圍技能，獲得1個持續回合等同於技能冷卻時間的[風息]（若已有該技能[風息]則變為增加對應[風息]2回合持續時間）。[釋放]：將自身所有[風息]持續回合數減半（不會減少至0回合）。使用後強化效果回合數不會減少，可再次攻擊。
- **山嵐之界** | 魔法傷害 | cost 2 | cd 5 | range 自身 | area 3格
  [魔法傷害]對自身周圍3格內所有敵軍造成0.3倍的範圍傷害，對位於技能邊緣的敵軍造成傷害提升30%且在造成傷害前使其無法移動且無法護衛，持續1回合，之後將敵軍傳送至技能範圍邊緣，該傳送視為[位移]效果。
- **群體魔抗** | 支援 | cost 2 | cd 2 | range 3格 | area 3格
  [支援]主動使用，使得範圍內多個部隊魔防提升30%，且免疫:“眩暈”、“無法遭受強化狀態”，“移動力降低”，持續2回合。
- **魔力震盪** | 魔法傷害 | cost 2 | cd 5 | range 3格 | area 4格
  [魔法傷害]攻擊範圍內多個敵軍，造成0.36倍的範圍傷害。對「法師」和「僧侶」有特效。並使敵軍"魔防"降低30%，持續2回合。
- **風刃** | 魔法傷害 | cost 1 | cd 1 | range 2格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.5倍傷害，對「飛兵」有特效。
- **群體治療** | 治療 | cost 2 | cd 1 | range 3格 | area 3格
  [治療]主動使用，恢復範圍內多個部隊的生命值，恢復量為施法者智力的3倍。並驅散1個弱化效果。
- **天罰** | 魔法傷害 | cost 2 | cd 5 | range 自身 | area 5格
  [魔法傷害]暴擊率提升50%，對自身周圍5格內的所有敵軍造成0.35倍的範圍傷害。對「魔物」有特效。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Inquisitor, Bishop, Mountain squad, Traumaturge, Witch, Wizard, Sorceress, Crystal Warlock, Conjurer, Elf, Sky Archer, Wild Expedition
- soldier bonus from hero: HP 30% ATK 20% DEF 25% MDEF 25%
- ZH: 山罡救援隊, 魔晶術士, 荒野考察隊, 咒法術士

## Bonds
- heart bond lv4 (ZH): 山罡嚮導：部隊血量100%時，遭受傷害降低10%。罡風御主：部隊血量低於80%時，遭受暴擊率降低10%
- heart bond lv7 (ZH): 山罡嚮導：受到遠端攻擊進入戰鬥時，傷害提升10%。罡風御主：與具有“弱化效果"的部隊戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Morning Glory, Magic, Full Moon
- stars PvE/PvP: 2/4
- weapon: Night Bloom, Miracle Staff, Red Moon
- armor: Flame Spirit Robe, Ritual of Confusion, Twilight Guard
- helm: Tennyo's Headdress, Star crown
- accessory: Holy Ring, True Cross, Creeping Tide
- soldiers: Conjurer, Mountain squad, Bishop SP, Sky Archer

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 範圍魔法傷害, 群體治療(範圍技附帶), 友軍移動+1, 指揮(遠端減傷), 定身(無法移動), 禁護衛, 3星, 養成度低
- 僧侶的範圍魔法輸出兼補師：放過的範圍技能會記成[風息]，到期自動再放一次（傷害減半）；用範圍技能時順便幫範圍內友軍補血、移動 +1。3 星、戰力 4902。沒有超絕。名字是白的。從文字推的，沒在戰鬥裡驗過
