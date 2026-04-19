# Huffman Coding Generator

import heapq
from collections import defaultdict

# Node class
class Node:
    def __init__(self, freq, char=None, left=None, right=None):
        self.freq = freq
        self.char = char
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.freq < other.freq


# Build Huffman Tree
def build_tree(text):
    freq = defaultdict(int)

    # Count frequency
    for ch in text:
        freq[ch] += 1

    heap = []
    for ch, f in freq.items():
        heapq.heappush(heap, Node(f, ch))

    # Build tree
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = Node(left.freq + right.freq, None, left, right)
        heapq.heappush(heap, merged)

    return heap[0]


# Generate codes
def generate_codes(node, current="", codes={}):
    if node is None:
        return

    if node.char is not None:
        codes[node.char] = current

    generate_codes(node.left, current + "0", codes)
    generate_codes(node.right, current + "1", codes)

    return codes


# Encode text
def encode(text, codes):
    return "".join(codes[ch] for ch in text)


# Decode text
def decode(encoded, root):
    result = ""
    node = root

    for bit in encoded:
        if bit == "0":
            node = node.left
        else:
            node = node.right

        if node.char is not None:
            result += node.char
            node = root

    return result


# Main Program
text = input("Enter text: ")

root = build_tree(text)
codes = generate_codes(root)

print("\nHuffman Codes:")
for ch, code in codes.items():
    print(ch, ":", code)

encoded_text = encode(text, codes)
print("\nEncoded:", encoded_text)

decoded_text = decode(encoded_text, root)
print("Decoded:", decoded_text)
