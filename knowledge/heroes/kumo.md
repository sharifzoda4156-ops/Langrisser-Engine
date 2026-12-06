# Kumo / Кумо / 阿雲

names: Kumo | Кумо | 阿雲
rarity: SSR
unit_type: Holy/Cleric / 僧侶
factions: Princess Alliance / 公主聯盟, Strategic Masters / 戰略大師, Mythical Realm / 超凡領域
gender: female
series_part: Т | forge(Ковка): - | SP: -
forge_weapon_types: staff, hammer | forge_armor: cloth
name_match: class-stats
sources: bannernews(EN/RU), nothingkane(ZH)

## Talent
- EN: **Asset Management** — INT increases by (10, 13, 16, 20)%. At the start of combat gains 4 stacks of [Assets]. If a hero or ally with [Wool Bubble] deals damage or restores HP, Kumo gains 2 stacks of [Assets]. If her [Assets] stacks reach maximum she gains 'Assist and Heal skill range increases by +1 for 2 turns and cannot be dispelled.' All of the above effects can stack up to 4 times. At the end of the action she can spend 2 stacks of [Assets] to apply [Wool Bubble] to an ally within 2 tiles: cannot be killed by one hit, but instead restores 1% HP, loses [Wool Bubble] and teleports to Kumo (Kumo spends 2 stacks of [Assets]. If she does not have 2 stacks of [Assets] teleportation does not occur). After using this skill can act again; the number of buff turns on the hero is not reduced. [Wool Bubble] lasts for 3 turns and cannot be removed. (Cooldown trigger: [Wool Bubble] can only be used again after (3, 3, 2, 2) turns).
- ZH: **資產管理** — 智力提升13%。戰鬥開始時獲得4層[資產]，自身與攜帶[綿毛泡影]的友軍行動結束時若造成過傷害或治療，自身獲得2層[資產]。若數量已達到上限則獲得持續2回合的“[支援]與[治療]技能射程+1，不可驅散”，以上效果均最多累積4層。行動結束時可消耗2層[資產]對周圍2格範圍內的1名其他友軍施加[綿毛泡影]：“無法被一擊致命，之後消耗施加者2層[資產]傳送至其身邊並移除[綿毛泡影]”，使用後可再次行動，且身上攜帶的強化效果回合數不會減少，持續3回合，不可驅散（[觸發冷卻]需要間隔3回合才能再次釋放）。

## Classes (max-level base stats)
-  [holy] HP 3580 ATK 300 INT 560 DEF 245 MDEF 355 SKL 90 | range 2 | move 3 (ходьба)
  - bond lv4: AoE damage is reduced by 10%. | bond lv7: Healing effects are increased by 10%.
-  [mage] HP 3748 ATK 249 INT 560 DEF 245 MDEF 377 SKL 90 | range 2 | move 3 (ходьба)
  - bond lv4: Damage from ranged magic attacks is reduced by 10%. | bond lv7: When the unit's HP is at 100%, damage dealt increases by 10%.
- ZH 天使投資人: HP 3580 ATK 300 INT 560 DEF 245 MDEF 355 SKL 90 | move 3 range 2
- ZH 理財傳說: HP 3748 ATK 249 INT 560 DEF 245 MDEF 377 SKL 90 | move 3 range 2
- ZH 操盤達人 (lower class)
- ZH 金牌銷售 (lower class)
- ZH 投資新手 (lower class)

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Additional Investment** (Дополнительные инвестиции) | type: active | cost: 2 | range: 2 | area: one target | cd: 4
  [Passive] For each stack of [Assets] gained or spent the cooldown of the skill with the longest cooldown is reduced by 1. [Active] Teleports an ally to any point within 4 tiles of themselves or an ally with [Wool Bubble]. This restores HP equal to 5x INT and the target gains 'ATK and INT increase by 20%', 'immunity to ATK/INT reduction', and 'immunity to the inability to use active skills' for 2 turns.
- [0 (base)] **Shield Bash** (Удар щитом) | type: phys. dmg | cost: 2 | range: 1 | area: Single | cd: 3
  [Phys. damage] Attacks one enemy, dealing 1x damage. Before entering battle, stuns the enemy for 1 turn.
