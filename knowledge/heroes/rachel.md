# Rachel / Рэйчел / 蕾伽爾

names: Rachel | Рэйчел | 蕾伽爾
rarity: SP
unit_type: Mage / 法師
factions: Protagonist Halo / 主角光環, Yeless Legends / 傳說彼端
gender: female
series_part: Л45 | forge(Ковка): forge | SP: SP
forge_weapon_types: staff, hammer | forge_armor: cloth
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Mystical vessel** — Increases damage dealt by (10,15,20,30)%. After dealing damage, removes (1,1,1,2) debuff from all allies within a radius of 3 tiles and heals for a number of HP equal to (1.5,2,2.5,3)x Rachel's INT.
- ZH: **自然魔導學** — 攜帶技能無視cost限制。造成傷害提升30%。初始擁有1層[自然魔種]。回合開始時獲得1層[自然魔種]，可疊加3層。行動結束時，可以消耗[自然魔種]，在最多2個目標位置生成2回合的特殊效果[荊棘]或[果實]，若本回合未造成過傷害，可以再次攻擊（[觸發冷卻]再行動效果需要間隔2回合才可以再次觸發）。敵軍死亡時，會在所在位置生成特殊效果[果實]。[荊棘]:“[指揮]周圍2格範圍內的友軍進入戰鬥前，對目標造成自身攻擊+智力1倍的[固定傷害]。”[果實]:“[指揮]周圍2格範圍內的友軍，行動結束時驅散2個弱化效果，並恢復施加者智力3倍的生命值。”上述地形效果同樣擁有：“[指揮]周圍2格範圍內的敵軍無法觸發再行動效果，受到的[固定傷害]無法免疫並使友方SP蕾伽爾隨機技能冷卻時間-1”。（擁有較高地形覆蓋優先順序，無法免疫效果對百分比[固定傷害]無效）
- SP talent EN: **Natural Magic** — Skills ignore cost restrictions. Damage dealt is increased by (10, 15, 20, 30)%. Starts with 1 stack of [Nature Seeds]. Gains 1 stack at the start of each turn (up to a maximum of 3). At the end of the action can use [Nature Seeds] to apply a special terrain effect [Thorns] or [Fruits] to 2 locations for 2 turns (range 5 tiles). If no damage is dealt during the turn, can attack again (this ability has a cooldown of (3, 3, 2, 2) turns). When any enemy dies a special terrain effect [Fruits] is generated at their location. [Thorns]: [Command] Friendly units within a 2-tile radius deal fixed damage equal to 1x Rachel's ATK+INT to the target before entering combat. [Fruits]: [Command] If friendly units end their action within a 2-tile radius they remove 2 debuffs from themselves and restore HP equal to 3x Rachel's INT. Both terrain effects have the effect [Command]: Enemies within a 2-tile radius cannot activate the repeat-action effect; received fixed damage cannot be immune and Rachel's random skill cooldown -1 when an enemy receives fixed damage (the immunity restriction to fixed damage does not apply to percentage-based fixed damage). (note: Природная магия)

## Classes (max-level base stats)
- Мистическое ядро [mage] HP 3838 ATK 267 INT 516 DEF 239 MDEF 423 SKL 117 | range 2 | move 3 (полет)
  - bond lv4: When forced into battle, magic damage taken is reduced by 10%. | bond lv7: When this unit has 100% HP, damage dealt increases by 10%.
- Оракул [holy] HP 3355 ATK 321 INT 487 DEF 248 MDEF 423 SKL 90 | range 2 | move 3 (ходьба)
  - bond lv4: AoE damage taken is reduced by 10% | bond lv7: Healing effects +10%.
- ZH 初綻的聖約: HP 4170 ATK 263 INT 583 DEF 241 MDEF 425 SKL 119 | move 3 range 2
- ZH 魔能核心: HP 3838 ATK 267 INT 516 DEF 239 MDEF 423 SKL 117 | move 3 range 2
- ZH 神使: HP 3355 ATK 321 INT 487 DEF 248 MDEF 423 SKL 90 | move 3 range 2
- ZH 魔法容器 (lower class)
- ZH 主教 (lower class)
- ZH 聖徒 (lower class)
- ZH 修女 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Holy Missile** (Святой снаряд) | type: mag. dmg | cost: 2 | range: 6 | area: Straight line | cd: 3
  [Mag. damage] Attacks all enemies in 1 straight line, dealing 0.33x AoE damage. Particularly effective against demons. Also removes 1 buff.
- [0 (base)] **Shield Bash** (Удар щитом) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 3
  [Phys. damage] Attacks one enemy, dealing 1x damage. Before entering battle, stuns the enemy for 1 turn.
- [1A] **Shadow Raid** (Теневой рейд) | type: phys. dmg | cost: 2 | range: 2 | area: Single | cd: 2
  [Phys. damage] Ignores the guard effect and directly attacks the enemy hero, dealing 1.3x damage.
