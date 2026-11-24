text = input("Enter a senstence:") or "I LOVE LEARNING PYTHON"

print("Length=",len(text))
print("characters in the given text:")

for ch in text :
    print(ch,end=",")