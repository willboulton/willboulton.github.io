---
layout: post
title: "Genomics and Compression"
date: 2020-03-01 00:00:00 +0000
description: "Exploring the relationship between genomic sequences and data compression."
tags: ["genomics", "bioinformatics", "computing"]
categories: []
---

```python
import bisect
from itertools import product
from functools import reduce

from bitstring import BitStream, BitArray
import matplotlib.pyplot as plt
from hmmlearn import hmm
import numpy as np
from sklearn import manifold
import genomics_compression_helpers as helpers

%matplotlib inline
```

```python
def naive_compression(genome):
    
    d = {
        "A":BitArray("0b00"),
        "G":BitArray("0b01"),
        "C":BitArray("0b10"),
        "T":BitArray("0b11")
    }
    
    bits = BitArray(2*len(genome))
    for pos, character in enumerate(genome):
        bits[2*pos:2*pos+2] = d[character]
    
    return bits

class Tree():
    
    def __init__(self, left, right):
        self.left = left
        self.right = right

    def __str__(self):
        return f"({str(self.left)}, {str(self.right)})"

def message_tree(message_probs_dictionary):
    
    messages_as_list = list(message_probs_dictionary.items())
    messages_as_list.sort(key=lambda x: x[1])
    messages = [x[0] for x in messages_as_list]
    message_probs = [x[1] for x in messages_as_list]
    
    return message_tree_internal(messages, message_probs)


def message_tree_internal(messages, message_probs):
    
    while(len(messages) > 1):
        
        leaves = Tree(messages[0], messages[1])
        leaf_prob = message_probs[0] + message_probs[1]
        new_index = bisect.bisect_right(message_probs[2:], leaf_prob)
        messages = messages[2:]
        messages.insert(new_index, leaves)
        message_probs = message_probs[2:]
        message_probs.insert(new_index, leaf_prob)
        
    return messages[0]
    
# python is terrible at doing high-depth recursion but this function 
# should only go to a depth of log(n) and therefore should be ok.
def tree_to_encoding(message_tree):
    coding_dict = {}
    
    if isinstance(message_tree, Tree):
        for k, v in tree_to_encoding(message_tree.left).items():
            v.insert("0b0", 0)
            coding_dict[k] = v
        
        for k, v in tree_to_encoding(message_tree.right).items():
            v.insert("0b1", 0)
            coding_dict[k] = v
    
        return coding_dict
    
    else:
        return {message_tree: BitArray()}
    

def compute_huffman_code(message_probs):
    """
    The input is a dictionary of messages, and their relative probabilities (which must add to 1). 
    The output is a dictionary of each message and it's new codeword (a bytestring) in the Huffman encoding. 
    """
    
    return tree_to_encoding(message_tree(message_probs))


def expected_compression(message_probs, message_encoding):
    """
    It is implicit that the messages are strings from the alphabet {A, C, G, T} so each symbol occupies 2 bits. 
    """
    
    expected_original_size = 2 * sum([len(m[0]) * m[1] for m in message_probs.items()])
    
    expected_compressed_size = sum([len(message_encoding[k]) * message_probs[k] for k in message_encoding.keys()])
    
    return expected_compressed_size/expected_original_size
```

```python
with open("/home/will/Desktop/projects/genomics-1/data/sar-cov-2/txtfiles/LC528232.txt") as fh:
    genome = ""
    for l in fh:
        genome += l[:-1]
    
    genome = genome[1:]
```

```python
alphabet = "AGCT"

N = 3
countn = {reduce(lambda s, t: s+t, x) : 0 for x in product(alphabet, repeat=N)}
```

```python
i = 0
buffer = ""
for x in genome:
    i += 1
    buffer += x
    
    if i <= N:
        continue
        
    else:
        buffer = buffer[1:]
        if buffer in countn:
            countn[buffer] +=1
        else:
            countn[buffer] = 1

l = len(genome)
for x in countn:
    countn[x]/= N*l
```

```python
countn
```

```
{'AAA': 0.010077700857273447,
 'AAG': 0.006454633624293502,
 'AAC': 0.006855957994715896,
 'AAT': 0.00852814287147587,
 'AGA': 0.006744479002931897,
 'AGG': 0.0036565109305151445,
 'AGC': 0.003355517652698349,
 'AGT': 0.005674280681805513,
 'ACA': 0.009018650435325463,
 'ACG': 0.0018282554652575723,
 'ACC': 0.004180462191899936,
 'ACT': 0.007513684046241486,
 'ATA': 0.00523951261384792,
 'ATG': 0.008093374803518277,
 'ATC': 0.0037902857206559425,
 'ATT': 0.008639621863259868,
 'GAA': 0.005975273959622309,
 'GAG': 0.00331092605598475,
 'GAC': 0.0037902857206559425,
 'GAT': 0.0049050756384959255,
 'GGA': 0.0031437075683087524,
 'GGG': 0.0014938184899055773,
 'GGC': 0.0024859815167831622,
 'GGT': 0.005049998327815123,
 'GCA': 0.004147018494364737,
 'GCG': 0.000981015127699185,
 'GCC': 0.0020846571463607683,
 'GCT': 0.005819203371124712,
 'GTA': 0.005228364714669521,
 'GTG': 0.0061647882456551065,
 'GTC': 0.0029987848789895543,
 'GTT': 0.007792381525701482,
 'CAA': 0.00783697312241508,
 'CAG': 0.004882779840139126,
 'CAC': 0.005116885722885522,
 'CAT': 0.005395583202345518,
 'CGA': 0.001059050421947984,
 'CGG': 0.0008472403375583871,
 'CGC': 0.0010813462203047835,
 'CGT': 0.001906290759506371,
 'CCA': 0.00394635630915354,
 'CCG': 0.0008249445392015874,
 'CCC': 0.0012931563046943804,
 'CCT': 0.003823729418191142,
 'CTA': 0.006253971439082305,
 'CTG': 0.005518210093307916,
 'CTC': 0.0032105949633791514,
 'CTT': 0.008227149593659075,
 'TAA': 0.008026487408447879,
 'TAG': 0.004782448747533527,
 'TAC': 0.006777922700467097,
 'TAT': 0.0069339932889646945,
 'TGA': 0.007034324381570293,
 'TGG': 0.006175936144833506,
 'TGC': 0.0060979008505847076,
 'TGT': 0.009553749595888655,
 'TCA': 0.006120196648941507,
 'TCG': 0.0012597126071591809,
 'TCC': 0.0023299109282855644,
 'TCT': 0.006053309253871108,
 'TTA': 0.009799003377813451,
 'TTG': 0.009096685729574262,
 'TTC': 0.005763463875232713,
 'TTT': 0.01124823027100543}
```

