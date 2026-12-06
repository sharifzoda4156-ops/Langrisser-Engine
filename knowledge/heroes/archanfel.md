# Archanfel / Алканфель / 阿卡菲爾

names: Archanfel | Алканфель | 阿卡菲爾
rarity: SSR
unit_type: Demon / 魔物
factions: Yeless Legends / 傳說彼端, Mythical Realm / 超凡領域, Time Nexus / 時空樞紐
gender: male
series_part:  | forge(Ковка): - | SP: -
forge_weapon_types: staff | forge_armor: cloth
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **The price of salvation** — Ignores class deficiencies and increases INT (10%, 13%, 16%, 20%). Using the skill will not cause it to cooldown. Initially has 15 layers of [Energy]. To use a skill, you need to expend [Energy] equal to the skill's cooldown. At the end of the action, you can choose to go into a “sleep” state: “Unable to attack, move, or use skills. Upon completion, the unit’s HP is restored and (8, 10, 12, 15) layers of [energy] are added.” The sleep lasts 1 round. (Cannot be immune and cannot be removed)
- ZH: **救世的代價** — 部隊無視兵種剋制，智力提升10%使用技能不會使其進入冷卻，初始擁有15層[能量]，釋放技能需要消耗等同於技能冷卻的[能量]。行動結束時，可以選擇進入“沉眠”狀態：“無法攻擊、移動及使用技能，移除時部隊生命重置，並獲得8層[能量]”，持續1回合。（以上效果均無法免疫，不可驅散）

## Classes (max-level base stats)
-  [demon] HP 4105 ATK 260 INT 590 DEF 291 MDEF 340 SKL 110 | range 2 | move 4 (полет)
  - bond lv4: While in the [Danger Zone], the chance to get critical hit is reduced by 10%. | bond lv7: When a unit has 100% HP, damage dealt increases by 10%.
- ZH 孤高的超王: HP 4105 ATK 260 INT 590 DEF 291 MDEF 340 SKL 110 | move 4 range 2
- ZH 獸神之首 (lower class)
- ZH 原初造物 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Energy Beam Deflector** (Дефлектор энергетического луча) | type: passive | cost: 1 | range:  | area:  | cd: 
  [Passive] When attacked and entering battle, 2 layers of [Energy] are consumed, the damage received in this battle is reduced by 20%, and 30% of the damage received is reflected.
- [0 (base)] **Spatial Cloak** (Пространственный плащ) | type: active | cost: 2 | range: on self | area: one target | cd: 4
  [Passive] When [Energy] is at least 5 stacks, the hero cannot die and falls into “sleep” when triggered. (Triggers up to 1 time per battle) [Active] Actively use to gain [Command]: “Other friendly units within 2 tiles cannot be attacked by enemy skills outside of 3 blocks; When an enemy moves within the command's range, an additional 1 movement point will be spent." Lasts 1 turn.
- [0 (base)] **Mass Protect** (Массовая защита) | type: assist | cost: 2 | range: 3 | area: 3 | cd: 2
  [Assist] Active skill. Increases the DEF of multiple units within range by 20%. Immunity to the effects of reducing DEF and MDF, as well as the prohibition of healing. Lasts 2 turns.
- [0 (base)] **Meteor** (Метеорит) | type: mag. dmg | cost: 2 | range: 3 | area: 4 | cd: 5
  [Mag. damage] Attacks multiple enemies within range, dealing 0.36x AoE damage. Applies additional damage to infantry. When an enemy takes an action on their next turn, they take a fixed damage equal to 20% of their max. HP.
- [0 (base)] **Fair Fight** (Честный бой) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] If you have more than 90% HP before the battle and your DEF is higher than the enemy's, you can attack first.
- [1B] **Shadow Raid** (Теневой рейд) | type: phys. dmg | cost: 2 | range: 2 | area: Single | cd: 2
  [Phys. damage] Ignores the guard effect and directly attacks the enemy hero, dealing 1.3x damage.
- [2B] **Descent** (Понижение) | type: active | cost: 2 | range: 5 | area: one target | cd: 4
  [Passive] When a talent choice triggers and enters the sleep effect, it can be teleported to other allie within a 5 square radius and designated target as [Proxy]: "Take all attacks from enemies to the Archanfel within a 3 square radius and ignore class type disadvantages." , lasts 2 turns. [Active] Actively use it to teleport to other unit. You can move another 3 tiles and attack again. When using this skill, 1 [energy] will be consumed for every 1 square between the target and the hero. (After using this skill, the talent selection to enter the sleep effect at the end of the action will not be triggered, and the number of buff rounds will not be reduced)
- [2B] **Spatial Compression** (Пространственное сжатие) | type: magical damage | cost: 3 | range: 3 | area: 4 | cd: 5
  [Passive] At the start of the turn, for every 5 layers of [Energy] you have, the damage dealt that turn will be increased by 10%. (up to 40%) [Magic Damage] Attacks multiple enemies within range, dealing 0.4 AoE damage and causing a [Teleportation] effect, causing the location of the affected enemies to change. At the same time, the special effect [Unstable Space] is applied to the center of the target for 1 round: “[Command] Enemies within 2 tiles around have a 30% chance of being randomly teleported to an adjacent cell at the end of the action.” ([Unstable Space] has higher priority for terrain coverage)
