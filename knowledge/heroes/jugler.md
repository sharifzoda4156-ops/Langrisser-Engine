# Jugler / Джаглер / 古巨拉

names: Jugler | Джаглер | 古巨拉
rarity: SSR
unit_type: Naval / 水兵
factions: Origin of Light / 光之起源, Meteor Strike / 流星直擊, Mythical Realm / 超凡領域
gender: male
series_part: Л13 | forge(Ковка): forge | SP: SP
forge_weapon_types: lance, hammer | forge_armor: light
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Sanctuary of the Sacred Beast** — When moving, the entire terrain is taken to be "Plains". The damage taken by the hero is reduced by (1,1.5,2,3)% depending on the HP lost by the soldiers. Heals friendly units when taking damage. (Restores HP equal to (10,15,20,30)% of Jugler's HP.)
- ZH: **聖獸領域** — 部隊移動時所有可通過地形都視為“平地”。每損失一個士兵，則英雄獲得遭受傷害降低3%的效果。被攻擊受到傷害後，恢復其他友軍生命。（恢復量為古巨拉當前部隊生命的30%）

## Classes (max-level base stats)
- Чудище [cavalry] HP 5805 ATK 503 INT 271 DEF 293 MDEF 325 SKL 109 | range 1 | move 5 (парение)
  - bond lv4: When attacking and entering battle, the damage taken by unit is reduced by 10%. | bond lv7: When a unit's HP is below 70%, damage dealt increases by 10%
- Гидра [water] HP 5442 ATK 412 INT 247 DEF 317 MDEF 285 SKL 124 | range 1 | move 3 (парение)
  - bond lv4: When unit has more than 80% HP, the chance to get critical hit is reduced by 10%. | bond lv7: When forced into battle by melee attack, damage dealt increases by 10%.
- Бахамут [dragon] HP 5442 ATK 412 INT 327 DEF 282 MDEF 371 SKL 124 | range 1 | move 3 (парение)
  - bond lv4: When a unit has 100% HP, damage taken is reduced by 10%. | bond lv7: When forced into battle, damage dealt by soldiers is increased by 20%
- ZH 貝希摩斯: HP 5805 ATK 503 INT 271 DEF 293 MDEF 325 SKL 109 | move 5 range 1
- ZH 海德拉: HP 5442 ATK 412 INT 247 DEF 317 MDEF 285 SKL 124 | move 3 range 1
- ZH 巴哈姆特: HP 5442 ATK 412 INT 327 DEF 282 MDEF 371 SKL 124 | move 3 range 1
- ZH 刻耳柏洛斯 (lower class)
- ZH 斯庫拉 (lower class)
- ZH 提亞馬特 (lower class)
- ZH 聖獸 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Master of Ice** (Мастер льда) | type: physical damage | cost: 2 | range: on self | area: 4 | cd: 5
  [Physical Damage] Deals 0.25x AoE damage to all enemy units within a 4 cell radius. The area below them will be considered [Water]. Lasts 2 turns. At the end of the turn, gives the effect of [Tidal Wave]: The area below you will be considered water. Lasts 2 turns.
- [0 (base)] **MDEF Intimidate** (Запугивание МЗАЩ) | type: passive | cost: 2 | range: - | area: - | cd: -
  [Passive] After performing an action, reduces the MDEF of all enemies within a radius of 3 tiles by 20%. Lasts 1 turn.
- [1A] **Seal** (Печать) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When damaging enemies, there is a 50% chance to deactivate the enemy's active skills. Lasts 2 turns.
- [1B] **Thousand Hooves** (Тысяча копыт) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 5
  [Phys. damage] Attacks an enemy unit, dealing 1.7x damage. After the battle, the enemy receives -2 Mobility and cannot guard for 2 turns. Cannot be remove.
- [1C] **Holy Light** (Божественный свет) | type: mag. dmg | cost: 1 | range: 2 | area: Single | cd: 1
  [Mag. damage] Attacks one enemy, dealing 1.4x damage. Applies additional damage to demons. After the battle, heals the allied unit with the least HP. The amount of healing is equal to the caster's INT x2.
- [2A] **Beast Shock** (Звериное устрашение) | type: physical damage | cost: 2 | range: 1 | area: one target | cd: 5
  [Phys. Damage] Attacks one enemy, dealing 1.5x damage. Before the battle, you receive the [Beast Shock] effect. Bestial Intimidation: Adds 40% of your MDEF and DEF to ATK and prevents all adjacent enemy units within a 1 cell radius from moving and guarding. Lasts 1 turn.
- [2A] **Great Dragon Barrier** (Барьер великого дракона) | type: active | cost: 2 | range: on self | area: one target | cd: 4
  [Passive] Redirects all magic damage from adjacent allied units to itself. [Active] The range of the guardian's effect increases to 2 squares. Grants "Great Dragon Barrier": Converts 1.4x MDEF to ATK and gives all allied units within a 2 cell radius immunity to fixed damage. Lasts 2 turns.
- [2B] **Mark of the Sacred Beast** (Метка священного зверя) | type: fusion power | cost: 2 | range: on self | area: all | cd: 3
  [Fusion Power] Active skill. Significantly increases the attacking and defensive stats of all allied units from “Origins of Light” and imposes the following effect on them: When you initiate a battle and the percentage of your unit’s HP is higher than that of the enemy, the damage dealt increases by 15%. Lasts 4 turns. (This effect does not stack with other Fusion Power skills.)
- [2B] **Summon Undead** (Призыв нежити) | type: assist | cost: 2 | range: 3 | area: Single | cd: 4
  [Summon] Summons 1 necromancer unit.
- [2C] **Sacred Beast Hymn** (Гимн священного зверя) | type: physical damage | cost: 3 | range: on self | area: one target | cd: 8
  [Phys. damage] Transfers to the point where the skill is used and directly applies the active effect of [Triton], the active effect of [Great Dragon Barrier], as well as the enemy immobilization effect of [Beast shock] and the effects of the guard, then casts [Master of Ice] once.
- [2C] **Counterattack** (Контратака) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Takes physical damage instead of adjacent allies. When attacked, ATK increases by 12%.
- other personal skills (3C / transformed / not slotted):
  - **Sacred Beast Aegis** (Эгида священного зверя) | type: passive | cost: 1 | range:  | area:  | cd: 
  [Passive] Redirects all damage from adjacent friendly units to itself. When attacked, there is a 30% chance to remove 1 buff from the enemy before the battle.

## SP skills (EN)
- **Steel Dragon Guard** (Стальная защита дракона) | type: active | cost: 1 | range: self | area: one target | cd: 2
  [Passive] Intercepts all attacks aimed at allied units within a 1-tile radius. When any unit within a 3-tile radius dies, removes 1 stack of 'Ruin' from self. If 5 or more buffs are active, ATK is replaced by 1.4x DEF and all buffs become undispellable at the end of the turn. [Active] Increases Guard range to 2 tiles. Grants the effects 'duration of current and future buffs +1' and 'reflects 20% damage when attacked or entering combat.' Both effects last 2 turns and cannot be dispelled.
- **Roaring Claw Strike** (Удар ревущего когтя) | type: physical damage | cost: 2 | range: 1 | area: one target | cd: 4
  [Passive] At the end of the first action and after using the skill all 'Origins of Light' allies receive a boost to ATK and DEF stats. When the unit's HP percentage is higher than the enemy's, damage dealt during active attacks in combat increases by 15%. Lasts 4 turns. [Physical Damage] Attacks a single target, dealing 1.7x damage. If HP percentage is not lower than the opponent's, damage increases by 30%. After combat applies the [Displacement] effect: knocks the opponent back 3 tiles and deals 0.15x AoE damage to all enemies within 3 tiles of the target, reducing their Mobility by 2 and preventing them from using Guard effects.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **聖獸庇護** | 被動 | cost 1 | cd None | range None | area None
  [被動]替相鄰友軍承受所有攻擊。被攻擊進入戰鬥前，有30%機率驅散敵軍1個強化狀態。
- **聖獸讚歌** | 物理傷害 | cost 3 | cd 8 | range 自身 | area 單體
  [物理傷害]傳送至技能釋放點，並令自身直接獲得[海衛]的主動效果、[巨龍屏障]的主動效果以及[野獸震懾]的敵軍無法移動和護衛的效果，之後釋放一次[冰霜之息]。
- **防禦威嚇** | 被動 | cost 2 | cd None | range None | area None
  [被動]行動結束時，使得周圍2格以內所有敵軍的防禦降低15%，持續1回合。
- **急救** | 治療 | cost 1 | cd 3 | range 自身 | area 單體
  [治療]主動使用，恢復自身部隊100%的生命。
- **聖獸印記** | 超絕強化 | cost 2 | cd 3 | range 自身 | area 全場
  [超絕強化]主動使用，範圍內所有“光之起源”友軍，攻防能力大幅提升，並獲得效果:部隊生命百分比高於敵軍時，主動攻擊進入戰鬥時，造成傷害提升15%。持續4回合。（該效果無法和其他的超絕強化技能疊加）
- **野獸震懾** | 物理傷害 | cost 2 | cd 5 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍傷害。戰鬥前獲得[野獸震懾]效果:將"魔防"和"防禦"40%增加到"攻擊"上，並使相鄰1格的所有敵軍“無法移動且不能護衛”，持續1回合。
- **戰吼** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動攻擊進入戰鬥前，驅散敵軍1個強化效果，並降低敵軍10%的攻擊、防禦，持續1回合。
- **巨龍屏障** | 主動 | cost 2 | cd 4 | range 自身 | area 單體
  [被動]替相鄰友軍承受魔法攻擊。[主動]護衛範圍提升為2格。獲得“巨龍屏障”:用"魔防"的1.4倍代替"攻擊"，並令周圍2格內的所有友軍免疫“固定傷害”，持續2回合。
- **魔防指揮** | 被動 | cost 2 | cd None | range None | area None
  [指揮]周圍2格以內的所有友軍魔防提升15%。
- **海衛** | 主動 | cost 2 | cd 2 | range 自身 | area 單體
  [被動]替相鄰友軍承受物理攻擊。在水中時，用"防禦"的1.4倍代替"攻擊"。[主動]護衛範圍提升為2格。並獲得“馭水”效果:自身所處地形視為“水中”，持續2回合。
- **警戒** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動攻擊進入戰鬥時，防禦提升12%。
- **冰霜之息** | 物理傷害 | cost 2 | cd 5 | range 自身 | area 4格
  [物理傷害]對自身周圍4格內的所有敵軍造成0.25倍的範圍傷害，並令他們所處地形都視為“水中”，持續2回合。回合結束時獲得[馭水]:自身所處地形視為“水中”，持續2回合。

## Exclusive equipment
- EN: **Jugler's gift** (helm) HP 34, MDEF 4 — HP +5%. After battle, restore 10% HP. Ignore skill cost limit.
  - unique/forge skill: HP +5%. At the end of the action, if all skills into cooldown, the HP restoration talent will trigger and the cooldown of all skills will decrease by 1.
- EN alt: **Jugler's gift** (hat) HP 583, MDEF 48 — HP +5%. After battle, restore 10% HP. Ignore skill cost limit.
- ZH: **古巨美的饋贈** (頭盔) lv1 {'生命': 34, '魔防': 4} — 餘興: 生命+1%。戰鬥後，恢復自身部隊10%的生命，攜帶技能無視COST限制。

## Rune / 鑄紋 skill (ZH)
- **首席吉祥物** — 生命+5%；行動結束時，若自身所有主動技能均處於冷卻，觸發天賦回血效果，且自身所有技能冷卻時間-1。

## Soldiers
- EN: Orc, Orc Berserker, Cyclope, Rock Golem, Stone Colossus, Horned Dino, Bone Dino, Hell Hound, Lesser Imp, Vampire Bat, Gargoyle, Lobster, Lizardman, Lobster Behemoth, Glacial Elemental, Ocean Priest, Skeleton Warrior, Skeleton Knight, Steelmane Werewolf, Undead Knight, Tide caller, Touch of the Underworld, Leviathan SP, Dark Wave Scales, Mechanical Dragon Knight SP, Hoplite SP
- soldier bonus from hero: HP 40% ATK 15% DEF 35% MDEF 10%
- ZH: 方陣列兵SP, 海怪SP, 蜥蜴刀客, 地獄犬, 死靈騎士, 石像鬼, 食人巨魔, 鋼鬃狼人, 冰川元素, 海洋祭師, 喚潮者, 幽冥之觸, 暗潮之鱗, 龍蝦巨獸

## Bonds
- DEF bond partner: Sophia | ATK bond partner: Liffany
- this hero is the DEF-bond for: Sophia; ATK-bond for: Pierre
- heart bond lv4 (ZH): 貝希摩斯：主動攻擊進入戰鬥時，部隊遭受傷害降低10%。 / 海德拉：部隊血量高於80%時，遭受暴擊率降低10%。 / 巴哈姆特：部隊血量100%時，遭受傷害降低10%。
- heart bond lv7 (ZH): 貝希摩斯：部隊血量低於70%時，傷害提升10%。 / 海德拉：受到近戰攻擊進入戰鬥時，傷害提升10%。 / 巴哈姆特：受到攻擊時，士兵傷害提升20%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Steel
- stars PvE/PvP: 2/3
- weapon: Oath of Justice, Balanced Blade
- armor: Last Rites, Mirror Armor, Forbidden Defender's Armor
- helm: Jugler (exclusive)
- accessory: Swordsmith's Medal, Divine Boots, Spirit Boots
- soldiers: Stone Colossus, Lobster Behemoth, Steelmane Werewolf

## Recommended SP build (bannernews)
- enchant sets: Kindling, Thorns, Morning Glory
- stars PvE/PvP: 2/5
- weapon: Balanced Blade, Oath of Justice
- armor: Tiamat's Blessing, Demonic Cuirass of Ruin, Twilight Armor, Last Rites
- helm: Jugler (exclusive), Aeneas' Helmet, Winged Helm of Twilight, Njord's Feathered Crown
- accessory: Divine Boots, ---, Spirit Boots, Swordsmith's Medal
- soldiers: Lobster Behemoth SP, Mechanical Dragon Knight SP, Dark Wave Scales, Steelmane Werewolf

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 超絕(光之起源), 護衛(物理), 護衛(魔法), 被打回友軍血, 傳送, 定身(無法移動), 禁護衛, 免疫固定傷害(周圍友軍), 地形視為平地
- 水兵坦：生命綠字 +8805 是目前讀過最高；物理、魔法兩種護衛都有，被打後幫其他友軍回血（自己當前生命的 30%）。3C 聖獸讚歌是傳送過去一次把護衛、定身、範圍傷害全開，冷卻 8 回合。從文字推的，沒在戰鬥裡驗過
