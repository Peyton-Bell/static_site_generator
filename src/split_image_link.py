from textnode import TextNode
from extract import extract_markdown_links, extract_markdown_images

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    extracted_images = extract_markdown_images(old_nodes)

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    extracted_links = extract_markdown_links(old_nodes)