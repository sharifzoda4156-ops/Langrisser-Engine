# Virash / Вираш / 維拉玖

names: Virash | Вираш | 維拉玖
rarity: SSR
unit_type: Naval / 水兵
factions: Meteor Strike / 流星直擊, Yeless Legends / 傳說彼端
gender: male
series_part: Л45 | forge(Ковка): forge | SP: -
forge_weapon_types: axe, lance | forge_armor: light
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Crimsonian Zeal** — Physical damage increases as the unit's HP decreases. Damage can increase to (20,30,40,50)%. When receiving lethal damage, this unit does not die, but receives the [Immortality] effect, prohibiting it from dying when receiving lethal damage. When the buff [Immortality] off, the hero dies at the end of that turn. This buff lasts for (1,2,2,3) turn. The "Unshakable" effect is activated only (3,4,5,6) times per battle. (Cannot be removed, ignores immunity)
- ZH: **月民的執念** — 部隊血量越低時，物理傷害越高，最多增加50%。在遭受致命傷害時不會死亡，並獲得效果“不死者”:該狀態生效期間，英雄受到致命傷害時不會死亡，一旦該狀態消失，則英雄在回合結束時直接死亡，持續3回合。不屈效果每場戰鬥最多觸發6次。（該效果無法被免疫和驅散）

## Classes (max-level base stats)
- Морской защитник [water] HP 4155 ATK 614 INT 259 DEF 310 MDEF 252 SKL 150 | range 1 | move 3 (пловец)
  - bond lv4: When a unit's HP is below 70%, damage taken is reduced by 10% when entering combat. | bond lv7: When forced into battle damage dealt increases by 10%.
- Мастер меча [sword] HP 4472 ATK 582 INT 285 DEF 334 MDEF 271 SKL 150 | range 1 | move 3 (ходьба)
  - bond lv4: When attacking and entering battle, the damage taken by unit is reduced by 10%. | bond lv7: Damage dealt in battle increases by 10% when fighting against units with a debuff.
- ZH 海鬥統帥: HP 4155 ATK 614 INT 259 DEF 310 MDEF 252 SKL 150 | move 3 range 1
- ZH 劍士統帥: HP 4472 ATK 582 INT 285 DEF 334 MDEF 271 SKL 150 | move 3 range 1
- ZH 海鬥士 (lower class)
- ZH 劍士 (lower class)
- ZH 禁衛 (lower class)
- ZH 戰士 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Retribution** (Возмездие) | type: mag. dmg | cost: 2 | range: Self | area: 2 | cd: 3
  [Mag. damage] Deals 0.3x AoE damage to all enemies within 2 tiles and removes 2 buffs
- [0 (base)] **Aim** (Прицел) | type: assist | cost: 1 | range: Self | area: Single | cd: 2
  [Assist] Increases unit damage by 10%. Lasts 1 turn. After use, can move another 2 tiles and attack.
- [1A] **DEF Break** (Прорыв ЗАЩ) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Before battle, has a 50% chance to reduce the enemy's DEF by 20%. Lasts 1 turn.
- [1B] **Justice** (Правосудие) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 2
  [Phys. damage] Attacks one enemy, dealing 1.5x damage. Before the battle, gives the “Holy Guard” effect: Increases ATK by an amount equal to 1.6x your MDEF. When attacked within 2 squares, you can counterattack. Lasts 2 turns.
- [1C] **Legion** (Легион) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When a unit's HP is above 90%, ATK and DEF increase by 10%.
- [2A] **Skill Swagger** (Искусное запугивание) | type: passive | cost: 2 | range: - | area: - | cd: -
  [Passive] After performing an action, the SKILL of all enemy units within a radius of 3 tiles is reduced by 20% for 1 turn.
- [2A] **MDEF Command** (Команда МЗАЩ) | type: passive | cost: 2 | range: - | area: - | cd: -
  [Command] MDEF of all allies within a radius of 2 tiles increases by 15%.
- [2B] **Regenerate** (Регенерация) | type: assist | cost: 1 | range: 2 | area: Single | cd: 1
  [Support] Active skill. Restores 10% HP to one friendly unit after each battle. Lasts 2 turns.
- [2B] **Summon Undead** (Призыв нежити) | type: assist | cost: 2 | range: 3 | area: Single | cd: 4
  [Summon] Summons 1 necromancer unit.
- other personal skills (3C / transformed / not slotted):
  - **Moonsurge** (Лунный прилив) | type: physical damage | cost: 3 | range: 1 | area: one target | cd: 3
  [Passive] After activating the [Immortality] effect, the area you are standing on is considered water. Before initiating combat, gains immunity to any fixed damage received. [Phys. Damage] Attacks one enemy, dealing 1.5x damage on land and 2x damage in water. After performing the action, the CD is reduced by 1 if there are no allied units within a radius of 2 cells.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **馭水** | 支援 | cost 2 | cd 3 | range 自身 | area 單體
  [支援]使用後，移動時所有可以通過的地形都視為“水中”，持續2回合。使用後可以額外行動2格，可再次攻擊。
