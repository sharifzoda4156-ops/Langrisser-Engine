# Tourmilque / Тормил / 托米爾克

names: Tourmilque | Тормил | 托米爾克
rarity: SSR
unit_type: Mage / 法師
factions: Origin of Light / 光之起源, Yeless Legends / 傳說彼端, Mythical Realm / 超凡領域
gender: female
series_part: М3 | forge(Ковка): forge | SP: -
forge_weapon_types: staff, hammer | forge_armor: cloth
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Primal Resonance** — INT increases by (5,10,15,20)%. Starts with 2 [Perceptual] and 2 [Rational]. When [Perception] is greater than or equal to [Rational], the unit's range is increased +1, and after actively attacking and dealing damage, HP is restored equal to (1.5,2,2.5,3)x INT for allies within 3 blocks. When [Rational] is greater than or equal to [Perception], the unit's range is increased +1, and at the start of battle, a fixed damage equal to (0.5,0.8,1.1,1.5)x INT is dealt to the enemy once before the battle. After an allied unit takes an action, if it actively attacked on its turn, convert 1 [Rational] to [Perceptual]; otherwise converts 1 [Perceptual] to [Rational]. ([Perceptual] and [Rational] cannot be dispelled, ignore immunity, and stacks a total of 4 times.)
- ZH: **萬物共鳴** — 智力提升5%，初始擁有2個[感性]與2個[理性]。自身[感性]數量大於等於[理性]時，部隊射程+1，主動攻擊造成傷害後，為周圍3格內其他友軍恢復生命值，恢復量為自身智力的1.5倍；自身[理性]數量大於等於[感性]時，部隊射程+1，主動攻擊進入戰鬥時，戰前對敵軍造成一次[固定傷害]，傷害值為自身智力的0.5倍。全場其他友軍行動結束時，若回合內主動攻擊過，將自身擁有的1個[理性]轉化為[感性]；反之，將1個[感性]轉化為[理性]。（[感性]與[理性]不可驅散，無法免疫，共用4層累積上限）

## Classes (max-level base stats)
- Всеведущий [mage] HP 3644 ATK 256 INT 566 DEF 255 MDEF 364 SKL 96 | range 2 | move 3 (ходьба)
  - bond lv4: When unit has more than 80% HP, the chance to get critical hit is reduced by 10%. | bond lv7: When a unit's HP is below 70%, damage dealt in battle increases by 10%
- Нерожденный панегирик [holy] HP 3344 ATK 256 INT 566 DEF 275 MDEF 341 SKL 96 | range 2 | move 3 (ходьба)
  - bond lv4: If an enemy has a lower % of HP than you, damage taken is reduced by 10% upon entering combat. | bond lv7: Healing effects +10%.
- ZH 全視者: HP 3644 ATK 256 INT 566 DEF 255 MDEF 364 SKL 96 | move 3 range 2
- ZH 未世的祈頌: HP 3334 ATK 256 INT 566 DEF 275 MDEF 341 SKL 96 | move 3 range 2
- ZH 行吟歌者 (lower class)
- ZH 慈悲者 (lower class)
- ZH 觀測者 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Omen of Calamity** (Предзнаменование бедствия) | type: magical damage | cost: 2 | range: 2 | area: one target | cd: 2
  [Magic Damage] Attacks one enemy, dealing 1.5x damage. Also gains an additional effect depending on the current number of [Perceptual] and [Rational]: When [Perceptual] is greater than or equal to [Rational], after performing the action, 2 debuffs are removed from other allied units within 3 cells. When [Rational] is greater than or equal to [Perceptual], ignores 20% of the enemy's MDEF in this battle.
