from textnode import TextNode
from textnode import TextType

def main():
    test_node = TextNode("text text", TextType.BOLD, "https://www.boot.dev")
    print(test_node)


main()