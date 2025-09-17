def get_word_count(text: str):
    words = text.split()
    return len(words)

def count_chars(text: str):
    inventory: dict[str, int] = {}
    for c in text:
        char = c.lower()
        inventory[char] = inventory.get(char, 0) + 1 
    return inventory

def sort_dict(char_counts: dict[str, int]):
    char_list: list[dict[str, str|int]] = []
    for key, value in char_counts.items():
        if not key.isalpha():
            continue
        char_list.append({
            "char": key,
            "num": value,
            })
    char_list.sort(key=lambda x: x["num"], reverse=True)
    return char_list