- other personal skills (3C / transformed / not slotted):
  - **Psychic Blast** (Психический взрыв) | type: magical damage | cost: 1 | range: 2 | area: one target | cd: 3
  [Magic Damage] Attacks one enemy, dealing 1.5x damage, increasing damage to soldiers by 20%. Before the battle, reduces the enemy's ATK and INT by 20% for 2 turns. (This skill is not affected by melee damage reduction)

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **群體強化** | 支援 | cost 2 | cd 2 | range 3格 | area 3格
  [支援]主動使用，使得範圍內多個部隊攻擊、智力提升20%，且免疫“攻擊、智力降低”、“無法使用主動技能”，持續2回合。
- **冥想** | 被動 | cost 1 | cd None | range None | area None
  [被動]當部隊生命值高於90%時，智力、魔防提升10%。
- **黑洞** | 魔法傷害 | cost 2 | cd 5 | range 3格 | area 4格
  [魔法傷害]攻擊範圍內多個敵軍，造成0.36倍的範圍傷害。對每個部隊分別造成2個隨機的弱化效果。
- **念能爆破** | 魔法傷害 | cost 1 | cd 3 | range 2格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.5倍傷害，對士兵造成的傷害提升20%。戰前使敵軍攻擊、智力降低20%，持續2回合。（本次戰鬥部隊不會受到近戰傷害減免影響）
- **降臨** | 主動 | cost 2 | cd 4 | range 5格 | area 單體
  [被動]觸發天賦選擇進入沉眠效果時，可以傳送至5格範圍內其他友軍附近，並指定其為[代行者]：“替3格範圍內的施加者承受所有攻擊，部隊無視兵種剋制”，持續2回合。[主動]主動使用，傳送至其他部隊附近，可以額外行動3格，可再次攻擊。使用該技能時，目標與自身每間隔1格，額外消耗1[能量]。（使用此技能後，行動結束時不會觸發天賦選擇進入沉眠效果，身上攜帶的強化效果回合數不會減少）
- **暗鐮** | 魔法傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.3倍傷害。無視敵軍30%的魔防。戰後，恢復造成傷害的50%的生命值。
- **能量光束反射** | 被動 | cost 1 | cd None | range None | area None
  [被動]被攻擊進入戰鬥時，消耗2層[能量]，本次戰鬥遭受傷害降低20%，反彈受到傷害的30%。
- **空間遮罩** | 主動 | cost 2 | cd 4 | range 自身 | area 單體
  [被動][能量]不低於5層時，無法被致命一擊，觸發時進入“沉眠”。（每場戰鬥最多觸發1次）[主動]主動使用，獲得[指揮]:“周圍2格範圍內其他友軍，無法被其3格以外敵軍技能鎖定為目標；敵軍移動至指揮範圍內時，額外消耗1點移動力”，持續1回合。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Elven Spear Thrower, Witch, Sorceress, Crystal Warlock, Poison Bat Mage, Deck Gunner, Skeleton Archer, Hellfire Archer, Mist Spirit, Glacial Elemental, Giant Insect Demon, Lobster Behemoth SP
- soldier bonus from hero: HP 30% ATK 35% DEF 25% MDEF 10%
- ZH: 毒蝠術師, 魔晶術士, 迷霧幽魂, 冰川元素, 甲板炮手, 精靈擲矛手, 魔蟲巨衛

## Bonds
- DEF bond partner:  | ATK bond partner: 
- heart bond lv4 (ZH): 孤高的超王：自身處於[危險範圍]內，遭受暴擊率降低10%。
- heart bond lv7 (ZH): 孤高的超王：部隊血量100%時，傷害提高10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Breeze, Magic, Thorns
- stars PvE/PvP: 2/4
- weapon: Miracle Staff, Red Moon, Night Bloom
- armor: Tennyo's Robe
- helm: Glory of the World, Star crown, Tennyo's Headdress
- accessory: Draupnir, Vidar's Rose, Swordsmith's Medal
- soldiers: Crystal Warlock, Elven Spear Thrower, Glacial Elemental, Deck Gunner

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 魔法輸出, 無視兵種剋制, 技能不進冷卻(能量制), 傳送自身, 再行動, 反彈傷害, 指揮(防遠程點名), 3星, 養成度低
- 魔物法系：無視兵種剋制，技能不進冷卻、改成花[能量]（開場 15 層，用完要沉眠一回合回 8 層）。空間遮罩（沒帶）讓周圍 2 格友軍不會被 3 格外的敵人技能點到。3 星、戰力 5240。沒有超絕。名字是白的（合作角色）。從文字推的，沒在戰鬥裡驗過
