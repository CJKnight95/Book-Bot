def word_count(text: str) -> int:
    words = text.split()
    return len(words)

def character_count(text: str) -> dict[str, int]:
    characters = {}
    for x in text:
        char = x.lower()
        if char in characters:
            characters[char] += 1
        else:
            characters[char] = 1
    return characters

def sort_on(char_count: tuple[str, int]) -> int:
    return char_count[1]

def chars_dict_to_sorted_list(characters: dict[str, int]) -> list[tuple[str, int]]:
    list_sort: list[tuple[str, int]] = []
    for char in characters:
        list_sort.append((char, characters[char]))
    return sorted(list_sort, key=sort_on, reverse=True)