- [0 (base)] **Blade of Freedom** (Клинок свободы) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks an enemy unit, dealing 1.4x damage. Before the battle, prohibits the enemy from using passive skills for 1 turn
- [1A] **Dispel** (Рассеивание) | type: assist | cost: 2 | range: 2 | area: 3 | cd: 1
  [Assist] Active skill. Restores HP of several units within range (1.5x of the caster's INT). Removes 3 debuffs.
- [1C] **Parry** (Парирование) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Receives all physical attacks instead of adjacent allied units. When attacked, 7% of your ATK is added to DEF.
- [2A] **Dawn of the Unbound** (Рассвет несвязанных) | type: magical damage | cost: 3 | range: 2 | area: one target | cd: 3
  [Passive] After taking an action, if [Perceptual] equal to [Rational], the cooldown of skills used that turn is reduced by 1. [Magic Damage] Attacks one enemy, dealing 1.7x damage. Also receives an additional effect depending on the current number of [Perceptual] and [Rational]: If [Perceptual] is greater than or equal to [Rational], 3 buffs are removed from the enemy before the battle. If [Rational] is greater than or equal to [Perceptual], applies 3 random debuffs to the enemy before the battle. If this attack is not protected, the [Teleportation] effect is applied after the battle: teleports the enemy to a random location within 3 blocks of the target. After using this skill, converts all [Perceptual] or [Rational] into others, whichever is higher.
- [2A] **Protect** (Защита) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Physical damage taken is reduced by 5%. When nearby friendly units are physically attacked, enters the battle in their place.
- [2C] **Mass Heal** (Массовое исцеление) | type: heal | cost: 2 | range: 3 | area: 3 | cd: 1
  [Healing] Active skill. Restores HP of several units within range (3x caster INT). Removes 1 debuff.
- [2C] **Neutralizing Fire** (Нейтрализующий огонь) | type: phys. dmg | cost: 2 | range: 2 | area: Single | cd: 2
  [Physical Damage] Attacks one enemy, dealing 1.25x damage. When this unit is in defensive terrain, deals fixed damage once before the start of battle. (Damage is equal to 1x ATK of the Hero).
- other personal skills (3C / transformed / not slotted):
  - **Rhythm of Life** (Ритм жизни) | type: active | cost: 1 | range: on self | area: one target | cd: 4
  [Active] Active skill. Converts 1 [Perceptual] or [Rational] to another, whichever is higher. Also gains "deals 20% more damage" and "reflected damage taken from an active attack is reduced by 30%" for 2 turns. Can move an additional 2 tiles and attack again after use. (After using this skill, any buffs on the hero do not lose their turn counter.)

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **生息律調** | 主動 | cost 1 | cd 4 | range 自身 | area 單體
  [主動]主動使用，將[感性]與[理性]中數量較多的向另一種進行轉化，轉化數量為1個，並獲得“造成傷害提升20%”“主動攻擊遭受傷害、遭受反彈傷害降低30%”，持續2回合。使用後可以額外行動2格，可再次攻擊。（使用此技能後，身上攜帶的強化效果回合數不會減少）

## Exclusive equipment
- EN: **Silent Confession** (body) HP 34, DEF 5 — HP +10%. At the start of the turn, converts 1 stack of [Perceptual] or [Rational] (whichever is lower) into another. The smaller the difference in the [Perceptive] and [Rational] stacks, the more the damage dealt by the hero increases (up to 10% for equal stacks).
  - unique/forge skill: INT +10%. For each transformation of [Perception] or [Rational], gain +1 attack range and a 5% increase in damage dealt. Lasts 1 turn, stacks up to 2 times and cannot be removed.
- EN alt: **Silent Confession** (body) HP 364, DEF 65 — HP +10%. At the start of the turn, converts 1 stack of [Perceptual] or [Rational] (whichever is lower) into another. The smaller the difference in the [Perceptive] and [Rational] stacks, the more the damage dealt by the hero increases (up to 10% for equal stacks).
- ZH: **沉默的告白** (護甲) lv1 {'生命': 34, '防禦': 5} — 心韻流轉: 生命+2%。回合開始時將[感性]與[理性]中數量較多的向另一種進行轉化，轉化數量為1個。[理性]與[感性]數量相差越少時，英雄造成傷害越高，最高提升10%。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Elf, Elf Master, Firebrand Sniper, Traumaturge, Witch, Wizard, Sorceress, Fairy Spirit Prophet, Inquisitor, Bishop, Fighting Monk, Wild Expedition, Radiant Preacher, Fire Witch SP, Sky Archer SP
- soldier bonus from hero: HP 20% ATK 40% DEF 15% MDEF 25%
- ZH: 熔火巫徒SP, 靈宗鬥僧, 仙靈預言者, 魔晶術士, 火弩狙擊手, 荒野考察隊, 輝光聖者

## Bonds
- DEF bond partner: Jessica | ATK bond partner: 
- this hero is the DEF-bond for: ; ATK-bond for: Elisse
- heart bond lv4 (ZH): 全視者：部隊血量高於80%時，遭受暴擊率降低10%。 / 未世的祈頌：與血量百分比低於自身的部隊交戰時，進入戰鬥後遭受傷害降低10%。
- heart bond lv7 (ZH): 全視者：部隊血量低於70%時，進入戰鬥後傷害提升10%。 / 未世的祈頌：治療效果提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Breeze, Thorns
- stars PvE/PvP: 3/3
- weapon: Scepter of Divinity, Gift of Eternal Life
- armor: Tennyo's Robe, The Reaper's New Clothes
- helm: Tennyo's Headdress, Electric Headwear
- accessory: Draupnir, Dimensional Jewel
- soldiers: Firebrand Sniper, Fairy Spirit Prophet, Crystal Warlock, Fighting Monk

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 魔法輸出, 再行動, 治療(攻擊附帶), 固定傷害, 3星, 養成度低
- 法師輸出。只有 1 顆技能、白字能力值很低、3 星、戰力 4252——還沒練。沒有超絕。名字是白的。從文字推的，沒在戰鬥裡驗過
