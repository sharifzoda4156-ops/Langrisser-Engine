# Gazesuccubus / Глаз обмана / 幽瞳幻惑使

names: Gazesuccubus | Глаз обмана | 幽瞳幻惑使
rarity: LLR
unit_type: Demon / 魔物
factions: Dark Reincarnation / 黑暗輪迴, Meteor Strike / 流星直擊, Mythical Realm / 超凡領域
gender: female
series_part:  | forge(Ковка): - | SP: -
forge_weapon_types: bow, knife | forge_armor: light
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Mesmerize** — Damage dealt increases by (15, 20, 25, 30)%. When other units on the field fight with units, against which they have advantage if Gazesuccubus has already committed action in this turn, she can act again (once per turn). At the end of the action you can select two units and exchange their hero classes. Effect lasts 3 turns and cannot be dispel. [CD Trigger] This effect can activate again only after 1 turn. [Change class] It is considered as buff, after receiving damage from attack duration is reduced by 1 turn.
- ZH: **幻惑** — 造成傷害提升30%。全場其他部隊與剋制部隊交戰後，若自身本回合已經行動過，可以再次行動，每回合1次。行動結束時，可以選擇兩個部隊使雙方英雄兵種互換，持續3回合，不可驅散。（[觸發冷卻]該效果需要間隔1個回合才能再次觸發；[兵種變換]視為強化效果，被攻擊受到傷害後減少1回合持續時間）。

## Classes (max-level base stats)
-  [demon] HP 4110 ATK 605 INT 256 DEF 320 MDEF 300 SKL 210 | range 2 | move 3 (ходьба)
  - bond lv4: When actively attacking and entering battle, damage received is reduced by 10%. | bond lv7: When fighting enemies with a debuff, damage dealt is increased by 10%.
-  [assasin] HP 3796 ATK 605 INT 256 DEF 296 MDEF 300 SKL 230 | range 2 | move 3 (ходьба)
  - bond lv4: When attacked by an enemy with a debuff, damage taken is reduced by 10%. | bond lv7: When HP is 100%, damage increases by 10%.
- ZH 攫命惑心者: HP 4110 ATK 605 INT 256 DEF 320 MDEF 300 SKL 210 | move 3 range 2
- ZH 幽視暗裁者: HP 3796 ATK 605 INT 256 DEF 296 MDEF 300 SKL 230 | move 3 range 2
- ZH 詭影邪姬 (lower class)
- ZH 媚視之刺 (lower class)
- ZH 錐心者 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Mindbender** (Повелитель разума) | type: physical damage | cost: 2 | range: all | area: straight | cd: 3
  [Passive] At the end of the turn, the closest enemy hero on straight lines gets effect 'Lose control' if hero class matches the unit's hero class, (effect removed when any allied unit end move within 1 tile of the target). Lasts 1 turn, cannot be dispel. In PVE this effect is replaced by 'Received damage increases by 30%'. [Physical damage] Attacks all enemies on the straight line, dealing 0.3x AoE damage and changing their hero class to unit's hero class for 3 turns. [Change class] It is considered as buff, after receiving damage from attack duration is reduced by 1 turn.
- [0 (base)] **Thunder Storm** (Грозовой шквал) | type: mag. dmg | cost: 2 | range: 3 | area: 3 | cd: 3
  [Mag. damage] Attacks multiple enemies within range, dealing 0.3x AoE damage. Applies additional damage to cavalry. Reduces enemy DEF by 20% for 2 turns.
- [1A] **Broken Blade** (Сломанный клинок) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 3
  [Phys. damage] Attacks one enemy, dealing 1.5x damage. After the battle, enemy damage dealt is reduced by 20%. Lasts 2 turns.
- [1C] **Soul-Consuming Gaze** (Пожирающий взгляд) | type: physical damage | cost: 3 | range: 2 | area: one target | cd: 3
  [Command] All allies units on the field get +10% to the effect of advantage. When fighting an enemy consisting from mixed forces, ignores guard. [Physical damage] Attacks a single enemy, dealing 1.8x damage. Before battle convert 3 enemy buffs into random strong debuffs. If in this battle the hero has advantage over the enemy, target cannot activate effect [Resistance to lethal damage] (only in PVP mode).