```python
code = compute_huffman_code(countn)
```

```python
expected_compression(countn, code)
# this is a bit rubbish
```

```
0.9715644301737018
```

```python
plt.figure(figsize=(24, 24))
messages_as_list = list(countn.items())
messages_as_list.sort(key=lambda x: x[1])
messages = [x[0] for x in messages_as_list]
message_probs = [x[1] for x in messages_as_list]
def cfn(string):
    if string[0] == "A":
        return "r"
    if string[0] == "C":
        return "b"
    if string[0] == "G":
        return "g"
    if string[0] == "T":
        return "orange"
colour_list = [cfn(x[0]) for x in messages_as_list]
plt.bar(messages, message_probs, color=colour_list)
```

```
<BarContainer object of 64 artists>
```

![](/assets/img/posts/genomics-compression/img_000.png)

```python
Cs = {k[1:]:v for k,v in countn.items() if k[0] == "C"}
```

```python
c = compute_huffman_code(Cs)
```

```python
expected_compression(Cs, c)
```

```
0.9305353241077934
```

```python
messages_as_list[-10:]
```

```
[('ATG', 0.008093374803518277),
 ('CTT', 0.008227149593659075),
 ('AAT', 0.00852814287147587),
 ('ATT', 0.008639621863259868),
 ('ACA', 0.009018650435325463),
 ('TTG', 0.009096685729574262),
 ('TGT', 0.009553749595888655),
 ('TTA', 0.009799003377813451),
 ('AAA', 0.010077700857273447),
 ('TTT', 0.01124823027100543)]
```

```python
sum([f*np.log2(f) for f in countn.values()])
```

```
-2.4616766760021025
```

```python
len(genome)
```

```
29901
```

```python
2 ** 16
```

```
65536
```

```python
"".join(["1" if x == "A" or x == "T" else "0" for x in genome[2::3]])
```

