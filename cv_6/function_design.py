# function_design.py

def analyze_password(
        password,
        min_length=8,
        require_digit=True,
        require_upper=True,
        require_symbol=False,
        banned_words=None
):
    if banned_words is None:
        banned_words = ['heslo', 'password', '1234']

    symbols = "!@#$%^&*()-_=+[]{};:,.?"
    missing_rules = []
    active_rules_count = 0

    # 1. Kontrola délky (vždy aktivní)
    active_rules_count += 1
    if len(password) < min_length:
        missing_rules.append("min_length")

    # 2. Kontrola číslice
    if require_digit:
        active_rules_count += 1
        if not any(char.isdigit() for char in password):
            missing_rules.append("digit")

    # 3. Kontrola velkého písmene
    if require_upper:
        active_rules_count += 1
        if not any(char.isupper() for char in password):
            missing_rules.append("upper")

    # 4. Kontrola symbolu
    if require_symbol:
        active_rules_count += 1
        if not any(char in symbols for char in password):
            missing_rules.append("symbol")

    # 5. Kontrola zakázaných slov (vždy aktivní)
    active_rules_count += 1
    password_lower = password.lower()
    if any(word.lower() in password_lower for word in banned_words):
        missing_rules.append("banned_word")

    # Výpočty výstupů
    is_strong = len(missing_rules) == 0
    passed_rules_count = active_rules_count - len(missing_rules)
    score_percent = int((passed_rules_count / active_rules_count) * 100)

    return is_strong, score_percent, missing_rules


# --- TESTOVACÍ VOLÁNÍ ---

print("1. Poziční argumenty:")
print(analyze_password("Abc1", 5, True, True, False, ["admin"]))
# Čitelnost: Nízká.
# Výhody: Rychlý zápis.
# Nevýhody: Není jasné, co znamenají hodnoty True/False nebo 5 bez neustálého nahlížení do definice funkce. Snadno dojde k záměně pořadí.

print("\n2. Mix pozičních a pojmenovaných argumentů:")
print(analyze_password("MojeHeslo123", min_length=10, require_symbol=True))
# Čitelnost: Dobrá.
# Výhody: Heslo jako hlavní subjekt je pozičně, zbytek je jasně dokumentován názvem parametru.
# Nevýhody: Pokud se změní pořadí parametrů v definici, poziční část může selhat.

print("\n3. Vypnuté pravidlo pro symbol (použití defaultů):")
print(analyze_password("SilneHeslo1", require_symbol=False))
# Čitelnost: Velmi dobrá.
# Výhody: Explicitně říkáme, že symbol nechceme, zbytek necháváme na prověřeném nastavení.
# Nevýhody: Žádné zásadní.

print("\n4. Vlastní seznam banned_words a pojmenované argumenty:")
print(analyze_password(password="Leto2024!", banned_words=["leto", "zima"]))
# Čitelnost: Nejvyšší.
# Výhody: Naprosto jasné, co která hodnota znamená. Bezpečné proti změnám v pořadí parametrů funkce.
# Nevýhody: Upovídanost (více psaní).