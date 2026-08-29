def rail_fence_encrypt(text, key):
    rail = [['\n' for i in range(len(text))]
            for j in range(key)]

    direction = False
    row = 0

    for col in range(len(text)):

        if row == 0 or row == key - 1:
            direction = not direction

        rail[row][col] = text[col]
        row += 1 if direction else -1

    result = ""

    for i in range(key):
        for j in range(len(text)):
            if rail[i][j] != '\n':
                result += rail[i][j]

    return result


text = input("Enter text: ")
key = int(input("Enter key: "))

print("Encrypted Text:", rail_fence_encrypt(text, key))