- [1A] **Mass Resist** (Массовый отпор) | type: assist | cost: 2 | range: 3 | area: 3 | cd: 2
  [Assist] Active skill. Increases MDEF of several units within range by 30%. Immune to stun, block buffs and mobility reduction effects. Lasts 2 turns.
- [1C] **All-In** (Ва-банк) | type: assist | cost: 3 | range: 2 | area: 3 | cd: 5
  [Command] All stats (except HP) of the unit and ally with [Wool Bubble] are increased by 15%. [Assist] Active skill. Restores HP equal to 4x INT to all allies within range. Excess healing is converted into a [Shield] that cannot be removed (maximum 20% of max HP). Also grants 'Mobility +1' and 'Damage increased by 15%' for 2 turns. After use Kumo also gains [Command] for 2 turns: 'After a friendly unit is teleported, it gains the effect 'When attacked by a ranged skill, Kumo spends 4 stacks of [Assets] and the unit leaves the battle.' This effect cannot be removed (it is removed after triggering and can only be used once per unit per battle); all allies within 2 tiles of Kumo or an ally with [Wool Bubble] take 15% less damage from ranged attacks. This cannot be removed. For each ally with [Wool Bubble] hit by this skill, Kumo gains 2 stacks of [Assets].
- [2A] **Neutralizing Fire** (Нейтрализующий огонь) | type: phys. dmg | cost: 2 | range: 2 | area: Single | cd: 2
  [Physical Damage] Attacks one enemy, dealing 1.25x damage. When this unit is in defensive terrain, deals fixed damage once before the start of battle. (Damage is equal to 1x ATK of the Hero).
- [2A] **Parry** (Парирование) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] Receives all physical attacks instead of adjacent allied units. When attacked, 7% of your ATK is added to DEF.
- [2C] **Meditation** (Медитация) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When a unit's HP is above 90%, its INT and MDEF are increased by 10%.
- [2C] **Prayer** (Молитва) | type: heal | cost: 2 | range: 3 | area: 6 | cd: 3
  [Assist] Active skill. Heals multiple units in a large area. Restores HP equal to 4x the caster's INT and restores 20% of HP upon completion of the action. Lasts 2 turns.
- other personal skills (3C / transformed / not slotted):
  - **Risk Hedging** (Хеджирование рисков) | type: heal | cost: 1 | range: 2 | area: one target | cd: 3
  [Passive] If no healing was used this turn, at the end of the turn restores the HP of all allies within 2 tiles of the ally with [Wool Bubble] by 2x Kumo's INT and applies one random immunity effect to them. [Heal] Gains 2 stacks of [Assets], restores HP to one ally by 5x INT and applies buffs equal to the number of [Assets] stacks (buffs cannot be repeated).

## Skills (ZH, full text; TW client 2026-10 / wiki)
- **雷擊** | 魔法傷害 | cost 1 | cd 1 | range 2格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.5倍傷害，對「騎兵」有特效。
- **滿倉梭哈** | 支援 | cost 3 | cd 5 | range 2格 | area 3格
  [指揮]自身與攜帶[綿毛泡影]的友軍除生命外全屬性提升15%。[支援]主動使用，恢復範圍內的所有友軍自身智力4倍的生命，溢出部分會轉化為[護盾]，不可驅散（最高不超過最大生命的20%），並施加“移動力+1”，“造成傷害提升15%”，持續2回合。自身獲得[指揮]：“其他友軍被傳送後獲得‘被技能遠端攻擊進入戰鬥前消耗施加者4層[資產]使自身脫離戰鬥，持續2回合，不可驅散（該效果觸發後移除並且每個部隊每場戰鬥僅觸發1次）’；自身及攜帶[綿毛泡影]友軍周圍2格範圍內的所有友軍遭受遠端傷害降低15%”，持續2回合，不可驅散。本技能每命中1名攜帶[綿毛泡影]的友軍，自身獲得2層[資產]。
