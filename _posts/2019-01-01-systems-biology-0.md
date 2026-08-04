---
layout: post
title: "Systems Biology: Lecture 0 — What is Systems Biology?"
date: 2019-01-01 00:00:00 +0000
description: "Lecture notes from MIT 8.591J Systems Biology. Overview, gene regulation, toggle switches, and repressilators."
tags: ["biology", "systems-biology", "maths"]
categories: []
---

# Systems Biology Lecture 0

This is a set of lecture notes from a 2014 course on systems biology from MIT, lectured by Prof. Jeff Gore. You can find it [here](https://ocw.mit.edu/courses/physics/8-591j-systems-biology-fall-2014/).

The first lecture is a bit of an overview of the course. 

I am just going to go over the highlights in these notes, and I would recommend anyone who is really interested to look at the course on the link above, or search for it on Youtube. 

## What is systems biology?

One thing Jeff gets really excited by right at the start of the lecture is a [video of a neutrophil chasing around a bacterium](https://youtu.be/gc3O2sKIsX4?list=PLUl4u3cNGP63OI3pSKo8Ha_DFBMxm23xO&t=83) in some blood. This is really amazing! How can a single cell make these complex decisions and chase another cell? This is the sort of behaviour that systems biology aims to understand. 

Systems biology uses simple models from nonlinear dynamics and physics to model simple cells, genes, and cell-interactions. 

### Course description

>"Introduction to cellular and population-level systems biology with an emphasis on synthetic biology, modelling of genetic networks, cell-cell interactions, and evolutionary dynamics. Cellular systems include genetic switches and oscillators, network motifs, genetic network evolution, and celular decision-making. Population-level systems include models of pattern formation, cell-cell communication, and evolutionary systems biology." - Prof. Jeff Gore

### A reading list from the course

- An introduction to Systems Biology, Uri Alon
- Evolutionary Dynamics, Martin Nowak
- Essential Cell Biology, Bruce Alberts et al.
- Nonlinear Dynamics and Chaos, Strogatz

### Some prerequisites

- A bit of differential equations
- Some simple probability
- Understanding of some basic concepts from biology ([try Eric Lander's MIT course](https://ocw.mit.edu/courses/biology/7-01sc-fundamentals-of-biology-fall-2011/index.htm)!
- The course uses Python in the computational problems, which is also what I'm using. 

### Overview of Course

1. Gene networks and cellular decision making
2. Evolutionary systems biology
3. Ecological systems biology

## A gentle introduction to Gene Regulation

- $ X \rightarrow Y$ means (gene) X activates (gene) Y

- $X \dashv Y$ means X represses Y


### Examples:

A. $\text{aTc} \dashv \text{TetR} \dashv \text{gfp}$

- gfp is green flourescant protein - it is very important for experiments! IDK what the other things stand for. 

Qn. What is the characteristic timescale for these sort of activations/ repressions to occur?

Ans. Of order on the cell generation time, i.e. timescale of the cell cycle. (Which varys depending on the type of cell but is roughly an hour for a bacterium.)

B. Negative autoregulation $\text{aTc} \dashv \text{TetR-gfp} \dashv \text{TetR-gfp}$

TetR-gfp is a *fusion protein*. 

Autoregulation can decreate response time. 

From two genes repressing one another, you can make a toggle switch! This is probably the smallest component of computer memory, it is something a little bit like a [latch](https://www.doc.ic.ac.uk/~eedwards/compsys/memory/latches.html) or something. 

With three genes repressing one another in a circular fashion, you get oscillations as the states mutually repress one another. Something like:

- $\text{gfp} \dashv \text{bfp} \dashv \text{rfp} \dashv \text{gfp}$

This is called a repressilator! It is very cool. But if you do this with colonies of e-coli, they get out of phase with one another. Elowitz came up with this - and through this found about the importance of noise in the decision making of cells. (The three proteins are differently coloured but otherwise basically the same.)

Ulon and Barabasi looked for motifs within gene regulatory networks, and found a lot of interesting ones. We will look at the feed-forward loop motif:

$$ A \rightarrow B \rightarrow C \text{ and } A \rightarrow C$$

A conclusion to all of these things: **Life is noisy**. You can do the same experiment twice and get very different answers just due to noise in molecular scale gene expression. 

Another conclusion: **Life is different if you are small**. A case in point, Reynold's number changes a lot with scale (at bacterial scale, $\mathcal{Re} = 10^{-4}$ and water is sticky like treacle). 

## Turing Patterns and bigger things

We will look at these in the course; we are also going to look at systems biology in ecology (we'll look at more papers by Uri Alon, including a paper on the evolution of optimal expression level). 

- ### Stochasticity in systems biology

Qn. Why do we need to consider stochasticity in populations of approx. $10^9$ individuals? Should this not just wash out (like in thermodynamics)?

Ans. Every mutant starts out as a single individual. This means that there is always a time where populations are subject to stochastic fluctuations, which can be very important. 

- ### Fitness Landscapes
This is another important concept - with enough individuals, there may be a path that evolution takes, to improve its fitness in the huge landscape of all possible genomes. 
There may also be *game interactions*, i.e. concepts from game theory are important. And there can be examples in populations of 'psychopathic' individuals. 

- ### [Red Queen Hypothesis](https://en.wikipedia.org/wiki/Red_Queen_hypothesis)

>"The Red Queen has to run faster and faster to remain exactly where she is!" - Lewis Carroll

- ### Predator Prey Dynamics

- ### Dynamics of Populations in Space
Will look at concepts like genetic drift. 

- ### Tipping points in populations
Population collapse - in particular Jeff looks at tipping points in fisheries. 

- Neutral Theory of Ecology
Patterns in real life can be explained by a null model (sometimes), and not because any particular species is more fit than the others!
