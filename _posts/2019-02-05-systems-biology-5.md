---
layout: post
title: "Systems Biology: Lecture 5"
date: 2019-02-05 00:00:00 +0000
description: "MIT 8.591J Systems Biology lecture notes, part 5."
tags: ["biology", "systems-biology"]
categories: []
---

# Systems Biology Lecture 5

## Finishing off last lecture and Graph Properties of Transcription Networks

### Topics

- Relaxation oscillator with both positive and negative feedback
- Robust and tunable oscillations
- Barabasi model for power law graphs
- Network Motifs: Feed-forward loops

### Last Time

Last time we saw that there were a couple of problems with our repressilator. Only 40% of the cells oscillated, and the period of oscillation was not particularly tunable. In 1d we saw that it was hard to get oscillations for mathematical reasons, but that oscillations were possible if for example a delay was included. 


A paper on the topic of tunable oscillations was written by Ferrell at Stanford (Science 2008). He noted that in real life, there were often both positive and negative feedback loops operating within an oscillator. Postive autoregulatory structure was responsible for creating oscillations of a fixed amplitude, whereas the negative feedback parameters governed the period of oscillations. 


We can see some analogies with electrical circuits; in fact many analogies. And in dynamics, the Van Der Pol oscillator is important as an example of creating limit cycle oscillations. There is another important concept called 'separation of timescales', where some phenomena (like the positive autoregulation) have a very short timescale whereas the negative autoregulation has a very slow timescale. 


Jeff Hasty at UCSD wrote a paper (Nature 2008) showing how it was in principle possible to get oscillations just using negative autoregulation. 

### Barabasi Paper: Power Law Distributions in Networks

This paper (Barabase & Albert) has like 20,000 citations. 
They look at networks throughout science, including citation networks, world wide web, social networks, gene regulatory networks, protein interaction networks, ecological networks...
The key observation we are trying to explain - some nodes have lots of edges. In particular, $p(k) \sim k^{-\alpha}$, where $p$ is the probability for having $k$ edges. 

Two assumptions:
- Growth
- Preferential Attachment

Let's make a table with our interesting observation:

| Nodes | Edges | Directed | $\alpha$ |
|-------|-------|----------|----------|
|Webpages| Links |Yes | 2.3 |
|Movie stars |co-starring| No| 2.1 |
|Articles | citations | Yes | 3 |

Barabasi wants to make a model to explain this kind of distribution. 

Models that clearly do not work:
- Erdos-Reyni random network. 
- "Small-world" network (Watts and Strogatz)


Power law networks may have this small world property but the converse is not at all true - there are small-world networks which do not exhibit any kind of power law distribution. 


Barabasi and Albert show that the two assumptions of growth and preferential attachment do lead to a power law distributed network. 


### Transcriptional Networks

- Growth, adding a new gene (e.g. duplication):
Suppose $X \rightarrow X_1, X_2, X_3$, $Y \rightarrow Y_1, Y_2$. Note that some genes will have about 100 outgoing edges (some TFs control 100 genes) but in general most genes will have an most 2 or 3 incoming edges. 

- Preferential Attachment:
If a random gene (one of the indexed ones) duplicates, along with its promoter/ operator region, then it will have an incoming node coming from $X$ or $Y$ in proportion linearly to the number of edges coming from $X$ and $Y$. 


### Derivation from paper

Start with $m_0$ nodes, and add nodes at a constant linear rate, and add edges at a constant linear rate too. We assume there is preferential attachment. We are going to discretise time $t$. Write some equations:

1. $N(t) = m_0 + t$
One new node is added at each time step

2. $E(t) = mt$
At each time point, $m$ edges are attached to the new node. 

3. $\Pi(k_i) = \frac{k_i}{\sum_{i}k_i}$
There is preferential attachment whereby attachment scales linearly w.r.t. the number of edges a node already has. 


We can make a differential equation in the limit of a large system: 

$$ \frac{\partial k_i}{\partial t} = \frac{mk_i}{\sum k_i} = \frac{mk_i}{2E(t)} = \frac{k_i}{2t}$$. 


We can solve this, the partials don't really matter, and we get that 

$$k_i(t) = c_i\sqrt{t}$$. 

The constant $c_i$ is determined by the boundary condition, which is that $k_i(t_i) = m$, and therefore we get that 


$$k_i = m\sqrt{\frac{t}{t_i}}$$ where $t_i$ is the time step at which the $m$ nodes were added. We can now write down some probabilities:


$$\mathbb{P}(k_i(t) < k) = \mathbb{P}(t_i > \frac{m^2t}{k^2}) = 1 - \frac{m^2t}{k^2(t+m_0)}$$. 


To get the degree distribution, and taking a limit as $t \to \infty$, we get that


$$p(k) = \frac{\mathbb{P}(k_i(t) < k)}{\partial k} = \frac{2m^2t}{k^3(t+m_0)} \sim \frac{2m^2}{k^3}$$. 


We get a power law distribution with exponent $\alpha = 3$. The authors say that there are ways to get a different exponent, such as using directed edges, but this is not so satisfying. 



### Null Models of Networks

We do not think that an ER network is a particularly good null model of a transcriptional network. What is a good null model?

One model might be a degree preserving network. In this, we will take our real network, and then randomise it, in the following way:

- turn all the edges into directed edges
- pick two edges at random, and swap their targets. 
- repeat

If we do this, the degree distributions of incoming and outgoing edges are identical after this procedure, and this seems to be a pretty good null model. In the next lecture we will look at this, and see if we can identify something like the feed-forward loop network motif. 
