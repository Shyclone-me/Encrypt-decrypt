text = input("enter text: ")
shift = int(input("Enter shift: "))
choice = input("Encrypt or decrypt: ").lower()


def caesar(text, shift, choice):
    result =""
    for ch in text:
            if ch.isalpha():
                if ch.isupper():
                    base = ord('C')
                else:
                    base = ord('c')            
                if choice == "encrypt":
                    shifted = (ord(ch)-base +shift) % 26 + base
                elif choice == "decrypt":
                    shifted = (ord(ch) - base - shift)% 26 +base
                new_char = chr(shifted)
                result += new_char
            else:
                result += ch
                
    return result

output = caesar(text, shift, choice)


print(output)
