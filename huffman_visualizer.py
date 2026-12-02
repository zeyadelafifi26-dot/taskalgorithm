class Node:
    def __init__(self, char, freq, left=None, right=None):
        self.char = char          # None for internal nodes
        self.freq = freq
        self.left = left
        self.right = right

def countLetters(text):
    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1
    return freq

def buildTree(freq):
    heap = []                     
    order = 0                     
    for ch in freq:
        heap.append((freq[ch], order, Node(ch, freq[ch])))
        order += 1
    heap.sort()
    frames = [([item[2] for item in heap], "Start: one node for each character")]
    step = 1
    while len(heap) > 1:
        f1, o1, a = heap.pop(0)                   
        f2, o2, b = heap.pop(0)
        parent = Node(None, f1 + f2, a, b)
        heap.append((parent.freq, order, parent))
        order += 1
        heap.sort()
        caption = "Step %d: merge %d + %d = %d" % (step, f1, f2, f1 + f2)
        frames.append(([item[2] for item in heap], caption))
        step += 1
    return heap[0][2], frames

def getCodes(node, code, codes):
    if node.left is None:                         
        codes[node.char] = code if code != "" else "0"
        return
    getCodes(node.left, code + "0", codes)        
    getCodes(node.right, code + "1", codes)       

def name(ch):
    return "space" if ch == " " else ch

def showTree(node, indent, edge):                 
    if node.left is None:
        label = name(node.char) + " (" + str(node.freq) + ")"
    else:
        label = "[" + str(node.freq) + "]"
    print(indent + edge + label)
    if node.left is not None:
        showTree(node.left, indent + "    ", "0-- ")    
        showTree(node.right, indent + "    ", "1-- ")   

def showFrame(forest, caption):
    print("=" * 40)
    print(caption)
    print("=" * 40)
    for tree in forest:
        showTree(tree, "", "")
        print()

text = input("Enter any text: ")
if text == "":
    text = "abracadabra"
    print("(no text entered, using:", text + ")")

freq = countLetters(text)
root, frames = buildTree(freq)
codes = {}
getCodes(root, "", codes)

print()
for forest, caption in frames:                    
    showFrame(forest, caption)

print("Char | Count | Code")
for ch in sorted(codes, key=lambda c: len(codes[c])):
    print(name(ch), "|", freq[ch], "|", codes[ch])
encoded = ""
for ch in text:
    encoded = encoded + codes[ch]
print()
print("Encoded text:", encoded)
print("Bits with Huffman:", len(encoded), "   Bits with normal 8-bit text:", len(text) * 8)