```
'0111111001100110011111010011010101001100101111111011100010010000010100000000011011010010111011001111011110101111011110010101111101001111100001111110110111101111100100000101111111011101110000101011101101101010111101101100001010011101110111001011111110101100010011101110001001111110001010110111110000100001011111110100110001111110010100110111100111110111101101001111011011101100111111101100100110100011011101001110110010001001111000110001110110000001101101111100001101100110101111100110110100001010001101100111001010000011001100110100101111111111111111111011111111011100100000011101101111011111100011110101011000110111011001101001000110011000110011010111100101110101101011101110011001111110110001111001010111001111110111011111110111101001111110000011100111000111110110111111111010010111000111011101011010101101011001100111011001111111010100111011111100111011100010110011000101101111111101110010011110110101100000110101101111101101110111110111111110001011100111110011010111011010111001011111001001111110011110011100110011111101011111100011110011111010111000000110111111101111011010111001111000110111110111111001110111101001111011111110111110111100111100111111000100011100110111101111001001110000110011101101111001111011111110011111111111001100011001011010101101001111011111111111001111101111111101101111101101010011101111111100111100011101110111111111101110100011011110111110011101111101100111001100000111010101100111100100101101011101011110100111100110111111100100110111010110011101011010110011011101111101111000111100100100111011111101101010110101111100011001110001010001010011011000010011111101010001110010010011011111001101110010001111011101111101101011001111001111111011111010101110001110011011101101101011110111010110111110010011001100111011011011101001100111011000110111111111000111011000001001100111010110101101101010111110111001011111010001110011011011110010111111011100000110011111110011110000011111100100001100111001111100110110110011010011100101111111010001101011110110011101111111111011011011110110101001111111011111011111100111000011110110111011101111110001110011111011011110011001101000100100010110010111110110101111001111010111111001111111011100111011111001101110111010111001111001011101110011011010010100110100101011010111111000011100011010011101110111110010000100110010001011011010110110011111001101111111011110101001110000101110110100100010101110011010010000100010100110110100110111010011011001011010110111100111110100111111011011110100110111111110010011011111001111010111111001000011011010000110001110100011110100101011110101101010000011011100110111100110011001111010111001111111001101101010111111110011010010111111101010110001000111011101011111101101101001101111101110100011101111101100010110111011111001100001011101110111110111011011110010011111011111110001100011000011101101011101101111110101110111000011111011100000011111100110110011111011111110111111001111100111101101100111011011001001100010010111011100101000010111000110011001101110010001100010111111001100101101000111110110000011001001111000101010110111100101101001001111100111101011100101100110110010001001001010000001111111001001100110111101110011101001110001100011011100101111010001011011101101111101011010011011001101111110111011101101110111100110101010111010011110110111100111101010011100100111111111110011110101110110111111110001100010100001101011110100011111001001000111001011010001110011110000001101011111100011100011111011111110101111111001111011010111011111110010100111110110010101100110000011100100110110011100000101111110101011111110001100011101110011101001000010010111100110011101001110100011111110111111010111111100100100101111000111111101100011000111111001111010001011001100110011011101100111111001001111111101101010110100101111111101101111001001011111110000110110011111001001111101110001111111000011110000100111110111111101011101010011101001100110011110001111011100111100101101111101101100011011011101101010111111001110111010110011011011111111010010011100110110111000111101111101100011001011111111101100101111101101110110011111101111110001101001100100100100011011101010101111111110111010111010011011111011010111110001110011000110111011011111011111110010010111101000011111101110111001000101000101111111010111110110111001100011100100100111111110010101100000001000011101011100100011101101111110001010100001101110000110100100111111111011111001110010001011001001100100110100101100101111100001010101111001000010101001011111010000001100011110101010111011111000001101010111010010010101000011101011100101011101011110111000101111010011000111111111011111100110011011111011101010100111111111101111111100101110100111111111110101000111011111110111111010111111101100011111011110100011111011011111011001111111101111110110011011011001111111111111010111000011110111010110101001011100010011010111110101001111010101010111011110110011111111011111111111111100010111111011011011111011101110110011111111110100111111101111110101110100101101010101111111100011011111001100111111101101111111111100111011011110100000101111111110101111111011011111011111100111110110101110111001110101110011011111011100111111111101011100001111111110101010111111100100111001111101110110010101111101111011000101111111110111101111111110111100011111111110110101001110111010111111010101010110111010010101110101011111110101001011111101110111110101011111111011110111011110011011111010001111101111111011000111111011111110011101100110110111011100100111011110110101101101001011010110111101101111111011110111101001011111110011101101111110110111011100111111110111101111111111111111011110111111100111110111001111001111100111001110111111111001011111101111111110111011111111011111100011110111111011111011111111001111101111111011001111101011010110110111111011010111001111110111110110001110101110110111111001111011111111111111101111010111110101111110100111110111110011110110101111001001001111111010110011111101101110111110000111011111110101101111011111011110110110110011111110011100111011101101110111111101110101011111111110011101010110111101111011111101111011010111011000111111111010111111111101111101010111101110011011011111110110110000111001001110111111010010001111111110100100011111111101111011111110111111111111111110111111011111100111001111011011011101101111010101101011010011001101111000111111101010111011010111111100110101111101111011001101110111111111110010111000011011001111111111001101110110011111111010111001101111011111111000111011101111111101110111010111101101010111111011111011011010011111010111111001111111111111111101010111011111101111111101101111011111011111100101011100001101000101111110000111110111101111110101111011111101101101111111110111111111111101010001111100110110100111110000011111111111111101010011110111101011111111110111101111111111111111111011111110111110111001110111110111111011011111111001101110111101101101111010011011111111011111101111111011111111111001111010111011111010111111111111111101111111010101101111110101110111110111111100101110111010110111010111111111111010010111110111101111110110111111111111111111111000101001011111010111111011111111111101011110001011111111011011010110111101111100110111110111110001001001011110101111111111111011011111100111011001111100101111001110111011110111111011011111111111111001111111111001001111111101100101110000110001010100011101111000111001111101101100110111000100101110110111011100011011100011000110101011111100111111011110110110111111110011011011000110011110101111110110111110111111110111110110011110110101001101111010111001101101100110001000000000001110111000111111110010101100110101010011010111011100110110010110101101100101111000100110010101010101101111000100110101000111110101110101110011101100010011011111101110001100101111011001111110110101110110110011110000001011011011011010110010101101011110111110000100011001111110111111010000110101111101111001101001010101011111100001001011000010011101111111001101011011100000110000111100000110011111011011010001000110101000000010010110101010011010101101010011010100111010101001100111001001001111110010011100100101111110111101111111000111100111011101001001001111111111010100111110101011000111001111010110011011110110001100010000010000011101011101011010101111111111101111001011110100000010111111111010110111110011001001111110011111011111011000110110110111100011000011000110101101010111001011110101000101111110110011111000001011010110010111010010110101111011100110110010111101111011101101110111111111111000111101100110011111111101111011111011111110111111100011010110011011110111001000000110000000001111110101110111110101101010100111111001110011111111011101011010101011101111111001010100101011100011011000000111101010011101101101111100000110111110010100101010111110011100111100111101111111011111011111111000111111101111101111010011010000111011011111100000111110111101101001101111110111111000110010111110011001010101101111011111100100111100110110100001110011111110101111101111111100100111101010111101001101110000110000110010101011110001010111111111111101011001101100000111111100101010100011101111011101001011111100111001000001101100001000100010000001000000010110001011001101011111001000000101001101110111111001111011010001011001101010111101111100111101011100100111111011101111111101100111000111100101101110110010111111111111011110001111111110111010101111111100110010110111111000110111110111111101101111001011011100111011111101001001110111111000000101100111111001101111000100011101110000100000101011111111000111001101100000111010110101110111011111000110100001111001101000000101111110110110011101000101000010000111010000001100010101100001001011011111100010101101000111101100000010001011111000011111000010010100111011010010011001111000100110011111010001010110100000010000000000100010000000000000100100100101111101111101100101111010101100010011001100001011101010000011010110111110100111100110110000001101001011100000010100011111110111111111111110110100010111111101101010101111101011000111110111110100010010101011001101111101010110111001100111011111111101101101111001100001000000100011001100001111010111111110001110110101111111110'
```

