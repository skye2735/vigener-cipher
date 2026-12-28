
def shift_letter(letter, k):
    if letter < 'a' or letter > 'z':
        return letter
    return chr((ord(letter) - ord('a') + k) % 26 + ord('a'))

def vignere(message, key):
    result = ""
    # i represents how many letters have been encrypted
    i = 0 
    for ch in message.lower():
        if 'a' <= ch <= 'z':
            # i % len(key) repeats each letter of the key (ex; dog --> d o g d o g ...)
            key_letter = key[i % len(key)]
            # turn key_letter into a number
            shift = ord(key_letter) - ord('a')
            # shift ch by that much
            result = result + shift_letter(ch, shift)
            i = i + 1
        else:
            result = result + ch
    return result

def decrypt(secret, key):
    result = ""
    # i represents how many letters have been encrypted
    i = 0 
    for ch in secret.lower():
        if 'a' <= ch <= 'z':
            # i % len(key) repeats each letter of the key (ex; dog --> d o g d o g ...)
            key_letter = key[i % len(key)]
            # turn key_letter into a number
            shift = - (ord(key_letter) - ord('a'))
            # shift ch by that much
            result = result + shift_letter(ch, shift)
            i = i + 1
        else:
            result = result + ch
    return result

# testing it all out
secret = vignere("aaaaaa", "dog")
print(secret)
print(decrypt(secret, "dog"))