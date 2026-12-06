# Alustriel / Алустриэль / 艾拉斯卓

names: Alustriel | Алустриэль | 艾拉斯卓
rarity: SSR
unit_type: Archer / 弓兵
factions: Glory of Light / 光輝軍團, Origin of Light / 光之起源, Strategic Masters / 戰略大師
gender: female
series_part: М1 | forge(Ковка): forge | SP: -
forge_weapon_types: knife, bow | forge_armor: light
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Forest spirits** — For every 1 cell passed, damage and critical chance increase by (1,2,3,4)%. (Up to (5,10,15,20%).) When passing through defensive terrain during this turn, mitigate the first (1,2,3,4) mobility cost.
- ZH: **森林眷屬** — 每移動1格，造成傷害、暴擊率提升1%。（最高5%）通過防禦地形時，可以獲得1格免除移動力降低的機會。

## Classes (max-level base stats)
- Командир наездников на волках [bow] HP 3418 ATK 591 INT 244 DEF 244 MDEF 283 SKL 233 | range 2 | move 5 (всадник)
  - bond lv4: When a unit's HP is below 70%, damage taken is reduced by 10% when entering combat. | bond lv7: When forced into battle by melee attack, damage dealt increases by 10%.
- Рейнджер [bow] HP 3418 ATK 563 INT 244 DEF 253 MDEF 319 SKL 233 | range 2 | move 3 (ходьба)
  - bond lv4: AoE damage taken is reduced by 10% | bond lv7: When forced into battle by range attack, damage dealt increases by 10%.
- ZH 狼騎統帥: HP 3418 ATK 591 INT 244 DEF 244 MDEF 283 SKL 233 | move 5 range 2
- ZH 遊俠: HP 3418 ATK 563 INT 244 DEF 253 MDEF 319 SKL 233 | move 3 range 2
- ZH 狼騎士 (lower class)
- ZH 狙擊手 (lower class)
- ZH 射手 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Strengthen** (Усиление (2)) | type: assist | cost: 1 | range: 3 | area: Single | cd: 1
  [Assist] Active skill. The unit's ATK and INT increase by 20%. Grants immunity to reductions ATK and INT, as well as block active skills. Lasts 2 turns.
- [0 (base)] **Adversity** (Неприятности) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] If HP is below 70%, ATK and DEF increase by 10%.
- [1A] **Emerald Crusher** (Изумрудный крушитель) | type: physical damage | cost: 2 | range: 2 | area: one target | cd: 3
  [Phys. damage] Attacks one enemy, dealing 1.3x damage, with a bonus against flyers. Before the battle, removes up to 3 debuffs. Receives 10% extra damage for every 1 debuff removed; after the battle, applies all removed debuffs to the target.
- [1C] **Heal** (Исцеление) | type: heal | cost: 1 | range: 2 | area: Single | cd: -
  [Healing] Active skill. Restores HP for one unit (5x caster INT). Removes 1 debuff.
