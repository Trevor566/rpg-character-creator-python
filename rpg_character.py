full_dot = '●'
empty_dot = '○'


def create_character(name, strength, intelligence, charisma):
    if not isinstance(name, str):
        return "The character name should be a string."
    if name == "":
        return "The character should have a name."
    if len(name) > 10:
        return "The character name is too long."
    if " " in name:
        return "The character name should not contain spaces."

    stats = [strength, intelligence, charisma]

    if not all(isinstance(stat, int) for stat in stats):
        return "All stats should be integers."
    if any(stat < 1 for stat in stats):
        return "All stats should be no less than 1."
    if any(stat > 4 for stat in stats):
        return "All stats should be no more than 4."
    if sum(stats) != 7:
        return "The character should start with 7 points."

    def build_stat_line(label, value):
        return f"{label} {full_dot * value}{empty_dot * (10 - value)}"

    return (
        f"{name}\n"
        f"{build_stat_line('STR', strength)}\n"
        f"{build_stat_line('INT', intelligence)}\n"
        f"{build_stat_line('CHA', charisma)}"
    )


# --- USER INPUT PART ---
name = input("Enter character name: ")

try:
    strength = int(input("Enter Strength (1–4): "))
    intelligence = int(input("Enter Intelligence (1–4): "))
    charisma = int(input("Enter Charisma (1–4): "))
except ValueError:
    print("All stats should be integers.")
else:
    result = create_character(name, strength, intelligence, charisma)
    print("\n--- CHARACTER CREATED ---")
    print(result)