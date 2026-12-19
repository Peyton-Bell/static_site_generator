from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
        elif not delimiter or delimiter not in node.text:
            raise Exception("delimiter not in text")
        else:
            split_list = node.text.split(delimiter)

            # if it starts with the delimiter
            if node.text[0] == delimiter[0]:
                for i in range(len(split_list)):
                    if i % 2 == 0:
                        new_nodes.append(TextNode(split_list[i], text_type))
                    else:
                        new_nodes.append(TextNode(split_list[i], TextType.TEXT))

            #if it doesn't start with delimiter
            else:
                for i in range(len(split_list)):
                    if i % 2 == 0:
                        new_nodes.append(TextNode(split_list[i], TextType.TEXT))
                    else:
                        new_nodes.append(TextNode(split_list[i], text_type))

    return new_nodes