```python
genomepk = np.array([1 if x == "T" or x == "A" else 0 for x in genome])
#genomepk = np.array([1 if (x % 3) == 0 else 0 for x in range(len(genome))])
print(len(genomepk), len(genome))
```

```
29901 29901
```

```python
plt.ylim(0, 1000)
#plt.xlim(0, 30000)
plt.plot(np.abs(np.fft.fft(genomepk)), color="r")
```

```
[<matplotlib.lines.Line2D at 0x7f764406f880>]
```

![](/assets/img/posts/genomics-compression/img_001.png)

```python
np.mean(genomepk)
```

```
0.6201799270927394
```

```python
styphi = """tctttctcaacccacatggcggtcggcaggatcagatcagcagacagcgcgctcaccgtc
gggtaaggatcggagacaatgataaagttacgcggatcgcgccagcccggcatccgatct
tcattgatgttcggcccggcctgcatattgttattacacattacccagtagacgttcagc
ttgccgtctttcaacgcgcgatcctgcgccaccgcatgtaaacccacttttgccgggata
gtgccagcggggatctgccagtgtttttcgcagatatcacggtgtttttcgttcgtcacg
accatgtctgcgggcagacggtgtgagaaggttcccacttcacgcgccgtaccgcaggcg
gaaggctggccggtcagcgagaaaggaccgcagccaggctgggagatttttccggtcagc
agatggaggttgtaaaccaggttattcgcccacacgccgcgggtatgctggttaaaaccc
atcgtccagtaagagatcacgcgcttattcggatcggcgtagagctgtgccaactgttcc
agttgatctttcggcacgccggtcatttcagcagtcttgtccaacgtatattccgccacg
aaggctttatactcgtcgaagctcatcggctcggaagcgtcggagcccggattcttcgcc
gctttttccagcgggtgcgtcgggcgtaagccgtagccgatatccgtcgcccctttacgc
agattcacatgctttgtgaagaaatcctgatttaccgcgttgttctgaataatgtaattc
gcgatatagttaaggatcaccagatcgctttgcggggtaaagacaataccgttgtccgcc
agctcaaagctacggtgctggaaggtggagaggacagcaactttcacattcgggtcggac
aaacggcggttagtgatgcgcgaccataaaatcgggtgcatctccgccatgttggacccc
cacagcacaaacgcatcggcctgctcaatatcgtcgtagcagcccatcggttcatccatg
ccaaaggtgcgcataaagcccaccaccgccgaggccatgcagtgacgcgcgttcgggtcg
atgttgttagagcggaaaccagccttgaacagtttcgcggcggcatagccttcccagatg
gtccattgacccgatccaaacatgccgatcgcttctggtcctttctctttcagggcggtt
ttaaacttctcttccatcacatcgaaggcctgttcccagctcaccggcgtaaactcgccg
tctttgtgatagctgccgtctttcatgcgcagcatcggctgcgtcagacgatctttaccg
tacatgattttgggcaggaagtagcctttaatgcagttcagaccacggttgaccggcgcg
tcggggtcgccctggcaggcgaccacacggccctgctgcgttcccaccaacacaccgcaa
cccgttccgcaaaaacggcacggcgctttatcccatttgatagcttcctgctgcccgaca
acggcgcgggcgacgcccggcacgctcagaccggcagccgccgcagcggccgcaacggcg
ttagctttcataaagctacgacgactgagtttcatggtgtttcctcaccttgctcatcct
gctggtgataaaccagcgacaccgccagcacgccctcgacattgcgtactgactcaattg
tttgcatcagcgtttcactctggtctgcttccgccaccacgatcagttgcccgctttcaa
cgtcgcttaacgcgacttcgcaacccggcaacgtgttcaactgtgtgccaatggcggcga
tgttctgacttttggcctgcacgaccaggctacagacctgccagttagtgcgcatggtgg
ttctccgctttgatggctgacacgggacagatagccacacacgccccgcatccgttacag
gcctgcgagtcaagctgcggctggtaaataccggataacgtgggacgaaaggtaatggcc
ataggttcacaactgtccaggcaacgatggcattcaaccgactgcctggcgaggcagttt
tccgtgagtgtaaaaatcagatcccaggccctggtgcggcgcggaagaaagagagattcg
ggacaggcctgcgcacaggcataacaaaagctgcactcgccccgtttgaaatttacgctc
ggatatccccccatccctcgctgcaggatgtcggcctcacacgcctggatgcaggcgtcg
caacgcagacaatgtgcgagaaaataggtcgtttctctggcccacggcggaagaatccca
ttgctggcgttgcgccaactgccggtcaacatgcttcgacgggataaatcaaccatgata
tcgcccttccataacgacacgcttccatagggagtgaatgccaataaaaaccgtacaatt
tatgagtagttatttttgtaaataagatatttcaggatgtgtaagagatgcataccccga
tagaggtaaatgctgttgccggatcaaaagagtgccgggtaaagacccgtaaacgtgctt
tttctcacatttcaatgagttatatagatatttatataacggaaatcactaatagctgat
aatttcatttacattatcaatatcagaatattccactatataaaaagacgttattttatt""".replace("\n", "").upper()
```

