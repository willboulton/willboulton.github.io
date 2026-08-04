---
layout: post
title: "Systems Biology: Lecture 8 — Stochastic Gene Expression"
date: 2019-02-26 00:00:00 +0000
description: "Causes and consequences of stochastic gene expression."
tags: ["biology", "systems-biology"]
categories: []
---

# Causes and Consequences of Stochastic Gene Expression

**Consider the simple model of gene expression:**

 - Active promoter $\rightarrow^{s_m}$ mRNA $\rightarrow^{s_p}$ protein

 - mRNA $\rightarrow^{\delta_m} 0$
 
 - protein $\rightarrow^{\delta_p} 0$
 
where the symbols refer to synthesis rates and degradation rates respectively

The *effective* degradation rate of the protein is dependant on the cell cycle time i.e. growth rate of the cell, since even if the protein is not actively degraded it is being diluted by the fact that the cells are constantly dividing. 

The mean number of mRNA per cell is $s_m/\delta_m$.

The mean number of mRNA produced per cell cycle is $\sim s_m/\delta_p$.

Number of mRNA per cycle is distributed Poisson, and we know the mean ($\lambda \sim 1$). 

The mean number of proteins in each cell is $\frac{s_m s_p}{\delta_m \delta_p}$. 

We argue that the distribution of proteins per mRNA is distributed geometrically. Consider $\rho = \frac{s_p}{s_p + \delta_m}$. We consider a simple model for a single mRNA to either produce a protein or degrade:

mRNA $\rightarrow 0$ or mRNA $\rightarrow$ mRNA $+$ protein

 - $\mathbb{P}(n = 0) = (1 - \rho)$
 
Generally:

 - $\mathbb{P}(n = N) = (1 - \rho)\rho^N$
 
where n is the number of proteins produced. 
 


The mean of this distribution $\text{Geo}(\rho)$ is $\frac{\rho}{1- \rho}$. 

From this, the distribution of proteins in a cell is not obvious, even if we know that the distribution of mRNAs is Poisson. 

## Master Equation

Want to derive the mRNA distribution. 

In a deterministic world we have:

$$\dot{m} = s_m - \delta_m m$$

with steady state $m = s_m/\delta_m$, and characteristic timescale of $1/\delta_m$.

The stochastic system is a little more complicated. In the master eqation formulation we will have an infinite number of equations - this is pretty similar to the Gillespie algorithm. 

Consider a state of n mRNAs $m_n$, we will consider how this might change over time. 

$$\frac{dm_n}{dt} = f_{n-1}m_{n-1} + g_{n+1}m_{n+1} - (f_n + g_n)m_n$$

where the f's and g's are the transition rates from the neighbouring states (forward and back respectively). 

In this particular case:

 - $f_n = s_m$
 - $g_n = \delta_m n $

At equilibrium, all of these equations equal 0 so $m_nf_n = g_{n+1}m_{n+1}$, and so:

$$\frac{m_{n+1}}{m_n} = {s_m}{d_m(n+1)}$$

from which we can deduce that:

$$m_n = m_0(\frac{s_m}{\delta_m})^n\frac{1}{n!}$$

We can see that this gives us a Poisson distribution for number of mRNA in the cell as $\text{Po}(\lambda = s_m/\delta_m)$. I think this is a bit overly complicated, we know that mRNA is produced at a constant average rate of $s_m/\delta_m$ and so the number of these is distributed $\text{Po}(\lambda)$ for sure. We could also use moment generating functions which I think makes a bit more sense and is clearer. 

The number of proteins per cell is distributed as $$\Gamma(a, b)$$ 

where a is the burst size, b is the mean number of bursts per cell cycle. (We will get something similar to a sum of geometric RVs being equal to a negative binomial, for gamma it's a sum of b exponential distributions with decay rate a). 

Something to note is that in the paper, he found the bursting rate was actually dependent on where you are in the cell cycle, which is not totally included in the model but kind of makes sense. 

For eukaryotes you also have to consider that there's some rate flip-flopping between and active and inactive promoter, for euks there is an analytical solution involving some cool functions... look up the paper from Arjun Raj review: [Supplementary Information for “Stochastic mRNA
Synthesis in Mammalian Cells”](https://storage.googleapis.com/plos-corpus-prod/10.1371/journal.pbio.0040309/1/pbio.0040309.sd001.pdf?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=wombat-sa%40plos-prod.iam.gserviceaccount.com%2F20230221%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20230221T062635Z&X-Goog-Expires=86400&X-Goog-SignedHeaders=host&X-Goog-Signature=4ac907bccc01b7a01ca9c3938419ebf49861a95398d37aac93aac3951d472df52f60f1983469eb5a56083054c0e01652ae8df7694a623f76ea6f2da8cb06802d80c031fffb8203b0d628fa12a27cc53e893de87c0711bfe6817f42c3ccf5c5c0e2af5bf20b677fb4102f3842f90e209d6e24ec2f5ba15c1c0bc821dbc3eda4fdff54650742df88599ee0f34ed692d994bc55da96e901c3af365100625c4e4d3ce6b088e6fa39b1a7cb4e1ccfd77e47da30199b0b6b8ab6a8e910a73766f4148382024b04b2141ffe3097af205f6c4e078585fd8179836609dffbd61a9c08c7b5faa9e78c0e28f51d6171d5c330609928bfca977674a02d81a10671eed9c4d6a2)
