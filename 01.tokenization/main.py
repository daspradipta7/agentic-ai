import tiktoken

encoding = tiktoken.encoding_for_model("gpt-4o")

encoded_str = encoding.encode("Hey There! My name is Pradipta")

print(f"Encode Str: {encoded_str}")

decode_str = encoding.decode(encoded_str)

print(f"Decode Str: {decode_str}")