```python
styphipk = np.array([1 if x == "T" or x == "A" else 0 for x in styphi])
#genomepk = np.array([1 if (x % 3) == 0 else 0 for x in range(len(genome))])
print(len(styphipk), len(styphi))
```

```
2640 2640
```

```python
plt.ylim(0, 100)
plt.xlim(-10, 1000)
plt.plot(np.abs(np.fft.fft(styphipk)), color="r")
```

```
[<matplotlib.lines.Line2D at 0x7f852de6c520>]
```

![](/assets/img/posts/genomics-compression/img_002.png)

```python
genome_data = np.array([helpers.cvt_numeric(x) for x in genome]).reshape(-1, 1)
genome_data_triplets = np.array([to_triplets(genome, i) for i in range(0, len(genome), 3)]).reshape(-1, 1)

print(countn)
```

```
{'AAA': 0.010077700857273447, 'AAG': 0.006454633624293502, 'AAC': 0.006855957994715896, 'AAT': 0.00852814287147587, 'AGA': 0.006744479002931897, 'AGG': 0.0036565109305151445, 'AGC': 0.003355517652698349, 'AGT': 0.005674280681805513, 'ACA': 0.009018650435325463, 'ACG': 0.0018282554652575723, 'ACC': 0.004180462191899936, 'ACT': 0.007513684046241486, 'ATA': 0.00523951261384792, 'ATG': 0.008093374803518277, 'ATC': 0.0037902857206559425, 'ATT': 0.008639621863259868, 'GAA': 0.005975273959622309, 'GAG': 0.00331092605598475, 'GAC': 0.0037902857206559425, 'GAT': 0.0049050756384959255, 'GGA': 0.0031437075683087524, 'GGG': 0.0014938184899055773, 'GGC': 0.0024859815167831622, 'GGT': 0.005049998327815123, 'GCA': 0.004147018494364737, 'GCG': 0.000981015127699185, 'GCC': 0.0020846571463607683, 'GCT': 0.005819203371124712, 'GTA': 0.005228364714669521, 'GTG': 0.0061647882456551065, 'GTC': 0.0029987848789895543, 'GTT': 0.007792381525701482, 'CAA': 0.00783697312241508, 'CAG': 0.004882779840139126, 'CAC': 0.005116885722885522, 'CAT': 0.005395583202345518, 'CGA': 0.001059050421947984, 'CGG': 0.0008472403375583871, 'CGC': 0.0010813462203047835, 'CGT': 0.001906290759506371, 'CCA': 0.00394635630915354, 'CCG': 0.0008249445392015874, 'CCC': 0.0012931563046943804, 'CCT': 0.003823729418191142, 'CTA': 0.006253971439082305, 'CTG': 0.005518210093307916, 'CTC': 0.0032105949633791514, 'CTT': 0.008227149593659075, 'TAA': 0.008026487408447879, 'TAG': 0.004782448747533527, 'TAC': 0.006777922700467097, 'TAT': 0.0069339932889646945, 'TGA': 0.007034324381570293, 'TGG': 0.006175936144833506, 'TGC': 0.0060979008505847076, 'TGT': 0.009553749595888655, 'TCA': 0.006120196648941507, 'TCG': 0.0012597126071591809, 'TCC': 0.0023299109282855644, 'TCT': 0.006053309253871108, 'TTA': 0.009799003377813451, 'TTG': 0.009096685729574262, 'TTC': 0.005763463875232713, 'TTT': 0.01124823027100543}
```

```python
model = hmm.MultinomialHMM(2, params="", init_params="", tol=0.005, n_iter=500)
model.startprob_ = np.array([0.5, 0.5])
model.transmat_ = np.array([[0.99, 0.01], [0.2, 0.8]])
model.emissionprob_ = np.array([[0.33, 0.33, 0.17, 0.17], [0.25, 0.25, 0.25, 0.25]])
```

```python
model.fit(genome_data)
```

```
MultinomialHMM(init_params='', n_components=2, n_iter=500, params='',
               random_state=RandomState(MT19937) at 0x7F5E6409B540, tol=0.005)
```

```python
print("starts", model.startprob_, "\n transitions", model.transmat_, "\n emissions", model.emissionprob_)
```

```
starts [0.5 0.5] 
 transitions [[0.99 0.01]
 [0.2  0.8 ]] 
 emissions [[0.33 0.33 0.17 0.17]
 [0.25 0.25 0.25 0.25]]
```

```python
x = model.decode(genome_data, algorithm="map")
```

```python
#plt.xlim(1500, 1600)
plt.plot(x[1])
print(sum(x[1]))
```

```
0
```

![](/assets/img/posts/genomics-compression/img_003.png)

```python
#starts [4.17517482e-09 9.99999996e-01] 
# transitions [[0.99 0.01]
# [0.2  0.8 ]] 
# emissions [[0.31285016 0.30931305 0.18812055 0.18971624]
# [0.03992806 0.54328543 0.34575766 0.07102885]]

```

