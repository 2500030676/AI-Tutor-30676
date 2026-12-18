#demonstrate GPT-2 tokenization, token IDs and attention mask

from transformers import AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("gpt2")

text=input("Enter text or sentence: ") or "what is artificial intelligence?"

#pt means pytorch tensors,np means numpy arrays,tf means tenosrflow tensors
#special tokens means [CLS],[SEP],[PAD] etc.
encoded_input = tokenizer(text, return_tensors='pt',add_sprecial_tokens=True)

token_ids =encoded_input["input_ids"]

tokens=tokenizer.convert_ids_to_tokens(token_ids[0])

#value 1 indicates the actual token ,we have consider this duting attention
#value 0 indicates padding position [PAD] ignore it during attention

attention_mask=encoded_input["attention_mask"]

print("Original Text: ",text)
print("number of tokens: ",len(tokens))
print("Tokens: ",tokens)
print("Token IDs: ",token_ids[0])
print("Attention Mask: ",attention_mask[0])


