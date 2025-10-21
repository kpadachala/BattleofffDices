#!/usr/bin/env python3
"""
battle_game.py
Ultimate Multiplayer Battle of Dices - OOP version for DS2006 Lab 13
"""

import csv
import datetime
import random
import uuid

RESULTS_FILE = "results.csv"


class Player:
    def __init__(self, name: str):
        self.name = name


class Dice:
    def __init__(self, sides: int = 6):
        self.sides = sides

    def roll(self):
        return random.randint(1, self.sides)


class ResultLogger:
    HEADER = ["timestamp", "game_id", "round", "player", "dice_values", "sum", "is_round_winner"]

    def __init__(self, filename=RESULTS_FILE):
        self.filename = filename
        try:
            with open(self.filename, "x", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(self.HEADER)
        except FileExistsError:
            pass

    def log_round(self, game_id, round_no, results):
        timestamp = datetime.datetime.utcnow().isoformat()
        with open(self.filename, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            for r in results:
                writer.writerow([
                    timestamp,
                    game_id,
                    round_no,
                    r["player"],
                    ";".join(map(str, r["dice_values"])),
                    r["sum"],
                    int(r["winner"]),
                ])


class BattleGame:
    def __init__(self, players, dice_per_player=1, dice_sides=6):
        self.players = players
        self.dice_per_player = dice_per_player
        self.dice = Dice(dice_sides)
        self.logger = ResultLogger()
        self.game_id = uuid.uuid4().hex[:8]

    def play_round(self, round_no):
        results = []
        for p in self.players:
            dice_values = [self.dice.roll() for _ in range(self.dice_per_player)]
            total = sum(dice_values)
            results.append({"player": p.name, "dice_values": dice_values, "sum": total, "winner": False})

        max_sum = max(r["sum"] for r in results)
        for r in results:
            if r["sum"] == max_sum:
                r["winner"] = True

        self.logger.log_round(self.game_id, round_no, results)
        return results


def main():
    print("=== Ultimate Multiplayer Battle of Dices ===")
    n = int(input("Enter number of players: "))
    players = [Player(input(f"Enter name for Player {i+1}: ") or f"Player{i+1}") for i in range(n)]
    dice_per_player = int(input("Enter number of dice per player (default 1): ") or "1")

    game = BattleGame(players, dice_per_player)
    round_no = 1

    while True:
        cmd = input("\nPress Enter to roll dice (q to quit): ").strip().lower()
        if cmd == "q":
            print("Game Over! Results saved to results.csv")
            break

        results = game.play_round(round_no)
        print(f"\nRound {round_no} results:")
        for r in results:
            mark = "*" if r["winner"] else " "
            print(f"{mark} {r['player']} rolled {r['dice_values']} → total {r['sum']}")
        round_no += 1


if __name__ == "__main__":
    main()
