# Omnimagus / Омнимаг

names: Omnimagus | Омнимаг
rarity: LLR
factions: Meteor Strike / 流星直擊, Origin of Light / 光之起源, Glory of Light / 光輝軍團
gender: female
series_part:  | forge(Ковка): - | SP: -
forge_weapon_types: staff, hammer | forge_armor: heavy
name_match: bannernews-only
sources: bannernews(EN/RU)

## Talent
- EN: **Progenitor of Arcane Magic** — Increases INT by (10, 15, 20, 25)%; the unit has no damage penalty in melee combat. When an opponent affected by [Insight] or [Elemental Bomb] uses a skill to attack or initiate combat, the opponent's attack frequency (number of strikes) during that engagement is reduced by 25%. When an enemy uses a skill, they gain the [Insight] effect. If the enemy is already affected by [Insight], they gain [Elemental Bomb] instead: 'Deals fixed damage equal to (1, 1, 1.5, 1.5)x the Omnimage's INT to all allies within a 1-circle radius, both before the skill is used and after the action concludes. Loses 1 stack when another ally uses a skill on this unit.' Can stack up to 2 times; lasts for 2 turns. Cannot be negated (via immunity) or dispelled.

## Classes (max-level base stats)
-  [mage_LLR] HP 4515 ATK 256 INT 596 DEF 308 MDEF 387 SKL 123 | range 2 | move 3 (ходьба)
  - bond lv4: When attacking and entering combat the character takes 10% less magic damage. | bond lv7: When a unit's HP is above 80%, the damage dealt when entering combat increases by 10%.
-  [lance_LLR] HP 4870 ATK 256 INT 596 DEF 346 MDEF 322 SKL 165 | range 1 | move 3 (ходьба)
  - bond lv4: When a unit's HP is at 100%, damage taken is reduced by 10%. | bond lv7: When attacking and entering combat damage dealt increases by 10%.

## Skill tree (EN, bannernews; slot -> skills unlocked)
- [0 (base)] **Explosive Strike** (Взрывной удар) | type: magical damage | cost: 2 | range: 2 | area: one target | cd: 2
  [Passive] Whenever an ally within a 3-tile radius actively uses a skill, the cooldown of one of hero's random skills is reduced by 3. [Magic Damage] Attacks a single enemy, dealing 1.5x damage. Damage increases by 10% for each enemy with an [Elemental Bomb] within a 3-tile radius of the target (up to a maximum of 50%). Restores HP equal to 30% of the damage dealt during combat. Melee soldiers also participate in the attack.
- [0 (base)] **Mystic Art** (Мистическое искусство) | type: active | cost: 2 | range: 3 | area: one target | cd: 1
  [Passive] At the start of the turn, applies an effect to 2 adjacent allies: 'When using a skill to deal damage to an enemy, apply [Elemental Bomb] to that enemy.' Cannot be dispelled. [Active] Grants the target ally and this unit +2 Mobility for 2 turns, along with the [Magic Art] effect: 'After the next skill deals damage, that skill's cooldown is reduced by 5; the target also suffers -2 Mobility for 1 turn and becomes unable to use Guard effects.' Lasts 2 turns; cannot be dispelled.
- [1A] **Prayer** (Молитва) | type: heal | cost: 2 | range: 3 | area: 6 | cd: 3
  [Assist] Active skill. Heals multiple units in a large area. Restores HP equal to 4x the caster's INT and restores 20% of HP upon completion of the action. Lasts 2 turns.
- [1C] **Elemental Creation and Destruction** (Стихийное создание и разрушение) | type: magical damage | cost: 3 | range: 2 | area: one target | cd: 5
  [Passive] Grants immunity to debuffs from enemies affected by [Elemental Bomb]. For each [Elemental Bomb] present on enemies, the unit takes 15% less damage and restores HP equal to 1x INT before entering combat (up to a maximum of 5 [Elemental Bombs]). [Magic Damage] Attacks a single enemy, dealing 1.8x damage. Before combat triggers all [Elemental Bombs] on enemies within a 3-tile radius. When attacking an enemy with an [Elemental Bomb], a special effect is triggered, granting the unit [Omniscience]: 'If there are 2 or more enemies with an [Elemental Bomb] within 1 circle of the hero, no enemy on the battlefield can evade fixed damage (excluding percentage-based damage); if an enemy with an [Elemental Bomb] within 3 tiles enters combat using a skill, their attack frequency is reduced (in PvE mode, this instead reduces ATK and INT by 20%); if enemies are moved beyond the command range (3 tiles), they incur an additional cost of 2 Mobility points.' Lasts 2 turns; cannot be dispelled. Melee soldiers also attack when this skill is used.
- [2A] **Meditation** (Медитация) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] When a unit's HP is above 90%, its INT and MDEF are increased by 10%.
- [2A] **Fair Fight** (Честный бой) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] If you have more than 90% HP before the battle and your DEF is higher than the enemy's, you can attack first.
- [2C] **Blast** (Взрыв) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] If a unit's HP is above 80%,when a battle is initiated, the damage received during the battle is reduced by 30%.
- [2C] **Neutralizing Fire** (Нейтрализующий огонь) | type: phys. dmg | cost: 2 | range: 2 | area: Single | cd: 2
  [Physical Damage] Attacks one enemy, dealing 1.25x damage. When this unit is in defensive terrain, deals fixed damage once before the start of battle. (Damage is equal to 1x ATK of the Hero).
- other personal skills (3C / transformed / not slotted):
  - **Elemental Magic** (Стихийная магия) | type: passive | cost: 1 | range: - | area: - | cd: -
  [Passive] At the end of a turn the unit may teleport to an adjacent tile next to any unit within a 5-tile radius (or anywhere on the battlefield if the target is an enemy affected by [Elemental Bomb]). Existing buff durations do not decrease; the unit may move an additional 3 tiles and attack again (this teleportation and additional action effect can only trigger once per turn). After completing any action the unit may choose one of three 'Elemental Spell' skills to cast: Fireburst, Luminous Rotation, or Star Weaving. [Fireburst]: Deals 0.2x AoE damage within a 3-tile radius of the caster and applies 1 stack of [Elemental Bomb] to all affected enemies. [Luminous Rotation]: Targets 2 allies and grants them an effect: 'When the ally hits or kills by enemy using a skill, they apply 1 stack of [Elemental Bomb] to that enemy.' [Star Weaving]: Grants an effect: 'When attacking by enemy and entering combat, consume 1 turn of this effect's duration to gain a Shield equal to 3x INT.' Lasts 2 turns; cannot be dispelled.

## Soldiers
- EN: Witch, Sorceress, Dark Alchemist, Fairy Spirit Prophet, Poison Bat Mage, Elite Infantry, Highland Warrior, Sand Sea Mercenary, Amazon, Amazon Champion, Treant Guard, Elf, Sky Archer, Emerald Wing Archer
- soldier bonus from hero: HP 35% ATK 40% DEF 15% MDEF 20%
