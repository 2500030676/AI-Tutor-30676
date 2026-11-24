tokens=["prasanthi","sandy","dhanasri","learn","python"]

print("token:",tokens)

print("length of token:",len(tokens))
print("First token:",tokens[0])
print("last token:",tokens[-1])
print("last token:",tokens[len(tokens)-1])

print("first two tokens:",tokens[0:2] )
print("tokens in reverse order:",tokens[::-1])
print("last two tokens:",tokens[-2:])

for token in tokens:
    print(token,end=",")