- [1B] **Dispel** (Рассеивание) | type: assist | cost: 2 | range: 2 | area: 3 | cd: 1
  [Assist] Active skill. Restores HP of several units within range (1.5x of the caster's INT). Removes 3 debuffs.
- [1C] **Meteor** (Метеорит) | type: mag. dmg | cost: 2 | range: 3 | area: 4 | cd: 5
  [Mag. damage] Attacks multiple enemies within range, dealing 0.36x AoE damage. Applies additional damage to infantry. When an enemy takes an action on their next turn, they take a fixed damage equal to 20% of their max. HP.
- [2A] **Consecration** (Посвящение) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] After combat, has a 40% chance to restore the HP of all other friendly units (15% of their max HP).
- [2A] **Prayer** (Молитва) | type: heal | cost: 2 | range: 3 | area: 6 | cd: 3
  [Assist] Active skill. Heals multiple units in a large area. Restores HP equal to 4x the caster's INT and restores 20% of HP upon completion of the action. Lasts 2 turns.
- [2B] **Last Stand** (Последний бой) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] If a unit's HP is below 50% when entering battle, DEF and MDEF are increased by 10%.
- [2B] **ATK Break** (Прорыв АТК) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Before battle, there is a 50% chance to reduce the enemy's ATK and INT by 20%. Lasts 1 turn.
- other personal skills (3C / transformed / not slotted):
  - **Runic Void** (Руническая пустота) | type: magical damage | cost: 3 | range: on self | area: 5 | cd: 5
  [Mag. Damage] Deals 0.3x AoE damage to all enemies within a 5 cell radius. The damage increases as you get closer to the target. Damage increases by 10% per 1 square (up to 50%) Casts [Magic Resonance] on the enemy 5 times: After taking an action on your next turn, you take fixed damage equal to 0.5x Rachel's INT. May overlap. Lasts 2 turns.

## SP skills (EN)
- **Nature's Madness** (Природное безумие) | type: magical damage | cost: 2 | range: self | area: 4 | cd: 5
  [Passive] For each friendly [Thorns] or [Fruits] terrain effect on the field attack range increases by +1 (maximum +4). With 4 terrain effects the area of skills increases by +1. [Mag. Damage] Deals 0.36x AoE damage to all enemies within range and applies the [Thorns] effect to them: at the end of the action a [Thorns] terrain effect will be created at the location (the effect cannot be removed). If an enemy is within the range of a friendly [Thorns] or [Fruits] terrain effect when they receive damage from this skill they take an additional fixed amount of damage equal to 2x Rachel's INT.
- **Blessing of Life** (Благословение жизни) | type: magical damage | cost: 2 | range: 2 | area: one target | cd: 2
  [Passive] After dealing damage, at the end of the turn removes 1 debuff from all allies within the [Thorns] or [Fruits] terrain effect and restores their HP equal to 3x Rachel's INT. [Mag. Damage] Attacks one enemy dealing 1.5x damage. If the target is within the [Thorns] or [Fruit] terrain effect it additionally removes 3 buffs before combat and after combat places 'Mobility -2' and the 'inability to use Guard effect' on the target for 2 turns. Cannot be dispelled.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **雷擊** | 魔法傷害 | cost 1 | cd 1 | range 2格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.5倍傷害，對「騎兵」有特效。
- **超魔導空間** | 魔法傷害 | cost 3 | cd 5 | range 自身 | area 5格
  [魔法傷害]對自身周圍5格內的所有敵軍造成0.3倍的範圍傷害。距離目標越近，則傷害越高，每相隔少1格距離傷害提高10%（最高提高50%）。並使敵軍獲得5個[魔力餘波]:“下回合行動結束時，受到蕾伽爾智力0.5倍的[固定傷害]，可累積”，持續2回合。
- **聖言** | 魔法傷害 | cost 2 | cd 1 | range 2格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.5倍傷害，對「魔物」有特效。戰後，為生命最低的友軍恢復生命。恢復量為施法者智力的4倍。
- **暗鐮** | 魔法傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.3倍傷害。無視敵軍30%的魔防。戰後，恢復造成傷害的50%的生命值。
- **魔防應援** | 被動 | cost 1 | cd None | range None | area None
  [被動]行動結束時，使相鄰的1個友軍"魔防"提升20%，且免疫:“暈眩”，“無法遭受強化效果”，“移動力降低”，持續1回合。
- **魔力震盪** | 魔法傷害 | cost 2 | cd 5 | range 3格 | area 4格
  [魔法傷害]攻擊範圍內多個敵軍，造成0.36倍的範圍傷害。對「法師」和「僧侶」有特效。並使敵軍"魔防"降低30%，持續2回合。
- **冥想** | 被動 | cost 1 | cd None | range None | area None
  [被動]當部隊生命值高於90%時，智力、魔防提升10%。
- **破邪** | 魔法傷害 | cost 2 | cd 3 | range 3格 | area 3格
  [魔法傷害]暴擊率提升15%，攻擊範圍內多個敵軍，造成0.3倍的範圍傷害，並驅散1個強化狀態。對「魔物」有特效。
- **奉獻** | 被動 | cost 1 | cd None | range None | area None
  [被動]戰鬥後，40%的機率恢復我方其他部隊的生命。恢復量為部隊生命上限的15%。
