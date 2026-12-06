# Oscar A. Baez Rico — CCOM 4006, April 2024
# Original coursework logic; comments and blank lines condensed for publication.
import math
import operator
def load_data(fileName):
        original_string = ""
        with open(fileName) as file:
            original_string = file.readline().strip()
        return original_string
def compute_fd(V):
    HashTable = {}
    for K in V:
        if K in HashTable:
            HashTable[K] = HashTable[K] + 1
        else:
            HashTable[K] = 1
    return HashTable
class BTNode:
    def __init__(self, K = None, V = None):
        self.V = V
        self.K = K
        self.left = None
        self.right = None
def huffman_tree(FD):
    HuffmanTable = FD.items ();
    size = len(FD)
    SL = [BTNode(frequency,symbol) for symbol,frequency in HuffmanTable]
    SL.sort(key = operator.attrgetter('K'))
    for i in range (size - 1):
        N = BTNode()
        N.left = x = MINFREQREMOVE(SL)
        N.right = y = MINFREQREMOVE(SL)
        N.K = x.K + y.K
        N.V = x.V + y.V
        SL.append(N)
        SL.sort(key=operator.attrgetter('K'))
    return MINFREQREMOVE(SL)
def MINFREQREMOVE (SL):
        return SL.pop(0)
def huffman_code (root):
    codeMap= {}
    def treeTravel(node, code):
        if node.V is not None:
            codeMap[node.V] = code
        if node.left is not None:
            treeTravel(node.left, code + "0")
        if node.right is not None:
            treeTravel(node.right, code + "1")
    treeTravel(root,"")
    return codeMap
def encode (codeMap,inputString):
    encodedString = ""
    for symbol in inputString:
        encodedString = encodedString + codeMap[symbol]
    return encodedString
def process_results (FD, HC, InputString, OutputString):
    OriginalSringSize = len(InputString)
    EncodedStringSize = math.ceil(len(OutputString)/8)
    DFS = ((OriginalSringSize - EncodedStringSize) / (OriginalSringSize)) * 100
    print("Symbol"   + "\t " + "Frequency" + "\t" + "Code")
    print("------"   + "\t " + "---------" + "\t" + "----")
    for symbol, frequency in sorted(FD.items(), key=lambda item: item[1], reverse=True):
        print(f"{symbol} \t {frequency} \t         {HC[symbol]}")
    print("                 ")
    print("Original string: ")
    print(InputString)
    print("Encoded string: ")
    print(OutputString)
    print("                 ")
    print(f"The original string requires {OriginalSringSize} bytes.")
    print(f"The encoded string requires {EncodedStringSize} bytes.")
    if DFS.is_integer():
        print("Difference in space required is {}%.".format(int(DFS)))
    else:
        print("Difference in space required is {:.2f}%.".format(DFS))
try:
    file_name = "stringData.txt";
    file_string = load_data(file_name)
    symbol_freq = compute_fd(file_string)
    frequencyTable = dict(sorted(symbol_freq.items()))
    root = huffman_tree(frequencyTable)
    code_map = huffman_code(root)
    encodedString = encode(code_map,file_string)
    process_results(frequencyTable,code_map,file_string,encodedString)
except FileNotFoundError:
    print("ERROR: File not found")