```python
model2 = hmm.MultinomialHMM(2, params="ste", init_params="", tol=0.005, n_iter=100)
model2.startprob_ = np.array([0.5, 0.5])
model2.transmat_ = np.array([[0.99, 0.01], [0.2, 0.8]])
model2.emissionprob_ = np.array([[1.0/64.0 for i in range(64)], [1.0/64.0 for i in range(64)]])
```

```python
model2.fit(genome_data_triplets)
print("starts", model2.startprob_, "\n transitions", model2.transmat_)
plt.plot(model2.emissionprob_[0,:])
plt.plot(model2.emissionprob_[1,:])
```

```
starts [2.16507292e-35 1.00000000e+00] 
 transitions [[9.99012474e-01 9.87526404e-04]
 [5.17335396e-04 9.99482665e-01]]
```

```
[<matplotlib.lines.Line2D at 0x7f5e11fe47f0>]
```

![](/assets/img/posts/genomics-compression/img_004.png)

```python
y = model2.decode(genome_data_triplets, algorithm="viterbi")
plt.plot(y[1])
print(sum(y[1]))
print(len(y[1]) - sum(y[1]))
print(len(y[1]))
```

```
6726
3241
9967
```

![](/assets/img/posts/genomics-compression/img_005.png)

```python
model3 = hmm.MultinomialHMM(3, params="ste", init_params="", tol=0.005, n_iter=250)
model3.startprob_ = np.array([0.33, 0.33, 0.34])
model3.transmat_ = np.array([[0.98, 0.01, 0.01], [0.1, 0.8, 0.1], [0.02, 0.01, 0.97]])
model3.emissionprob_ = np.array([[1.0/64.0 for i in range(64)], [1.0/64.0 for i in range(64)], [1.0/64.0 for i in range(64)]])
model3.fit(genome_data_triplets)
print("starts", model3.startprob_, "\n transitions", model3.transmat_)
plt.plot(model3.emissionprob_[0,:])
plt.plot(model3.emissionprob_[1,:])
plt.plot(model3.emissionprob_[2,:])
```

```
starts [1.01664703e-168 3.62534650e-057 1.00000000e+000] 
 transitions [[9.98315139e-01 1.49922566e-03 1.85635507e-04]
 [5.69021643e-03 9.86094530e-01 8.21525340e-03]
 [2.42350335e-04 8.61662711e-04 9.98895987e-01]]
```

```
[<matplotlib.lines.Line2D at 0x7f5e11f24790>]
```

![](/assets/img/posts/genomics-compression/img_006.png)

```python
yy = model3.decode(genome_data_triplets, algorithm="viterbi")
plt.plot(yy[1])
print(sum(yy[1]))
print(len(yy[1]) - sum(yy[1]))
print(len(yy[1]))
```

```
12915
-2948
9967
```

![](/assets/img/posts/genomics-compression/img_007.png)

```python
i =0
model2.decode(genome_data_triplets[4500:4600-i], algorithm="viterbi")
```

```
(-387.69087812147626,
 array([1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]))
```

```python
plt.xlim(0, 1)
plt.scatter(np.linspace(0, 1, len(genome_data_triplets)),genome_data_triplets)
```

```
<matplotlib.collections.PathCollection at 0x7f7643f2c190>
```

![](/assets/img/posts/genomics-compression/img_008.png)

```python
def cvt_numeric(x):
    
    d = {
        'A': 0,
        'T': 1, 
        'G': 2,
        'C': 3
    }
    
    return d[x]
    
def to_triplets(g, i):
    return 16*cvt_numeric(g[i]) + 4*cvt_numeric(g[i+1]) + cvt_numeric(g[i+2])

def cvt_symbolic(y):
    
    d = {
        0: 'A',
        1: 'T',
        2: 'G',
        3: 'C'
    }
    
    return d[y]

def from_triplets(n):
    
    c1 = int(n/16)
    c2 = int((n - 16*c1)/4)
    c3 = n % 4
    
    return (c1, c2, c3)

def encode_hmm(model, **kwargs):
    pass
```

```python
plt.ylim(0, 10)
ratios = model2.emissionprob_[0,:]/(model2.emissionprob_[1,:] + 0.001)
plt.plot(ratios)
```

```
[<matplotlib.lines.Line2D at 0x7f7642187880>]
```

![](/assets/img/posts/genomics-compression/img_009.png)

```python
print([
    reduce(lambda a, x: a + cvt_symbolic(x), from_triplets(y), "") for y in [i  for i, x in enumerate(ratios) if x > 1.25]
])
```

```
['AAA', 'AAT', 'AAG', 'ATA', 'ATG', 'ACA', 'ACT', 'TAT', 'TTA', 'GAA', 'GAT', 'GAG', 'GAC', 'GTA', 'GTT', 'GTC', 'GGT', 'GCA', 'GCT', 'GCC', 'CTT', 'CGT', 'CCA', 'CCT']
```

```python
print([
    reduce(lambda a, x: a + cvt_symbolic(x), from_triplets(y), "") for y in [i  for i, x in enumerate(ratios) if x < 0.8]
])
```

