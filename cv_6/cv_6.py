def average_value(values, round_to=2):
    return round(sum(values) / len(values), round_to)


print(average_value([1200, 980, 1430]))       # round_to=2
print(average_value([1200, 980, 1430], 1))    # round_to=1
print()

def convert_coins(value, from_currency, to_currency):
    if from_currency == "gold" and to_currency == "gems":
        return value / 100
    if from_currency == "gems" and to_currency == "gold":
        return value * 100
    return value


print(convert_coins(2500, "gold", "gems"))
print()

print(convert_coins(value=2500, from_currency="gold", to_currency="gems"))
print()

def compute_score_delta(score, baseline, multiplier=1.0, round_to=2):
    return round((score - baseline) * multiplier, round_to)


print(compute_score_delta(1540, 1200, round_to=1))
print(compute_score_delta(1540, 1200, 0.5, round_to=3))
print()

def normalize_signal(values, min_value=0, max_value=1):
    low = min(values)
    high = max(values)
    scale = high - low
    return [min_value + (v - low) * (max_value - min_value) / scale for v in values]


print(normalize_signal([2, 4, 6], max_value=100))
print(normalize_signal([2, 4, 6], 0, 100))
print()

def basic_stats(values):
    return min(values), max(values), round(sum(values) / len(values), 2)


min_v, max_v, avg_v = basic_stats([1200, 980, 1430, 1600, 890])
print(min_v, max_v, avg_v)
print()

stats = basic_stats([1200, 980, 1430, 1600, 890])
print(stats)      # (890, 1600, 1220.0)
print(stats[0])   # min
print(stats[1])   # max
print(stats[2])   # avg

print()

avg_only = basic_stats([1200, 980, 1430, 1600, 890])[2]
print(avg_only)

print()

stats_tuple = (890, 1600, 1220.0)
min_v, max_v, avg_v = stats_tuple

stats_list = [890, 1600, 1220.0]
min_v, max_v, avg_v = stats_list

# min_v, max_v = stats_tuple  # ValueError: too many values to unpack
print()

def local_demo():
    value = "local"
    print("uvnitř funkce:", value)


local_demo()
# print(value)  # NameError: value mimo funkci neexistuje
print()

DEFAULT_ROUND = 2


def round_value(value):
    return round(value, DEFAULT_ROUND)


print(round_value(12.3456))  # 12.35
print()

player_name = "GlobalPlayer"


def show_player():
    player_name = "LocalPlayer"
    print("ve funkci:", player_name)


show_player()
print("mimo funkci:", player_name)
print()

counter = 10


def increment_bad():
    # Python to chápe jako lokální proměnnou `counter`,
    # takže řádek níže spadne na UnboundLocalError.
    counter = counter + 1
    return counter
print()

counter = 10


def increment_global():
    global counter
    counter = counter + 1
    return counter


print(increment_global())  # 11
print(counter)             # 11
print()