- **福音** | 支援 | cost 2 | cd 2 | range 3格 | area 單體
  [支援]主動使用，使得單個部隊的攻擊、智力、防禦提升20%，且免疫所有弱化效果，持續2回合。
- **生命祝福** | 魔法傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [被動]主動造成傷害後，在行動結束時驅散友方植物地形效果指揮範圍內的所有友軍1個弱化效果，並治療自身智力3倍的生命值。[魔法傷害]攻擊單個敵軍，造成1.5倍傷害，戰前若目標處於友方植物地形效果指揮範圍內，則額外驅散該目標3個強化效果。戰後對敵軍施加移動力-2，且無法進行護衛，持續2回合，不可驅散。
- **自然狂潮** | 魔法傷害 | cost 2 | cd 5 | range 自身 | area 4格
  [被動]場上每存在1個友方植物地形效果，部隊射程+1（最大+4），存在4個友方植物地形效果釋放範圍技能時，技能範圍+1。[魔法傷害]對自身周圍4格內的所有敵軍造成0.36倍範圍傷害，並使命中的敵軍“下次行動結束時，在所處位置生成特殊效果[荊棘]”，不可驅散，若命中的敵軍處於友方植物地形效果指揮範圍內，則額外造成自身智力2倍的[固定傷害]。

## Exclusive equipment
- EN: **Protective rune suit** (body) HP 34, DEF 5 — HP +5%. When forced into battle by a melee attack, deals fixed damage to the enemy 1 time equal to 1x Hero's INT.
  - unique/forge skill: INT +10%. After actively entering battle, inflict the target with 3 stacks of [Arcane Resonance].
- EN alt: **Protective rune suit** (body) HP 583, DEF 54 — HP +5%. When forced into battle by a melee attack, deals fixed damage to the enemy 1 time equal to 1x Hero's INT.
- ZH: **魔導防護服** (護甲) lv1 {'生命': 34, '防禦': 5} — 防護反射: 生命+1%。被近戰攻擊進入戰鬥前，對敵軍造成1次固定傷害，傷害值為英雄智力的1倍。

## Rune / 鑄紋 skill (ZH)
- **激蕩魔導** — 智力+10%；主動進入戰鬥後，使得敵軍獲得3個[魔力餘波]。

## Soldiers
- EN: Pegasus Rider, Holy Pegasus, Angel, Ballista, Dark Elf, Dark Elf Sniper, Firebrand Sniper, Traumaturge, Witch, Sorceress, Dark Alchemist, Crystal Warlock, Fairy Spirit Prophet, Inquisitor, Bishop, Fighting Monk
- extra in SP: Conjurer
- soldier bonus from hero: HP 10% ATK 30% DEF 20% MDEF 40%
- ZH: 咒法術士, 火弩狙擊手, 天空射手, 天使, 魔晶術士, 禁忌鍊金師, 靈宗鬥僧, 仙靈預言者, 禁忌鍊金師SP

## Bonds
- DEF bond partner: Angelina | ATK bond partner: Landius
- this hero is the DEF-bond for: Lambda, Ricky; ATK-bond for: Landius
- heart bond lv4 (ZH): 魔能核心：受到攻擊進入戰鬥時，遭受魔法傷害降低10%。神使：遭受範圍傷害降低10%。初綻的聖約:部隊血量100%時，遭受傷害降低10%。
- heart bond lv7 (ZH): 魔能核心：部隊血量100%時，傷害提高10%。神使：治療效果+10%。初綻的聖約:部隊血量高於80%時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Breeze, Clock
- stars PvE/PvP: 4/3
- weapon: Red Moon
- armor: Tennyo's Robe, Rachel (exclusive)
- helm: Tennyo's Headdress, Odin's Battle Helm, Witch's Reminiscence
- accessory: Twilight Star
- soldiers: Sorceress

## Recommended SP build (bannernews)
- enchant sets: Morning Glory, Thorns, Full Moon
- stars PvE/PvP: 4/4
- weapon: Scepter of Divinity, Red Moon
- armor: Flame Spirit Robe, Regal Regalia, Ritual of Confusion, Twilight Guard
- helm: Tennyo's Headdress, Demon Hunter`s Hat, Electric Headwear, Star crown
- accessory: Holy Ring, Astral Tesseract, True Cross, Creeping Tide
- soldiers: Conjurer, Dark Alchemist SP, Sky Archer, Bishop SP, Crystal Warlock

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 範圍魔法, 固定傷害, 地形效果(植物), 封敵軍再行動, 治療, 驅散弱化, 驅散強化, 禁護衛, 降移動, 再行動
- 範圍魔法輸出兼輔助：智力與魔防都 S，兩顆以自己為中心的大範圍技（5 格、4 格）；在地上種[荊棘]（周圍友軍進戰鬥前打固定傷害）與[果實]（周圍友軍行動結束解弱化、回血），而且這些植物周圍 2 格的敵人**不能觸發再行動**。從文字推的，沒在戰鬥裡驗過