```
['AAC', 'ATC', 'AGA', 'AGT', 'AGG', 'AGC', 'ACG', 'ACC', 'TAA', 'TAG', 'TAC', 'TTG', 'TTC', 'TGA', 'TGT', 'TGG', 'TGC', 'TCG', 'TCC', 'GGG', 'GCG', 'CAC', 'CTG', 'CGA', 'CGG', 'CCG', 'CCC']
```

```python
print([
    reduce(lambda a, x: a + cvt_symbolic(x), from_triplets(y), "") for y in [i  for i, x in enumerate(ratios) if x < 1.25 and x > 0.8]
])
```

```
['ATT', 'TTT', 'TCA', 'TCT', 'GTG', 'GGA', 'GGC', 'CAA', 'CAT', 'CAG', 'CTA', 'CTC', 'CGC']
```

```python
codon_dict1 = {
    reduce(lambda a, x: a + cvt_symbolic(x), from_triplets(y), ""): model2.emissionprob_[1,y] for y in range(64)
}
c1 = compute_huffman_code(codon_dict1)
e1 = expected_compression(codon_dict1, c1)

codon_dict0 = {
    reduce(lambda a, x: a + cvt_symbolic(x), from_triplets(y), ""): model2.emissionprob_[0,y] for y in range(64)
}
c0 = compute_huffman_code(codon_dict0)
e0 = expected_compression(codon_dict0, c0)

print("state1:, ", 6726)
print("state0:, ", 3241)
print("total length:, ", 9967)

(6726.0/9967.0) * e1 + (3241.0/9967.0) * e0
```

```
state1:,  6726
state0:,  3241
total length:,  9967
```

```
0.94627555912529
```

```python
def encode_using_hmm(genome, model, N=3):
    
    codon_dicts = []
    for i in range(len(model.startprob_)):
        cdict = {
        reduce(lambda a, x: a + cvt_symbolic(x), from_triplets(y), ""): 
            model2.emissionprob_[1,y] for y in range(64)
        }
        codon_dicts.append(compute_huffman_code(cdict))
    
    result = BitStream()
    genome_data_triplets = np.array([to_triplets(genome, i) for i in range(0, len(genome), N)]).reshape(-1, 1)
    _, states = model.decode(genome_data_triplets)
    
    current_state = int(states[0])
    states_compressed = ""
    counter = 1
    for i in range(len(genome_data_triplets)):
        result.append(codon_dicts[current_state][genome[N*i: N*(i+1)]])
        if states[i] == current_state:
            counter +=1
        else:
            states_compressed = states_compressed + "s" + str(current_state) + "x" + str(counter)
            current_state = int(states[i])
            counter = 1
    
    return (result, states_compressed)

```

```python
encode_using_hmm(genome, model2)
```

```
(BitStream('0xaf40bda5bf51a0f830eed262df42d7db21736d6c7a7bda384ee3a5ee55c35b0e93a778767f3c8628a5ff3695ac12b1e3b8bbfa5a27f38b4ec3178ad8f6f3a76f3f87234fb29934f7d4b639c70c279b3862d96f6c4df4a71e5ebc9795d28367928a6f7310a05e615a9096bccaefe1f82e379d969b00116f9e7e91972155...') # length=58410,
 's1x4494s0x2690s1x1273s0x366s1x246s0x185')
```

```python
cpg3 = hmm.MultinomialHMM(4, params="te", init_params="", tol=0.05, n_iter=100)
cpg3.startprob_ = np.array([(float(i)/6.0) for i in range(4)])
cpg3.transmat_ = (float(i)/6.0)*np.ones((4, 4))
cpg3.emissionprob_ = (1.0/4.0)*np.ones((4, 4))
```

```python
cpg3.fit(genome_data)
print("starts", cpg3.startprob_, "\n transitions", cpg3.transmat_)
```

```python
z = cpg3.decode(genome_data, algorithm="viterbi")
plt.xlim(0, 1000)
plt.plot(z[1])

```

```python
cpg3.emissionprob_
```

```
array([[0.25, 0.25, 0.25, 0.25],
       [0.25, 0.25, 0.25, 0.25],
       [0.25, 0.25, 0.25, 0.25],
       [0.25, 0.25, 0.25, 0.25]])
```

```python
genome_data_triplets.T
```

```
array([[27, 20, 24, ..., 20, 36, 38]])
```

```python
plt.plot(model2.sample(30000)[1])
```

```
[<matplotlib.lines.Line2D at 0x7f7641a26910>]
```

![](/assets/img/posts/genomics-compression/img_010.png)

```python
58410
```

```
58410
```

```python
58410/(len(genome)*2)
```

```
0.9767231865155012
```

```python
genome[13450:13500]
# TTTTTAAA is a 'slippery sequence' and this results in a programmable -1 ribosomal frameshift
# this is why there is a frame shift at this position in ORF1ab. 
# The in-frame stop codon TAA can be programmatically skipped and the gene continues in a -1 shifted frame.
```

```
'GATGCACAATCGTTTTTAAACGGGTTTGCGGTGTAAGTGCAGCCCGTCTT'
```

```python
k = 9
buffer = genome[0:k]
kmers = {}
for x in genome[k:]:
    buffer = buffer[1:] + x
    if buffer in kmers:
        kmers[buffer] = kmers[buffer] + 1
    else:
        kmers[buffer] = 1
```

```python
len(kmers)
```

```
26355
```

```python
common = {k: v for  k, v in kmers.items() if kmers[k] > 3}
print(len(common))
```

```
59
```