- **風險對沖** | 治療 | cost 1 | cd 3 | range 2格 | area 單體
  [被動]若本回合造成過治療，行動結束時對攜帶[綿毛泡影]友軍周圍2格範圍內所有友軍造成自身智力2倍的治療，並對其施加1個隨機免疫效果。[治療]主動使用獲得2層[資產]，恢復單個部隊的生命值，恢復量為施法者智力的5倍。並且根據自身當前[資產]數施加等量的強化效果。
- **追加投資** | 支援 | cost 2 | cd 4 | range 2格 | area 單體
  [被動]每獲得或消耗1層[資產]，使自身當前冷卻時間最長的技能冷卻時間減少1回合。[支援]主動使用可以使其他1名友軍傳送至攜帶[綿毛泡影]的友軍或自身4格範圍內任意一個格子，同時恢復生命，恢復量為施法者智力的5倍，並對其施加攻擊、智力提升20%，且免疫“攻擊、智力降低”、“無法使用主動技能”，持續2回合。
- **群體魔抗** | 支援 | cost 2 | cd 2 | range 3格 | area 3格
  [支援]主動使用，使得範圍內多個部隊魔防提升30%，且免疫:“眩暈”、“無法遭受強化狀態”，“移動力降低”，持續2回合。
- **魔力震盪** | 魔法傷害 | cost 2 | cd 5 | range 3格 | area 4格
  [魔法傷害]攻擊範圍內多個敵軍，造成0.36倍的範圍傷害。對「法師」和「僧侶」有特效。並使敵軍"魔防"降低30%，持續2回合。
- **群體治療** | 治療 | cost 2 | cd 1 | range 3格 | area 3格
  [治療]主動使用，恢復範圍內多個部隊的生命值，恢復量為施法者智力的3倍。並驅散1個弱化效果。
- **淨化** | 魔法傷害 | cost 2 | cd 2 | range 2格 | area 單體
  [魔法傷害]攻擊單個敵軍，造成1.5倍傷害，目標為「魔物」時有特效。戰後去除目標身上2個強化效果。
- **天罰** | 魔法傷害 | cost 2 | cd 5 | range 自身 | area 5格
  [魔法傷害]暴擊率提升50%，對自身周圍5格內的所有敵軍造成0.35倍的範圍傷害。對「魔物」有特效。

## Rune / 鑄紋 skill (ZH)
- **暫無** — 

## Soldiers
- EN: Traumaturge, Witch, Wizard, Sorceress, Inquisitor, Bishop, Shrine Maiden, Forest Priest, Fighting Monk, Windbloom Ghanter, Elf, Elf Master, Wild Expedition
- soldier bonus from hero: HP 20% ATK 20% DEF 30% MDEF 30%
- ZH: 森林祭司, 靈宗鬥僧, 荒野考察隊, 風花頌唱者, 巫女, 魔女

## Bonds
- heart bond lv4 (ZH): 理財傳說：受到遠端攻擊時，遭受魔法傷害降低10%。天使投資人：遭受範圍傷害降低10%。
- heart bond lv7 (ZH): 理財傳說：部隊血量100%時，傷害提升10%。天使投資人：治療效果提升10%。
- heart bond lv10 (ZH): 英雄全屬性+5%。

## Recommended build (bannernews)
- enchant sets: Morning Glory, Full Moon, Light Curtain
- stars PvE/PvP: 3/4
- weapon: Night Bloom, Red Moon, Blue Moon
- armor: Ritual of Confusion, Twilight Guard, Flame Spirit Robe
- helm: Tennyo's Headdress, Electric Headwear, Demon Hunter`s Hat
- accessory: Holy Ring, Jugler Plushy, Swordsmith's Medal
- soldiers: Windbloom Ghanter, Forest Priest, Shrine Maiden, Bishop SP

## Notes (ZH community reading of skill text, NOT battle-verified)
- tags: 群體治療, 給友軍防一擊致命, 護盾, 友軍增傷, 傳送友軍, 再行動, 指揮, 4星
- 僧侶補師，保護一隻主力：把[綿毛泡影]掛在一名友軍身上（那隻無法被一擊致命，被打到快死時傳送回她身邊），掛完自己再行動。滿倉梭哈範圍補血加護盾、移動 +1、傷害 +15%。戰力 8488 但只有 4 星。沒有超絕。從文字推的，沒在戰鬥裡驗過
