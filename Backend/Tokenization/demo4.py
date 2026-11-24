word=input("ENTER A WORD:") or "SANDY"

print("WORD:",word)
print("Length of the word:",len(word))

Characters=list(word)

print("Characters in the given word :",Characters)

pairs=list(zip(Characters,(Characters[1:])))

print("ADJACENT PAIRS:",pairs)