```python
common1 = {k:v for k,v in common.items() if (sum([1 if x == "A" or x == "T" else 0 for x in k]) > 5)}
common2 = {k:v for k,v in common.items() if (sum([1 if x == "A" or x == "T" else 0 for x in k]) <= 5)}
print(len(common1), len(common2))
print(common2)
```

```
41 18
{'CACCTTTTG': 5, 'TGCTGTTGT': 4, 'GCTGTTGTT': 4, 'CTTTTGGTG': 4, 'GAAGAAGCT': 4, 'TGGACAACA': 4, 'GGACAACAG': 4, 'GATGGTGTT': 5, 'ATGGTGTTG': 5, 'TTGCTGCTA': 4, 'TTGATGGTG': 4, 'CACAGACTT': 4, 'TGGTAATGC': 4, 'CTGTTGCTA': 4, 'GTTGTGATG': 4, 'TGTTGACAC': 4, 'GTTGATGGT': 4, 'TGATGGTGT': 4}
```

```python
def is_a_kmer(kmer):
    return int(kmer in common1) -2*int(kmer in common2)

def contains_a_kmer(index):
    return any([int(genome[index - i:index - i + k] in common) for i in range(k)])

barcode = [is_a_kmer(x) for x in [genome[i:i+k] for i in range(0, len(genome) - k)]]
#barcode2 = [contains_a_kmer(x) for x in range(k, len(genome) - k)]

plt.figure(figsize= (20, 10))
plt.title("HMM States of Sars-CoV-2 Compressed Genome")
plt.xlabel("Nucleotide position (bp)")
plt.ylabel("HMM state")
#plt.legend(["hmm state", "orfs"])
#plt.plot(barcode)
plt.plot(np.linspace(1, len(genome), len(y[1])), y[1], label="state")

i = 1
#plt.xlim(13450, 13500)
plt.vlines((266, 13483,21555, 25392, 26220, 26472, 26523, 26523, 27387, 28274, 29533), ymin=-0.1, ymax=1.1, color="black", label="orfs")
plt.legend()
#print(sum(barcode))
```

```
<matplotlib.legend.Legend at 0x7f5e11cae400>
```

![](/assets/img/posts/genomics-compression/img_011.png)

```python
9 * 2
```

```
18
```

```python
9 * 59 * 4
```

```
2124
```

```python
1689/30000
```

```
0.0563
```

```python
"start codon - ATG"
"stop codons - TAG, TAA, TGA"
"orfs - "
"ord1a 266-13483"
"orf1ab 266-21555"
"S - 25392-26220" 
```

```python
align_distance('TTGCTGCTA', 'TGCTGCTAA')
```

```
(6, 'DRMMMMMMIR')
```

```python
k = 12
buffer = genome[0:k]
kmers = {}
for x in genome[k:]:
    buffer = buffer[1:] + x
    if buffer in kmers:
        kmers[buffer] = kmers[buffer] + 1
    else:
        kmers[buffer] = 1

common = {k: v for  k, v in kmers.items() if kmers[k] > 1}
#ccommon = {k: v for k,v in kmers.items() if any(align_distance(k, c)[0] < 6 for c in common)}
print(len(common))
#print(len(ccommon))
```

```
110
```

```python
#common = ccommon
```

```python
T = len(common)
dists = np.zeros((T,T))
common_list = list(common)
for i in range(T):
    if i % 100 == 0:
        print(i)
    for j in range(T):
        dists[i,j] = float(align_distance(common_list[i], common_list[j], sub_cost=sub_matrix_2)[0])
```

```
0
100
```

```python
dists
```

```
array([[ 0.,  6., 12., ..., 12., 12., 10.],
       [ 6.,  0.,  6., ..., 11., 12.,  9.],
       [12.,  6.,  0., ..., 12., 11.,  8.],
       ...,
       [12., 11., 12., ...,  0.,  6., 10.],
       [12., 12., 11., ...,  6.,  0., 12.],
       [10.,  9.,  8., ..., 10., 12.,  0.]])
```

```python
mds = manifold.MDS(n_components=2, max_iter=3000, eps=1e-9, random_state=55,
                   dissimilarity="precomputed", n_jobs=1)
pos = mds.fit(dists).embedding_

nmds = manifold.MDS(n_components=2, metric=False, max_iter=3000, eps=1e-12,
                    dissimilarity="precomputed", random_state=55, n_jobs=1,
                    n_init=1)
npos = nmds.fit_transform(dists, init=pos)
```

```python
fig = plt.figure(1, figsize=(15, 10))
ax = plt.axes([0., 0., 1., 1.])

s = 100
plt.scatter(pos[:, 0], pos[:, 1], color='turquoise', s=s, lw=0, label='MDS')
#plt.scatter(npos[:, 0], npos[:, 1], color='darkorange', s=s, lw=0, label='NMDS')
plt.legend(scatterpoints=1, loc='best', shadow=False)

for i, txt in enumerate(common_list):
    ax.annotate(txt + "," + str(common[txt]), (pos[i,0], pos[i,1]))
```

![](/assets/img/posts/genomics-compression/img_012.png)

```python
512 == 2 ** 9
```

```
True
```

```python
sum(contains_a_kmer(x) for x in range(k, len(genome) - k))
```

```
1505
```

```python
11*2 - 9
```

```
13
```

```python
1505 * (2 - (7/24))
```

```
2571.0416666666665
```

```python
2600/60000
```

```
0.043333333333333335
```
