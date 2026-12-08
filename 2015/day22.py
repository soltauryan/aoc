from aoc_utils.performance import time_function
from dataclasses import dataclass
import random
from copy import deepcopy
import heapq
from itertools import count


@dataclass
class Effect:
    name: str
    mana_cost: int
    mana_recharge_per_turn: int
    damage_per_turn: int
    healing_per_turn: int
    armor_per_turn: int
    turn_duration: int


class Entity:
    def __init__(
        self,
        hit_points: int,
        damage: int,
        mana_points: int,
        possible_effects: list("Effect"),
    ):
        self.hit_points = hit_points
        self.damage = damage
        self.current_effects = []
        self.possible_effects = possible_effects
        self.mana_points = mana_points
        self.mana_spent = 0

    def add_effect(self, effect: Effect) -> None:
        if self.mana_points >= effect.mana_cost:
            self.current_effects.append(effect)
            self.mana_points -= effect.mana_cost
            self.mana_spent += effect.mana_cost
        else:
            raise ValueError("Insufficient Mana")

    def process_turn(self, other: "Entity"):
        next_turn_effects = []
        # Reset armor to 0 for each turn for the player
        self.armor = 0

        for effect in self.current_effects:
            other.hit_points -= effect.damage_per_turn
            self.hit_points += effect.healing_per_turn
            self.armor += effect.armor_per_turn
            if effect.name == "Recharge" and effect.turn_duration != 6:
                self.mana_points += effect.mana_recharge_per_turn

            effect.turn_duration -= 1
            if effect.turn_duration > 0:
                next_turn_effects.append(effect)

        self.current_effects = next_turn_effects

        # Boss Turn
        next_turn_effects = []

        for effect in self.current_effects:
            other.hit_points -= effect.damage_per_turn
            self.hit_points += effect.healing_per_turn
            self.armor += effect.armor_per_turn
            if effect.name == "Recharge" and effect.turn_duration != 6:
                self.mana_points += effect.mana_recharge_per_turn

            effect.turn_duration -= 1
            if effect.turn_duration > 0:
                next_turn_effects.append(effect)

        self.current_effects = next_turn_effects

        # Boss attacks if alive
        if other.hit_points > 0:
            self.hit_points -= max(other.damage - self.armor, 1)
            

    def valid_effects_to_choose(self) -> list("Effect"):
        active_names = {effect.name for effect in self.current_effects}

        return [
            effect
            for effect in self.possible_effects
            if effect.name not in active_names and effect.mana_cost <= self.mana_points
        ]

    def battle_status(self, other: "Entity") -> str:
        if self.hit_points <= 0:
            return "PlayerDead"
        elif other.hit_points <= 0:
            return "BossDead"
        elif (
            self.mana_points < 53
            and self.possible_effects[4] not in self.current_effects
        ):
            return "ManaUnrecoverable"
        elif self.hit_points > 0 and other.hit_points > 0:
            return "BattleOngoing"


class Node:
    def __init__(
        self,
        player: Entity,
        boss: Entity,
        next_effect: Effect,
        parent: "Node | None" = None,
    ):
        self.player = deepcopy(player)
        self.boss = deepcopy(boss)

        self.next_effect = next_effect
        self.parent = parent

        if next_effect is not None:
            self.player.add_effect(deepcopy(next_effect))
            self.player.process_turn(self.boss)
        
        self.game_state = self.player.battle_status(self.boss)


    def valid_effects_for_next_layer(self):
        return self.player.valid_effects_to_choose()

    self.player.process_turn(boss)


def turn(player: Entity, boss: Entity, next_effect):
    player.add_effect(next_effect)
    player.process_turn(boss)


def p1_data_prep() -> list[Effect]:
    magic_missle = Effect(
        "Magic Missle",
        mana_cost=53,
        mana_recharge_per_turn=0,
        damage_per_turn=4,
        healing_per_turn=0,
        armor_per_turn=0,
        turn_duration=1,
    )
    drain = Effect(
        "Drain",
        mana_cost=73,
        mana_recharge_per_turn=0,
        damage_per_turn=2,
        healing_per_turn=2,
        armor_per_turn=0,
        turn_duration=1,
    )
    shield = Effect(
        "Shield",
        mana_cost=113,
        mana_recharge_per_turn=0,
        damage_per_turn=0,
        healing_per_turn=0,
        armor_per_turn=7,
        turn_duration=6,
    )
    poison = Effect(
        "Poison",
        mana_cost=173,
        mana_recharge_per_turn=0,
        damage_per_turn=3,
        healing_per_turn=0,
        armor_per_turn=0,
        turn_duration=6,
    )
    recharge = Effect(
        "Recharge",
        mana_cost=229,
        mana_recharge_per_turn=101,
        damage_per_turn=0,
        healing_per_turn=0,
        armor_per_turn=0,
        turn_duration=6,
    )

    return [magic_missle, drain, shield, poison, recharge]


def next_layer(node: Node):
    valid_next_layer_effects = Node.valid_effects_for_next_layer()
    node_set = set()
    for valid_effect in valid_next_layer_effects:
        potential_node

        node_set.add(Node(node.player, node.boss, valid_effect))

    return node_set


@time_function
def test_case_1() -> int:
    effects = p1_data_prep()
    effects_chosen = [
        effects[3],
        effects[0],
    ]
    player = Entity(10, 0, 250, effects)
    boss = Entity(13, 8, 0, effects)
    for next_effect in effects_chosen:
        print(player.battle_status(boss))
        turn(player, boss, next_effect)
    print(f"Boss health {boss.hit_points}")
    print(player.battle_status(boss))


@time_function
def test_case_2() -> int:
    effects = p1_data_prep()
    effects_chosen = [
        effects[4],
        effects[2],
        effects[1],
        effects[3],
        effects[3],
        effects[0],
    ]
    player = Entity(10, 0, 250, effects)
    boss = Entity(14, 8, 0, effects)
    for next_effect in effects_chosen:
        turn(player, boss, next_effect)
    print(f"Boss health {boss.hit_points}")


@time_function
def main_p1() -> int:
    effects = p1_data_prep()
    player = Entity(50, 0, 500, effects)
    boss = Entity(71, 10, 0, effects)
    node_set = set()
    node_set.add(
        Node(
            player,
            boss,
        )
    )
    turn(player, boss, next_effect)


@time_function
def main_p2(data):
    pass


if __name__ == "__main__":
    effects = p1_data_prep()

    # test_case_1()
    # test_case_2()
    # main_p1()
    # main_p2(raw_data)