- [2A] **Heaven`s Sanction** (Небесная кара) | type: mag. dmg | cost: 2 | range: Self | area: 5 | cd: 5
  [Magic Damage] Increases critical chance by 50%. Deals 0.35x AoE damage to all enemies within 5 cells. Applies additional damage to demons.
- [2A] **Fireball** (Огненный шар) | type: mag. dmg | cost: 1 | range: 2 | area: Single | cd: 1
  [Mag. damage] Attacks one enemy, dealing 1.5x damage. Deals additional damage to infantry.
- [2C] **Jade Storm** (Нефритовый шторм) | type: physical damage | cost: 3 | range: 2 | area: one target | cd: 5
  [Phys. Damage] Attacks one enemy, dealing 1.3x damage. Effective against [flyers]. Before battle, turns 2 enemy buffs into random debuffs. Gives a 20% increase in damage for every 1 buff converted. After the battle, the area below you will be considered a [Forest]. Lasts 1 turn.
- [2C] **DEF Support (L)** (Поддержка ЗАЩ (Б)) | type: passive | cost: 2 | range: - | area: - | cd: -
  [Passive] When the action ends, reduces damage taken for 2 friendly units within a 2 cell radius by 15%. Immunity to reduced DEF and MDEF, cannot be healed. Lasts 1 turn.
- other personal skills (3C / transformed / not slotted):
  - **Natural Warding** (Опека природы) | type: passive | cost: 1 | range:  | area:  | cd: 
  [Passive] In forests, mountains and plains, soldiers' melee damage does not decrease. When entering melee combat, damage taken is reduced by 20%.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **壓制射擊** | 物理傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.25倍的戰鬥傷害。如果自身處於防禦地形上，則在戰前造成1次[固定傷害]。（傷害數值為英雄攻擊的1倍）。
- **堅守** | 被動 | cost 1 | cd None | range None | area None
  [被動]進入戰鬥時，防禦提升7%。
- **自然的加護** | 被動 | cost 1 | cd None | range None | area None
  [被動]自身處於“樹林”、“山地”和“草地”上時，部隊不會受到近戰傷害減免影響，並且近戰進入戰鬥時，受到傷害降低20%。
- **疾突** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍攻擊傷害。戰鬥前，部隊的防禦和魔防提升30%。
- **迂迴** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動攻擊進入戰鬥時，傷害提升10%。戰鬥後，可以獲得再次移動2格的機會。[觸發冷卻]再次移動的效果需要間隔1回合才可以再次觸發。

## Exclusive equipment
- EN: **Wind plume** (helm) HP 25, MDEF 5 — MDEF +10%. When on Forest, Mountain or Grassland terrain, attacks ignore Guard, and after battle restore HP equal to 20% of damage dealt.
  - unique/forge skill: ATK and Crit chance +5% , this effect is doubled when using archer soldiers.
- EN alt: **Wind plume** (hat) HP 437, MDEF 59 — MDEF +10%. When on Forest, Mountain, or Grassland terrain, attacks ignore Guard, and after battle restore HP equal to 20% of damage dealt.
- ZH: **風之翎羽** (頭盔) lv1 {'生命': 25, '魔防': 5} — 破風: 魔防+2%。自身處於“樹林”、“山地”和“草地”上時，攻擊可以無視護衛，並在戰後恢復傷害數值20%的生命。

## Rune / 鑄紋 skill (ZH)
- **森之羈絆** — 

## Soldiers
- EN: Elven Spear Thrower, Horned Dino, Dragoon, Bone Dino, Giant Lizard Rider, Pegasus Rider, Holy Pegasus, Gargoyle, Dark Elf, Sharpshooter, Dark Elf Sniper, Catapult, Demon Hunter, Elven Cavarly Archer, One-winged Arrow
- soldier bonus from hero: HP 20% ATK 35% DEF 35% MDEF 10%
- ZH: 投石車, 龍騎兵, 石像鬼, 妖精弓騎兵, 巨蜥騎手, 精靈擲矛手, 獨翼之矢

## Bonds
- DEF bond partner: Matthew | ATK bond partner: Almeda
- this hero is the DEF-bond for: ; ATK-bond for: Sissi White
- heart bond lv4 (ZH): 狼騎統帥：部隊血量低於70%時，進入戰鬥後遭受傷害降低10%。 / 遊俠：遭受範圍傷害降低10%。
- heart bond lv7 (ZH): 狼騎統帥：受到近戰攻擊進入戰鬥時，傷害提升10%。 / 遊俠：受到遠端攻擊進入戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Breeze, Rough Sea
- stars PvE/PvP: 2/3
- weapon: Crystal Stinger
- armor: Last Rites
- helm: Alustriel (exclusive)
- accessory: Twilight Star, Judge Talisman, Lone Star Armlet
- soldiers: Elven Cavarly Archer

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 物理輸出, 弓兵, 3星, 養成度低
- 弓兵物理輸出。只有 5 顆技能、3 星、戰力 4806。沒有超絕。名字是白的。從文字推的，沒在戰鬥裡驗過
