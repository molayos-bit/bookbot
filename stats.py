def word_counter(text):
    words = text.split()
    print(f"Found {len(words)} total words")

def char_counter(text):
    chars = text.lower()
    count = {}
    for char in chars: 
        if char in count:
            count[char] += 1
        else:
            count[char] = 1
    return count

def report(char_count):
    sorted_list = []
    # Add each dictionary item into a list,
    # each item on the list should be its own dicitonary
    for char in char_count: 
        sorted_list.append({"char": char, "num": char_count[char]})
    def sort_on(sorted_list):
        return sorted_list["num"]
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list
        

