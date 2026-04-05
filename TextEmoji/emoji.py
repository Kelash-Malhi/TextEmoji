# Emoji/Text Converter
emoji_dict = {
    'A': '🍎', 'B': '🍌', 'C': '🌶️', 'D': '🍩',
    'E': '🥚', 'F': '🍟', 'G': '🍇', 'H': '🌺',
    'I': '🍦', 'J': '🥨', 'K': '🥝', 'L': '🍋',
    'M': '🍈', 'N': '🥜', 'O': '🍊', 'P': '🥞',
    'Q': '🥑', 'R': '🍉', 'S': '🍓', 'T': '🍵',
    'U': '🦄', 'V': '🌋', 'W': '👩‍🦰', 'X': '❌',
    'Y': '✌️', 'Z': '⚡',
    ' ': ' ', '0': '0', '1': '1', '2': '2',
    '3': '3', '4': '4', '5': '5', '6': '6',
    '7': '7', '8': '8', '9': '9'
}

# Reverse dictionary
reverse_emoji_dict = {v: k for k, v in emoji_dict.items()}

def text_to_emoji(text):
    result = ''
    for char in text.upper():
        result += emoji_dict.get(char, char) + ' '
    return result

def emoji_to_text(emoji_text):
    result = ''
    for char in emoji_text.split(' '):
        result += reverse_emoji_dict.get(char, char)
    return result

# Loop for user interaction
while True:
    print("Choose an option:")
    print("1. Text → Emoji")
    print("2. Emoji → Text")
    print("3. Exit")

    choice = input("Enter choice (1/2/3): ")

    if choice == '1':
        text = input("Enter text: ")
        print("Emoji Version:", text_to_emoji(text))

    elif choice == '2':
        emoji_input = input("Enter emojis (space between emojis): ")
        print("Text Version:", emoji_to_text(emoji_input))

    elif choice == '3':
        print("Exiting program... ")
        break

    else:
        print("Invalid choice, try again ")