- [2A] **Thousand-Faced Enchantress** (Тысячеликая заклинательница) | type: active | cost: 2 | range: - | area: - | cd: 3
  This skill changes depending on the current hero class. When attacking any unit against enemy over whom she has advantage, cooldown time is reduced by 1 turn. Infantry/Spearmen → [Soul Steal] (melee fight) Archer/Assassin → [Sharp Attack] (Ranged fight) Aquatic/Saint → [Soul Return] (healing) Flying/Cavalry → [Blind] (group support) Mage/Demon → [Abyss] (mass damage) Dragon/other type → [Devour bodies] (powerful single attack) [Soul Steal] (3 turns/1 tile/One target) [Physical damage] Attacks one enemy, dealing 1.5x damage. Attack is not reduced by melee in this fight. Before the fight dispels 3 buffs on an enemy and applies 'Disable all passive skills' (for 2 turns, can't be dispel). [Sharp Attack] (3 turns/2 tiles/One target) [Physical damage] Ignores guard and attacks a single enemy, dealing 1.4x damage. Critical hit chance +30%. If the hero is on the defensive terrain, attack range increases by +2. After fight can move 2 tiles. [Soul Return] (3 turns/3 tiles/Area: 3 tiles) [Assist] Recovers HP of allies in range equal to 5x the caster's ATK. Dispels 2 debuffs and grants +15% damage (for 2 turns). [Blind] (3 turns/self/Area: 3 tiles) [Passive] Mobility is not affected by terrain when moving, +2 to mobility. [Assist] Actively increases mobility of all allies in radius 2, and also gives ATK and INT +20%. Gives immunity to 'Reduction mobility' and 'Disabling all passive skills' (for 2 turns). [Abyss] (3 turns/self/Area: 3 tiles) [Physical damage] Deals 0.36x AoE damage to all enemies within a 3 tiles radius and applies 2 random debuff. Critical hit chance of this skill +50%. Deals more damage to enemies of the same hero class as the unit. [Devour bodies] (3 turns/2 tiles/One target) [Physical damage] Attacks one enemy, dealing 1.8x damage. Deals more damage to enemies of another hero class. Attack first in this fight. After fight restore 30% of damage and resets the cooldown of the talent.
- [2A] **Accelerated Aid** (Ускоренная помощь) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] After performing an action, increases the mobility of 1 nearby allied unit by 1 and makes it immune to mobility reduction and curse wounding (healing received is converted into damage). Lasts 1 turn.
- [2C] **Lightning Strike** (Удар молнии) | type: mag. dmg | cost: 1 | range: 2 | area: Single | cd: 1
  [Mag. damage] Attacks one enemy, dealing 1.5x damage, with a bonus in battles against cavalry.
- [2C] **Sly Stride** (Тихий шаг) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Critical chance increases by 10%. After defeating an enemy, it gives you a chance to move another 3 cells.
- other personal skills (3C / transformed / not slotted):
  - **Phantom Shift** (Фантомный маневр) | type: active | cost: 1 | range: 4 | area: one target | cd: 3
  [Passive] When receiving fatal damage from an attack by an enemy that does not have advantages, unit does not die, but instead restore 20% HP. [CD Trigger] This effect can activate again only after 5 turns. [Active] Moves unit to the nearest tile next to the target. If target hero class matches the unit's hero class, then instead this [displacement] occurs: unit and target are changing in places. Increases unit's ATK and INT by 20% for 2 turns. After use duration of buffs do not reduced and can act again.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **掠奪** | 物理傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [物理傷害]無視護衛直接攻擊單個敵軍，造成1.1倍傷害。戰鬥後，偷取對方最多3個強化效果。
- **噬魂之凝視** | 物理傷害 | cost 3 | cd 3 | range 2格 | area 單體
  [指揮]全場友軍剋制效果提升10%；自身與混合部隊敵軍戰鬥時無視護衛。[物理傷害]攻擊單個敵軍，造成1.8倍傷害，戰前將敵軍的3個強化效果轉化為隨機強力弱化效果。若本次戰鬥剋制敵方部隊，則目標無法觸發[抵擋致命傷害]的效果。（無法[抵擋致命傷害]的效果只在競技模式中生效）
