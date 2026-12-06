# Hilda / Хильда / 希爾達

names: Hilda | Хильда | 希爾達
rarity: SSR
unit_type: Lancer / 槍兵
factions: Empire's Honor / 帝國之輝, Strategic Masters / 戰略大師, Langrisser Reincarnation / 夢幻轉生
gender: female
series_part: РЕИ | forge(Ковка): forge | SP: -
forge_weapon_types: sword, lance | forge_armor: heavy
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Bloody revenge** — Having received fatal damage, does not die, but restores (20,30,40,50)% HP. The effect works only 1 time per battle. When you have at least 2 buffs, all damage taken is reduced by (10,15,20,25)% and (5,8,11,15)% of ATK is added to DEF and MDEF. When 1 allied unit within a radius of (2,3,3,3) tiles is forced in combat, the attacker cannot activate critical hits. ([Activate CD] This effect's CD is (3,2,2,1) turns)
- ZH: **血色的復仇** — 受到致命傷害時不會死亡，之後生命值恢復50%，該效果每場戰鬥最多觸發1次。擁有2個或以上強化狀態時，遭受所有傷害降低25%，且攻擊的15%增加到防禦和魔防上。當周圍3格內的1名友軍受到攻擊進入戰鬥，使攻擊者本次攻擊無法觸發暴擊。([觸發冷卻]該效果需要間隔1回合才可以再次觸發。)

## Classes (max-level base stats)
- Главнокомандующий [lance] HP 5372 ATK 548 INT 247 DEF 357 MDEF 207 SKL 106 | range 1 | move 3 (ходьба)
  - bond lv4: When attacking and entering battle, the damage taken by unit is reduced by 10%. | bond lv7: When forced into battle damage dealt increases by 10%.
- Королевский рыцарь [cavalry] HP 5057 ATK 577 INT 247 DEF 311 MDEF 260 SKL 118 | range 1 | move 5 (всадник)
  - bond lv4: When unit has more than 80% HP, the chance to get critical hit is reduced by 10%. | bond lv7: When actively attacking enemy, damage dealt increases by 10% after entering the battle.
- ZH 大元帥: HP 5372 ATK 548 INT 247 DEF 357 MDEF 207 SKL 106 | move 3 range 1
- ZH 皇家騎士: HP 5057 ATK 577 INT 247 DEF 311 MDEF 260 SKL 118 | move 5 range 1
- ZH 將軍: HP 4533 ATK 442 INT 193 DEF 297 MDEF 167 SKL 64 | move 3 range 1
- ZH 騎士長: HP 4036 ATK 466 INT 193 DEF 258 MDEF 193 SKL 70 | move 5 range 1
- ZH 劍士: HP 4290 ATK 466 INT 212 DEF 277 MDEF 211 SKL 84 | move 3 range 1
- ZH 騎士: HP 3816 ATK 432 INT 177 DEF 242 MDEF 180 SKL 54 | move 5 range 1

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Teleport** (Телепорт) | type: assist | cost: 2 | range: 2 | area: Single | cd: 2
  [Help] Active skill. Teleports one friendly unit to any square within range. (Not valid for non-player units.)
- [0 (base)] **Demolish** (Разрушение) | type: mag. dmg | cost: 2 | range: 3 | area: 3 | cd: 3
  [Magic Damage] Increases crit by 15%. Deals 0.3x damage to enemies around and dispels 1 buff. Effective against [Demons].
- [1A] **Frontal Assault** (Фронтальный штурм) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 5
  [Phys. damage] Attacks one enemy, dealing 1.7x damage. Before entering battle, adds 20% ATK to DEF and disables all enemy passive skills. Lasts 2 turns. (The effect cannot be removed.)
- [1B] **Dominating Formation** (Построение господства) | type: physical damage | cost: 2 | range: 2 | area: line | cd: 2
  [Passive] Receives all attacks instead of adjacent allied units. [Phys. damage] Attacks enemies in 5 straight lines, dealing 0.1x AoE damage, increasing your guardian effect range to 2 tiles and reducing your chance to get a crit. hit by 20%. Lasts 2 turns. Also applies a special effect [Sinkhole] to all affected tiles for 2 turns: When enemy units step on such terrain, they cannot receive the effects of “Repeat Movement” or “Repeat Action”.
- [1C] **Deathmatch** (Смертельный бой) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When entering battle, the unit's ATK and SKILL increase by 12%. DEF and MDEF are reduced by 7%.
- [2A] **War Goddess** (Богиня войны) | type: passive | cost: 1 | range:  | area:  | cd: 
  [Passive] When entering combat during a melee attack, ATK increases by 15%. Before battle, deactivates enemy weapon skills (except for max HP effects). When the target is not the player's hero, the effect changes to a 25% ATK and INT reduction effect. Lasts 1 turn.
- [2A] **Thunderzone** (Грозовое измерение) | type: mag. dmg | cost: 2 | range: Self | area: 3 | cd: 5
  [Mag. damage] Deals 0.33x AoE damage to all enemies within 3 rings. Particularly effective against [cavalry]. Also reduces enemy DEF by 20% for 2 turns.
- [2B] **Crimson Command** (Багровая команда) | type: active | cost: 3 | range:  | area:  | cd: 
  [Passive] Receives all attacks instead of adjacent allied units, and is also immune to mobility reduction effects. [Command] All allied units within a radius of 2 tiles cannot be moved, and they also receive 35% less fixed damage. [Active] Select 1 type of skill to use: Order: Noble Spear: [Active] Guardian mode range increases to 2 squares. The command range increases to 3 cells, the hero's class type becomes [lancers]. Before being forced into battle, the damage taken by the enemy increases by 10% for each square passed (up to 50%). Lasts 3 turns. Order: Mounted Charge: [Active] Guard mode range increases to 2 cells. The command range increases to 3 cells, the hero's class type becomes [cavalry]. Damage dealt to infantry in battle increases by additional 20%. Lasts 3 turns. After using any of these skills, the Crimson Command's CD becomes equal to 3 turns.
- [2B] **Light of Rebirth** (Свет перерождения) | type: fusion power | cost: 2 | range: on self | area: all | cd: 3
  [Fusion Power] Active skill. Significantly increases the attack and defense stats of all allied units from Langrisser's Reincarnation, and also increases the damage of their single-target skills by 12% and counterattack damage by 12%. Lasts 4 turns. (The effect does not stack with other Fusion Power skills)
- other personal skills (3C / transformed / not slotted):
  - **Broken Arrow** (Сломанная стрела) | type: passive | cost: 1 | range:  | area:  | cd: 
  [Passive] When forced into combat by a ranged physical attack, ATK is increased by 15%, damage taken is reduced by 10%, and can also counter-attack ranged physical attacks if the attacker is within a 3 cell radius.

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **破陣** | 物理傷害 | cost 2 | cd 3 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1倍傷害。並造成[位移]效果:將目標撞開2格，同時使其下回合無法行動。
- **猩紅號令** | 主動 | cost 3 | cd None | range None | area None
  [被動]替相鄰友軍承受所有攻擊，免疫“移動力降低”。[指揮]周圍2格以內的所有友軍部隊無法被位移，遭受固定傷害降低35%。[主動]選擇施放1種技能：號令·槍御：[主動]護衛範圍提升為2格。指揮範圍提升為3格，使自身英雄兵種變為[槍兵]，被攻擊進入戰鬥前，敵軍每移動一格則使其遭受傷害提升10%（最大50%），持續3回合。號令·騎衝：[主動]護衛範圍提升為2格，指揮範圍提升為3格，使自身英雄兵種變為[騎兵]，對戰步兵傷害額外提升20%，持續3回合。使用上述任意技能後使猩紅號令冷卻時間變為3回合。
- **撞擊** | 物理傷害 | cost 1 | cd 2 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.2倍傷害。並造成[位移]效果:將目標撞開2格，同時使其移動力降低2，且無法進行護衛，持續1回合。
- **折戟** | 被動 | cost 1 | cd None | range None | area None
  [被動]近戰攻擊進入戰鬥時，攻擊提升15%，戰前使敵軍武器技能失效（最大生命值除外），當目標為非玩家英雄時，效果替換為‘攻擊、智力降低25%’，持續1回合。
- **轉生的決意** | 超絕強化 | cost 2 | cd 3 | range 自身 | area 全場
  [超絕強化]主動使用，範圍內所有"夢幻轉生"友軍，攻防能力大幅提升，單體技能傷害提升12%，反擊傷害提升12%，持續4回合。（該效果無法和其他的超絕強化技能疊加）
- **御陣** | 物理傷害 | cost 2 | cd 2 | range 2格 | area 直線
  [被動]替相鄰友軍承受所有攻擊。[物理傷害]攻擊5條直線上的所有敵軍，造成0.1倍的範圍傷害，使自身護衛範圍提升為2格，遭受暴擊率降低20%，持續2回合。並令命中的格子獲得2回合的特殊效果[地陷]:"處於該地形上的敵軍單位，無法獲得‘再移動’及‘再行動’效果"。
- **破刃** | 物理傷害 | cost 2 | cd 3 | range 1格 | area 單體
  [物理傷害]攻擊單個敵軍，造成1.5倍的戰鬥傷害。戰鬥後，使得敵軍“造成傷害”降低20%，持續2回合。
- **槍陣** | 主動 | cost 2 | cd 2 | range 自身 | area 單體
  [被動]替相鄰友軍承受物理攻擊。[主動]護衛範圍提升為2格，防禦提升20%。近戰戰鬥結束後，必定觸發[倒刺]的[固定傷害]，持續2回合。
- **重盾** | 被動 | cost 2 | cd None | range None | area None
  [被動]被近戰攻擊，進入戰鬥時有25%機率觸發，部隊受到的傷害降低50%。
- **破矢** | 被動 | cost 1 | cd None | range None | area None
  [被動]被遠端物理攻擊進入戰鬥時，攻擊提升15%，遭受傷害降低10%，並可以對最遠3格距離的遠端物理攻擊進行反擊。

## Exclusive equipment
- EN: **Scarlet armor** (body) HP 25, DEF 6 — HP & DEF +5%. Ignore skill cost limit. When entering melee battle, cause the enemy to be afflicted with "Weapon Skill Disabled (Excluding Max HP effects)". If the enemy is an NPC, this effect is instead "ATK/INT -25%". Lasts 1 turn.
  - unique/forge skill: ATK + 10%, when wearing Scarlet Armour, Lance Protection and Cavalry Charge become undispellable.
- EN alt: **Scarlet armor** (body) HP 437, DEF 65 — HP & DEF +5%. Ignore skill cost limit. When entering melee battle, cause the enemy to be afflicted with 'Weapon Skill Disabled (Excluding Max HP effects)'. If the enemy is an NPC, this effect is instead 'ATK/INT -25%'. Lasts 1 turn.
- ZH: **猩紅武裝** (護甲) lv1 {'生命': 25, '防禦': 6} — 女神的訕笑: 生命，防禦+1%。攜帶技能無視COST限制。近戰攻擊進入戰鬥時，戰前使敵軍武器技能失效（最大生命值除外），當目標為非玩家英雄時，效果替換為‘攻擊、智力降低25%’，持續1回合。

## Rune / 鑄紋 skill (ZH)
- **血色堅韌** — 攻擊+10%；攜帶專屬裝備時，[槍禦]和[騎衝]效果無法被驅散。

## Soldiers
- EN: Warrior, Elite Lancer, Amazon, Rock Golem, Phalanx, Stone Colossus, Crystal Molder, Hoplite, Aegis Garde, Elite Cavalry, Paladin, Templar Knight, Guardian Cavalry, Royal Cavalry, Elven Spear Thrower SP, Amazon Champion SP, Highland Warrior SP, Vanguard Lancer SP, Guardian Infantry SP, Knight of the Royal Guard
- soldier bonus from hero: HP 20% ATK 30% DEF 40% MDEF 10%
- ZH: 姬武神SP, 精靈擲矛手SP, 近衛槍兵SP, 高地勇士SP, 方陣列兵, 皇家騎兵, 水晶塑型者, 聖盾親衛, 皇家騎兵SP

## Bonds
- DEF bond partner: Werner Dime | ATK bond partner: Florentia
- this hero is the DEF-bond for: Ironblood Commander, Julian; ATK-bond for: 
- heart bond lv4 (ZH): 大元帥：主動攻擊進入戰鬥時，部隊遭受傷害降低10%。 / 皇家騎士：部隊血量高於80%時，遭受暴擊率降低10%。
- heart bond lv7 (ZH): 大元帥：受到攻擊進入戰鬥時，傷害提升10%。 / 皇家騎士：主動攻擊進入戰鬥時，傷害提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Thorns, Full Moon, Steel
- stars PvE/PvP: 5/4
- weapon: Throne Guardian, Ragnarok, Seal Guardian, Dragonslayer Gram
- armor: Tiamat's Blessing, Forbidden Defender's Armor, Hilda (exclusive)
- helm: Aeneas' Helmet, Rigel Helm
- accessory: Blood Pact, Winged Shin Guards
- soldiers: Phalanx, Crystal Molder, Templar Knight, Royal Cavalry

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 超絕(夢幻轉生), 護衛, 指揮, 不死一次, 減傷, 切換兵種(槍/騎), 位移(撞開), 禁護衛, 禁再行動(地形), 反擊遠端
- 槍兵坦兼夢幻轉生的超絕手：一次不死回 50%、有 2 個強化時減傷 25%；猩紅號令可以在槍兵與騎兵之間切換自己的兵種（剋制關係跟著變）。超絕是 2C 主動的舊型。從文字推的，沒在戰鬥裡驗過
