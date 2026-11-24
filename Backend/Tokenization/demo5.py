corpus={"play":5,"playing":3,"played":2}

print("CORPUS:",corpus)
print("Length of corpus:",len(corpus))
for k in corpus.keys():
    print(k)
for v in corpus.values():
    print(v)
for [k,v] in corpus.items():
    print(k,v)