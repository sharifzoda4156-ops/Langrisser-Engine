# Kaguya / Кагуя / 輝夜

names: Kaguya | Кагуя | 輝夜
rarity: SSR
unit_type: Mage / 法師
factions: Princess Alliance / 公主聯盟, Strategic Masters / 戰略大師, Mythical Realm / 超凡領域
gender: female
series_part: М3 | forge(Ковка): forge | SP: -
forge_weapon_types: staff, hammer | forge_armor: cloth
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **First class trick** — When an friendly unit is within (1,2,2,3) squares, INT increases by (10,13,16,20)%. At the start of the turn, randomly generates (2,3,3,4) terrain effects [Boar], [Deer] and [Butterflies] for the last 1 turn within 2 rings: When an allied unit moves here, it receives 1 random buff after performing an action, and Kaguya receives the corresponding terrain effect. ([Boar], [Deer], and [Butterflies] ignore immunity, cannot be dispelled, and can stack up to 3 times.)
- ZH: **袖裡乾坤** — 自身1格範圍內有友軍部隊，則智力提升10%。回合開始時，在自身周圍2圈範圍內生成2個持續1回合的隨機地形效果[豬][鹿][蝶]：“當友軍單位移動至其上，在行動結束時獲得1個隨機的強化效果，並使得輝夜獲得地形對應的效果”（[豬][鹿][蝶]無法免疫，不可驅散，最多可疊加3個）

## Classes (max-level base stats)
- Лунный изгнанник [mage] HP 3671 ATK 290 INT 566 DEF 240 MDEF 356 SKL 135 | range 2 | move 3 (ходьба)
  - bond lv4: When this unit has a debuff, damage taken during combat is reduced by 10% | bond lv7: Damage dealt in battle increases by 10% when fighting against units with a debuff.
- Мудрец Луны [holy] HP 3994 ATK 290 INT 534 DEF 271 MDEF 319 SKL 149 | range 2 | move 3 (ходьба)
  - bond lv4: When forced into battle by a close attack, physical damage taken is reduced by 10% upon entering combat | bond lv7: When a unit's HP is below 70%, damage dealt increases by 10%
- ZH 月隱謫仙: HP 3671 ATK 290 INT 566 DEF 240 MDEF 356 SKL 135 | move 3 range 2
- ZH 月之賢人: HP 3994 ATK 290 INT 534 DEF 271 MDEF 319 SKL 149 | move 3 range 2
- ZH 竹隱方士 (lower class)
- ZH 月詠師 (lower class)
- ZH 玉蟾先生 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Ultimate Throw** (Финальный бросок) | type: magical damage | cost: 3 | range: 2 | area: one target | cd: 4
  [Passive] For every 1 [Boar], [Deer], or [Butterfly] consumed in this battle, the critical strike chance of [Ultimate Throw] is increased by 6%. [Magic Damage] Attacks one enemy, dealing 1.7x damage. Before the battle, applies 2 random strong debuffs to the enemy for 1 turn, which cannot be dispelled. After the battle, receives "damage taken reduced by 20%" for 1 turn, and the hero can move an additional 3 squares.
- [0 (base)] **Jade Toad Algorithm** (Алгоритм нефритовой жабы) | type: magical damage | cost: 2 | range: 2 | area: one target | cd: 3
  [Magic Damage] Attacks one enemy, dealing 1.5x damage, and the hero's crit chance is increased by 50%. After the battle, restores HP by an amount equal to 50% of the damage dealt.
- [1A] **Riposte** (Ответный удар) | type: phys. dmg | cost: 2 | range: 2 | area: Single | cd: 2
  [Phys. damage] Ignores the guard's effect and attacks one target, dealing 1.2x damage. Crit increases by 20%.
- [1C] **Parry** (Парирование) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Receives all physical attacks instead of adjacent allied units. When attacked, 7% of your ATK is added to DEF.
- [2A] **Prayer** (Молитва) | type: heal | cost: 2 | range: 3 | area: 6 | cd: 3
  [Assist] Active skill. Heals multiple units in a large area. Restores HP equal to 4x the caster's INT and restores 20% of HP upon completion of the action. Lasts 2 turns.
- [2A] **Fair Fight** (Честный бой) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] If you have more than 90% HP before the battle and your DEF is higher than the enemy's, you can attack first.
- [2C] **DEF Support** (Поддержка ЗАЩ) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] After taking an action, the DEF of 1 nearest allied unit is increased by 15%. Immunity to the effects of reducing DEF and MDEF, and the prohibition of healing. Lasts 1 turn.
- [2C] **Neutralizing Fire** (Нейтрализующий огонь) | type: phys. dmg | cost: 2 | range: 2 | area: Single | cd: 2
  [Physical Damage] Attacks one enemy, dealing 1.25x damage. When this unit is in defensive terrain, deals fixed damage once before the start of battle. (Damage is equal to 1x ATK of the Hero).