- **詭步移形** | 主動 | cost 1 | cd 3 | range 4格 | area 單體
  [被動]受到非剋制攻擊遭受致命傷害不會死亡，之後恢復部隊20%生命。（[觸發冷卻]該效果需要間隔5個回合才能再次觸發）[主動]主動使用，傳送至目標最近的地點（目標英雄兵種與自身相同時，則造成[位移]效果：與目標位置互換），並使自身攻擊、智力提升20%，持續2回合。使用後自身攜帶的強化效果回合數不會減少，可以再次行動。
- **千面幽瞳** | 主動 | cost 2 | cd 3 | range None | area None
  此技能根據當前英雄兵種會變為不同技能，全場部隊與剋制部隊交戰後冷卻時間減少1回合。「步兵」「槍兵」變化為近戰攻擊；「弓兵」「刺客」變化為遠程攻擊；「水兵」「僧侶」變化為範圍治療；「飛兵」「騎兵」變化為群體支援；「法師」「魔物」變化為群體傷害；「龍」或其他兵種變化為強力單體攻擊。
- **背刺** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動攻擊進入戰鬥時，如果目標部隊生命值100%，則在戰前造成1次[固定傷害]。（傷害數值為英雄攻擊的2倍）
- **影襲** | 物理傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [物理傷害]無視護衛直接攻擊單個敵軍，造成1.3倍傷害。
- **隱秘** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動進入戰鬥時，暴擊率提升10%，遭受傷害降低20%。
- **神魂顛倒** | 物理傷害 | cost 2 | cd 3 | range 全場 | area 直線
  [被動]行動結束時，直線上距離自身最近的敵軍英雄若與自身英雄兵種相同，使其獲得“失去控制，任意友方單位在自身周圍1格範圍內行動結束時移除”，持續1回合，不可驅散（非競技模式中，該效果替換為“遭受傷害提升30%”）。[物理傷害]攻擊一條直線上的所有敵軍，造成0.3倍的範圍傷害，並使其獲得自身兵種，持續3回合。（[兵種變換]視為強化效果，被攻擊受到傷害後減少1回合持續時間）。
- **進擊** | 被動 | cost 1 | cd None | range None | area None
  [被動]進入戰鬥時，自身部隊的攻擊提升7%。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Lobster, Leviathan, Glacial Elemental, Wild Expedition, Kunoichi, Mist Dancer, The Faceless, Witch, Sorceress, Poison Bat Mage, Skeleton Archer, Hellfire Archer, Mist Spirit, Giant Insect Demon, Avenger of the Deep, Elven Cavarly Archer SP, Demon Hunter SP, Lobster Behemoth SP, Sister of Retribution, Samurai SP
- soldier bonus from hero: HP 30% ATK 40% DEF 20% MDEF 20%
- ZH: 妖精弓騎兵SP, 突襲弩騎兵SP, 無面者, 冰川元素, 迷霧幽魂, 荒野考察隊, 毒蝠術師, 翠翼射手, 魔蟲巨衛, 深海復仇者, 無面者SP, 毒蝠術師SP, 緋霧女侍SP

## Bonds
- heart bond lv4 (ZH): 攫命惑心者：主動攻擊進入戰鬥時，部隊遭受傷害降低10%。職幽視暗裁者：受到具有"弱化效果"的部隊攻擊進入戰鬥時，遭受傷害降低10%。
- heart bond lv7 (ZH): 攫命惑心者：與具有"弱化效果"的部隊戰鬥時，傷害提升10%。幽視暗裁者：部隊血量100%時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Breeze, Magic, Clock
- stars PvE/PvP: 5/5
- weapon: Crystal Stinger, Lurker's Sting, Prismatic Destroyer
- armor: Last Rites
- helm: Shadow of the Night Owl, Call of Eternity, Star crown
- accessory: Bloodthirsty Nail, The Edge of Memories.
- soldiers: Poison Bat Mage SP, Leviathan SP, Glacial Elemental, Wild Expedition

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 再行動, 傳送, 位移, 無視護衛, 偷強化, 強化轉弱化, 兵種變換, 剋制加成(全場), 固定傷害, 免死
- 物理刺客型輸出兼兵種操控：攻擊 S、無視護衛、偷強化／把強化轉成弱化；天賦與噬魂之凝視都圍繞「剋制」（全場友軍剋制效果 +10%、友軍打出剋制時她可再行動），還能對調兩個部隊的兵種。從文字推的，沒在戰鬥裡驗過
