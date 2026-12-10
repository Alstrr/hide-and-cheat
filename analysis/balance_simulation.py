import random

rng = random.Random(42)

rounds = 10_000
guests_per_round = 3

cheater_probability = 0.5
clue_if_cheater = 0.8
clue_if_honest = 0.2

reward = 100
penalty = -150

print("Количество раундов:", rounds)
print("Посетителей в раунде:", guests_per_round)
cheater_count = 0
suspicious_count = 0
score_all = 0
score_random = 0
score_clues = 0

strategy_rng = random.Random(123)

for round_number in range(rounds):
    for guest_number in range(guests_per_round):
        is_cheater = rng.random() < cheater_probability

        if is_cheater:
            clue_probability = clue_if_cheater
            cheater_count += 1
        else:
            clue_probability = clue_if_honest

        has_clue = rng.random() < clue_probability

        if has_clue:
            suspicious_count += 1

        points = reward if is_cheater else penalty

        score_all += points

        if strategy_rng.random() < 0.5:
            score_random += points

        if has_clue:
            score_clues += points

total_guests = rounds * guests_per_round

print("Всего посетителей:", total_guests)
print("Шулеров:", cheater_count)
print("С подозрительным поведением:", suspicious_count)
print("\nСредние очки за раунд:")
print("Обвинять всех:", round(score_all / rounds, 2))
print("Обвинять случайно:", round(score_random / rounds, 2))
print("Обвинять по уликам:", round(score_clues / rounds, 2))
expected_all = guests_per_round * (
    cheater_probability * reward
    + (1 - cheater_probability) * penalty
)

expected_random = 0.5 * expected_all

expected_clues = guests_per_round * (
    cheater_probability * clue_if_cheater * reward
    + (1 - cheater_probability) * clue_if_honest * penalty
)

print("\nТеоретические средние очки за раунд:")
print("Обвинять всех:", round(expected_all, 2))
print("Обвинять случайно:", round(expected_random, 2))
print("Обвинять по уликам:", round(expected_clues, 2))