- **月湧潮汐** | 物理傷害 | cost 3 | cd 3 | range 1格 | area 單體
  [被動]當觸發[不死者]效果時，自身所處地形視為水中，且主動進入戰鬥前使自身免疫本次戰鬥受到的“固定傷害”。[物理傷害]攻擊單個敵軍，造成1.5倍的傷害，在水中傷害為2倍。行動結束時，若周圍2格沒有友軍則該技能冷卻時間-1。
- **水槍** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍的傷害。在水中傷害為2倍。
- **破攻** | 被動 | cost 1 | cd None | range None | area None
  [被動]進入戰鬥前，50%的機率使得敵軍的攻擊、智力降低20%，持續1回合。
- **技巧應援** | 被動 | cost 1 | cd None | range None | area None
  [被動]行動結束時，使相鄰的1個友軍"技巧"提升20%，且免疫:“治療反轉（施加的治療轉化為傷害）”、“無法再行動”，持續1回合。
- **防禦指揮** | 被動 | cost 2 | cd None | range None | area None
  [指揮]周圍2格以內的所有友軍防禦提升10%。
- **背摔** | 物理傷害 | cost 1 | cd 1 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.2倍的傷害。若本次攻擊沒有被護衛，則在戰鬥結束後造成[位移]效果:將敵軍移動至自身身後一格的空位上。
- **背水** | 被動 | cost 1 | cd None | range None | area None
  [被動]部隊生命低於50%時，進入戰鬥時防禦、魔防提升10%。
- **大喝** | 物理傷害 | cost 2 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.3倍傷害。戰前驅散敵軍2個強化效果。並使其“攻擊、智力”降低20%，持續1回合。
- **警戒** | 被動 | cost 1 | cd None | range None | area None
  [被動]主動攻擊進入戰鬥時，防禦提升12%。

## Exclusive equipment
- EN: **Blitz bulwark** (body) HP 25, DEF 6 — DEF +10%. When hero triggers an effect that prevents fatal damage, gain 1 random buff.
  - unique/forge skill: Atk + 5%, when in "The Immortal" state, gain first strike.
- EN alt: **Blitz bulwark** (body) HP 437, DEF 65 — DEF +10%. When hero triggers an effect that prevents fatal damage, gain 1 random buff.
- ZH: **強襲異鎧** (護甲) lv1 {'生命': 25, '防禦': 6} — 肉體復甦: 防禦+2%。英雄觸發遭受致命傷害不會死亡時，自身獲得1個隨機強化效果。

## Rune / 鑄紋 skill (ZH)
- **死志** — 

## Soldiers
- EN: Elite Infantry, Warrior, Heavy Infantry, Berserker, Sand Sea Mercenary, Elite Lancer, Amazon, Amazon Champion, Vanguard Lancer, State Guard, Merman Lord, Tide Master, Lizardman, Monk, Exorcist, Tide caller, Leviathan SP, Ocean Priest SP, Wild Gladiator
- soldier bonus from hero: HP 35% ATK 40% DEF 15% MDEF 10%
- ZH: 海怪SP, 蜥蜴刀客, 狂戰士, 姬武神, 教國禁衛, 沙海傭兵, 喚潮者, 荒蠻角鬥士

## Bonds
- DEF bond partner: Lambda | ATK bond partner: Rainforce
- this hero is the DEF-bond for: Brenda; ATK-bond for: Helena
- heart bond lv4 (ZH): 海鬥統帥：部隊血量低於70%時，進入戰鬥後遭受傷害降低10%。 / 劍士統帥：主動攻擊進入戰鬥時，部隊遭受傷害降低10%。
- heart bond lv7 (ZH): 海鬥統帥：受到攻擊進入戰鬥時，傷害提升10%。 / 劍士統帥：與具有“弱化效果”的部隊戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Breeze, Rough Sea
- stars PvE/PvP: 2/3
- weapon: Ragnarok, Mjolnir, Mimir's War-axe
- armor: Virash (exclusive)
- helm: Flower Boon Bonnet
- accessory: Apex Boots, Heart of Gaia
- soldiers: Amazon Champion, Lizardman

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 物理輸出, 水兵, 殘血增傷, 不死者(之後必死), 再行動, 水中加成, 位移(往後摔)
- 水兵（不在剋制表裡）的物理輸出，越殘血越痛（最多 +50%）：受致命傷後進「不死者」3 回合打不死，但狀態一結束、回合結束時直接死——是一次性的敢死隊。攻擊 614 與維坦並列目前讀過的 SSR 最高。沒有超絕。只有兩個關鍵字。從文字推的，沒在戰鬥裡驗過
