---
layout: post
title: "Systems Biology: Lecture 6"
date: 2019-02-12 00:00:00 +0000
description: "MIT 8.591J Systems Biology lecture notes, part 6."
tags: ["biology", "systems-biology"]
categories: []
---

# Systems Biology Lecture 6

## Feed-forward Loop Network Motif

### Topics

- Feed-forward loop is a network motif
- Sign sensitive delay element (coherent type 1)
- Pulse generator, speed-up (incoherent type 1)
- Temporal programs

### E. Coli Transcription Network

- $N$ nodes ~ 400 genes
- $E$ edges (directed) ~ 500 interactions
- Are there patterns that occur more regularly than you expect by chance?

We have already seen that negative autoregulation appears more regularly than you would expect by chance. 
The paper talks about the concept of sparseness - there are $N^2$ possible directed edges. Let $p = \frac{E}{N^2} \ll 1$ be the probability of choosing a pair of nodes that has an edge between them. By sparseness, we just mean the observation that $p \ll 1$. Note that on average, we might expect each node to have about 1 incoming and 1 outgoing edge. However, we know from the previous lecture that some genes will have many more outgoing edges. Also note that most nodes do not code for transcription factors - and so have no outgoing edges. 


We will try to characterise subgraphs $G$ of our graph. In particular, we will keep track of edges and nodes in the subgraph - denote these by $n$ and $e$. In particular, let's look at the feed-forward loop motif:

$$ X \rightarrow Y \rightarrow Z, X \rightarrow Z $$


N.B. In this context, our arrows don't mean upregulation - it is just any kind of regulation (both $\rightarrow$ and $\dashv$). 


$$ \langle N_G \rangle = \frac{1}{a}N^np^g $$

This equation is the expected number of the subgraph $G$ that we should expect to see within the original graph. The factor $a$ is a symmetry factor, represented by how many ways there are to rearrange the nodes in the subgraph and get the same subgraph (automorphisms). For the repressilator it would be 3; here it is 1 as there are no symmetries of the FFL. 

Define $\lambda = E/N$. We can then rewrite the above equation:

$$ \langle N_G \rangle = \frac{1}{a}N^{n-g}\lambda^g $$. 

If $\lambda \approx 1$ then we expect to get $ \langle N_G \rangle \approx 1$ in cases where $g = n$ (like the FFL). 

So we can ask; how many FFLs were observed in E. Coli? The answer is 42 - and the expected number is 1.7 $\pm$ 1.3. This is obviously much more than would appear by chance. Last time we talked about how the ER network is probably not a good null model, and instead we should use the degree-preserving network, which preserves the degree distribution of the whole graph. Recall the simple swapping algorithm for doing this. If we do the same analysis on a degree-preserving network, we get an expected number of FFL motifs as 7 $\pm$ 5. This is much higher than the ER network, but still much smaller than 42. 



N.B. What experiment is done to produce these transcription networks? There are a lot of methods - using knockout strains, RNA-seq, and other ways to look at the binding affinity of each TF at each promoter site (proteonomics). 

### Feed-forward Loops

#### Coherent Type 1

This kind of feed-forward loop is the most common kind. 
Now $\rightarrow$ really does mean activating. 

- $X \rightarrow Y \rightarrow Z \text{ and } X \rightarrow Z $
- the and is a logical and - activating $Z$ requires input from both $X$ and $Y$. 
- $X$ and $Y$ are also activated by some exogenous signals $S_X$ and $S_Y$. 
- this circuit causes a sign-sensitive delay

Suppose:

- $S_Y$ is present
- $S_X$ switches from off to on

**Draw a graph!**

Then $Z$ will be activated after a small delay by $S_X$. However, when $S_X$ switches back off, there is no delay, and $Z$ is switched off immediately. 
If the and gate was changed to an or gate, then there wouldn't be an on-delay, but there would be an off-delay. 


Now suppose:

- $S_X$ is present
- $S_Y$ switches from on to off

In this case, there isn't any kind of delay to $Z$; this is just equivalent to $Y$ regulating $Z$. 

#### Incoherent Type 1

- $X \rightarrow Y \dashv Z \text{ and } X \rightarrow Z$

We will use the boolean approximation:

| X* | Y* | expression of Z |
|----|----|-----------------|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

**Draw a graph!**

What we end up with is a sort of pulse of $Z$ where expression starts off high but is then quickly repressed by $Y$. We can also think of this as saying that the on-time is shortened. (N.B. We often define $t_{on}$ the on-time, as the time taken to get half of the long-term equilibrium expression concentration, and compare this just to simple repression.)


We can now make a table of a few strategies we have seen to decrease the on and off times:

| Method | $t_{on}$ | $t_{off}$ |
|--------|----------|-----------|
|Increase degredation rate | dec. | dec. |
| Negative autoregulation | dec. | nothing |
| Incoherent type 1 FFL | dec. | nothing |

N.B. Transcription is slow! These timescale may be on the order of 10s of minutes. To be fast, you cannot wait for protein concentrations to change - you need to change protein state, with e.g. phosphorilation and kinase cascades. Processes like changing states of proteins (things like $S_X$ binding $X$) happen on the order of less than a second and are fast. 


#### Temporal Programs and the Single Input Module

Suppose we have $Z_1: p_2 \rightarrow p_2$, $Z_2: p_2 \rightarrow p_3... $ and so on - i.e. a common pattern in a metabolic pathway. It would make sense for the cell to synthesize $Z_1$ first, then $Z_2$, etc. 

The *single input module* does exactly this:

- $X \rightarrow Z_1, Z_2, Z_3, Z_4...$, $X \rightarrow X$. 
- one transcription factor activates many input proteins - often when all of the $Z$'s are in the same input pathway. 
- We can do this s.t. the $Z$'s are produced in the correct order. As long as the $Z_i$ have different activation thresholds $k_i$ that are increasing, then this will work. 

Question:
- Once the source food $p_1$ goes away, what happens to the order of degredation our metabolic enzymes? Is it FIFO or LIFO? The single input module is LIFO - in a biosynthetic pathway we really want a FIFO queue because otherwise we will end up with a build up of intermediate metabolites. 

In the E. Coli flagella production queue, we find that this is in fact a FIFO queue. How might we be able to do this? The answer is a multi-output FFL:


- $X \rightarrow Y \rightarrow Z_1, Z_2, ..., Z_n \text{ or } X \rightarrow Z_1, Z_2, ... Z_n$. 


- We have two sets of constants $k_i$ controlling the activations $X \rightarrow Z_i$ and $k'_i$ controlling $Y \rightarrow Z_i$. 


- The constants are ordered: $k_1 < k_2 < ... < k_n$ and $k'_1 > k'_2 > ... > k'_n$.


- This works because $Y$ gets delayed on and off relative to $X$ (with some other constant $K$), and because we have an or-gate, $X$ determintes the on-time of the pathway enzymes and $Y$ determines the off-times. 