- other personal skills (3C / transformed / not slotted):
  - **Hidden Card** (Скрытая карта) | type: active | cost: 1 | range:  | area:  | cd: 
  [Active] Select skill 1 to use: Hidden Card - Tanzaku: [Active] Consumes 1 pair of [Boar], [Deer], or [Butterflies] to gain "After actively dealing damage, gain 1 random [Boar], [Deer] or [Butterflies]" for 1 turn. Hidden Card - Tane: [Active] Consumes 1 each of [Boar], [Deer], and [Butterflies] to gain "damage dealt increased by 20% and chance of equipment resonance effects to trigger increased by 100%" for 1 turn. Hidden Card - Hikari: [Active] Consume 3 [Boar], [Deer], or [Butterflies] to gain "[Command] Chance to trigger equipment resonance effects increases by 20% for all allies" for 2 turns. After using any of the above skills, time Hidden Card's cooldown is changed to 1 turn, and the hero gains +2 unit range for turn 1. Additionally, the number of buff turns is not reduced, and the hero can act again using any mobility remaining after using the skill, and can attack again. (Consumption priority sequence: [Boar], [Deer], [Butterfly].)

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **袖中牌** | 主動 | cost 1 | cd None | range None | area None
  [主動]選擇釋放1種技能:袖中牌·短:[主動]消耗1對[豬]或[鹿]或[蝶]，使得自身獲得“主動造成傷害後獲得1個隨機的[豬][鹿][蝶]”，持續1回合。袖中牌·種:[主動]消耗各1個[豬][鹿][蝶]，使得自身獲得“造成傷害提升20%，裝備共鳴效果的觸發機率提升100%”，持續1回合”袖中牌·光:[主動]消耗3個[豬]或[鹿]或[蝶]，使得自身獲得“[指揮]全場友軍裝備共鳴效果的觸發機率提升20%，持續2回合”使用上述任意技能後，使得袖中牌冷卻時間變為1回合，自身獲得“部隊射程+2”，持續1回合，身上攜帶的強化效果回合數不會減少，可以額外行動，此次行動的移動力為使用技能時剩餘的移動力，可再次攻擊。（優先以[豬][鹿][蝶]的順序消耗）

## Exclusive equipment
- EN: **Azure drop amulet** (helm) HP 21, MDEF 6 — HP +10%. At the start of a map, gain 2 random [Ino], [Shika], or [Cho]. The "Unit Range +2" from [Sleeved Card] cannot be dispelled. For every 1 [Ino], [Shika], or [Cho] consumed, Hero critical hit rate +1% (up to 10%).
  - unique/forge skill: INT +5%. At the beginning of the round, if there are 2 or more other allies within 1 circle, the range of talent application [Pig][Deer][Butterfly] will be reduced to 1 circle.
- EN alt: **Azure drop amulet** (hat) HP 364, MDEF 65 — HP +10%. At the start of a map, gain 2 random [Ino], [Shika], or [Cho]. The 'Unit Range +2' from [Sleeved Card] cannot be dispelled. For every 1 [Ino], [Shika], or [Cho] consumed, Hero critical hit rate +1% (up to 10%).
- ZH: **浮夢月輝** (頭盔) lv1 {'生命': 21, '魔防': 6} — 月見花箚: 生命+2%。戰鬥開始時，隨機獲得2個[豬][鹿][蝶]。使用[袖中牌]獲得的“部隊射程+2”效果，無法驅散。本場戰鬥中，每消耗過任意1個[豬]或[鹿]或[蝶]，英雄暴擊率提升1%（最高10%）。

## Rune / 鑄紋 skill (ZH)
- **凝月斂輝** — 智力+5%，回合開始時，若周圍1圈範圍內存在2名及以上其他友軍，天賦施加[豬][鹿][蝶]的範圍縮減為1圈。

## Soldiers
- EN: Elite Lancer, Vanguard Lancer, Treant Guard, Elven Spear Thrower, Elf, Elf Master, Firebrand Sniper, Witch, Sorceress, Fairy Spirit Prophet, Inquisitor, Bishop, Shrine Maiden, Radiant Preacher, Conjurer, Poison Bat Mage SP, Dark Alchemist SP, Mountain squad
- soldier bonus from hero: HP 20% ATK 40% DEF 15% MDEF 25%
- ZH: 毒蝠術師SP, 禁忌鍊金師SP, 樹人守衛, 仙靈預言者, 火弩狙擊手, 巫女, 精靈擲矛手, 咒法術士, 輝光聖者, 山罡救援隊

## Bonds
- DEF bond partner: Azusa | ATK bond partner: Sissi White
- heart bond lv4 (ZH): 月隱謫仙：本部隊有弱化狀態時，戰鬥中遭受傷害降低10%。 / 月之賢人：受到近戰攻擊時，遭受物理傷害降低10%。
- heart bond lv7 (ZH): 月隱謫仙：與具有“弱化效果”的部隊戰鬥時，傷害提升10%。 / 月之賢人：部隊血量低於70%時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Clock, Full Moon
- stars PvE/PvP: 3/2
- weapon: Scepter of Divinity, Red Moon
- armor: Nebulous Robe, Tennyo's Robe
- helm: Tennyo's Headdress, Glory of the World
- accessory: Vidar's Rose, Dimensional Jewel
- soldiers: Firebrand Sniper, Fairy Spirit Prophet, Sorceress, Shrine Maiden

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 魔法輸出, 再行動, 地形效果, 3星, 養成度低
- 法師輸出。只有 1 顆技能、白字能力值很低、3 星、戰力 4234——還沒練。沒有超絕。名字是白的。從文字推的，沒在戰鬥裡驗過
