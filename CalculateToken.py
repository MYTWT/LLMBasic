import tiktoken
def main():
    encoding=tiktoken.encoding_for_model("gpt-4o-mini")
    tokens=encoding.encode("My name is MyTwT")
    print(tokens)
    print(len(tokens))
main()

