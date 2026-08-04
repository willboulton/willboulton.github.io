---
layout: post
title: "Systems Biology: Lecture 4"
date: 2019-01-29 00:00:00 +0000
description: "MIT 8.591J Systems Biology lecture notes, part 4."
tags: ["biology", "systems-biology"]
categories: []
---

# Systems Biology Lecture 4

## Oscillations / Repressilators

### Topics

- Auto-repression - oscillates only with decay - aka negative autoregulation
- Repressilator - noisy oscillator
- Relaxation Oscillators (both robust and tunable)

### Negative Autoregulation

What do we like about oscillations? You can make clocks, and clocks are useful! Oscillations are also interesting from a dynamical standpoint. In real life, the circadian oscillator is a gene network which keeps track of the day-night cycle. People have even managed to produce circadian oscillations in vitro, using only proteins and genes and in abscence of any organism, which is very cool. 


Suppose we have a situation like the following:

1. $$\dot{p} = \frac{\alpha}{1+p^n} - p$$
This is the simplest model we could write down to describe an autoregulatory loop - $P \dashv P$. 
Even without analysing this, we can already say that this will not have any oscillations, because the equation is of the form $\dot{p} = f(p)$, and this is single valued - for a single value of $p$, there is only one value of $\dot{p}$, and in any oscillatory regime, we must be able to get different values of $\dot{p}$ for a single value of $p$. It simply is not possible to get oscilations in this scenario. 

2. What about in 2 dimensions?

$$\dot{m} = \frac{\alpha}{1+p^n} - m$$

$$\dot{p} = -\beta(p - m)$$

mRNA is being autoregulated by a protein, but then the protein is being produced by the mRNA. 

Question: Would we expect that $\beta < 1$ or $\beta > 1$, given that proteins are typically much more stable than mRNA? The answer is that typically $\beta \ll 1$, as this (non-dimensional) parameter is just the ratio $\frac{\text{lifetime of mRNA}}{\text{lifetime of protein}}$. Note that the $(p-m)$ term can be factored because we are able to choose the unit of concentration for $m$, which will depend on the transcription rate and also on $K_d$, the dissociation constant (for $m$). 


Oscillations are possible in this two parameter space (though it turns out that there are no oscillations in this particular set of equations). 


Let's let $f(m,p) = \frac{\alpha}{1+p^n} - m$, and $g(m,p) = -\beta(p - m)$. We are going to do some standard 1a fixed point analysis on the fixed points of this system. Solving;

- $m_0 = p_0$
- $p_0(1+p_0^n) = \alpha$ 

at the fixed points $(m_0, p_0)$. 



One very important point is that trajectories cannot cross one another (this is analogous to the situation in 1d where the function needed to be single valued), and in two dimensions this is a very strict criterion. In fact, this is why you basically need 3 dimensions to get chaos. The Poincare-Bendixon criterion can be used in 2d, which tells us that there are no oscillations iff the fixed point is stable. If the fixed point is unstable, you get a stable limit cycle oscilation. 

**Plot a graph please!**


Anyway, the long and short of this is that we get oscillations iff our fixed points are unstable. So let's linearise around our fixed points. 

Define $\epsilon = m - m_0$, $\eta = p - p_0$. We get a linearised matrix equation:

$$\begin{pmatrix} \dot{\epsilon} \\ \dot{\eta} \end{pmatrix} = \begin{pmatrix} -1 & X \\ \beta & -\beta \end{pmatrix}\begin{pmatrix} \epsilon \\ \eta \end{pmatrix}$$, 

where $X = -\frac{n\alpha p_0^{n-1}}{(1 + p_0^n)^2}$. 


This is stable iff $\beta + X > 0$, but by inspection this is always true - therefore there are no limit cycle oscillations. 

N.B. limit cycle oscillations are mathematically nice and quite different to what are called neutrally stable orbits, which are (in the linear case) oscillations with purely imaginary eigenvalues; these appear in the Lotka-Volterra model of predator-prey cycles and are less interesting because they are in some sense less robust in that small changes to the eigenvalues will push these into spirals or become unstable. Limit cycles are important in chaos and are 'nice'. 


If you introduce an explicit delay, or just add more intermediate steps (for mRNA $\to$ something else $\to$ protein), then you can get oscillations just using negative autoregulation. 

### Repressilator

- $X \dashv Y \dashv Z \dashv X$
- there's a bit of abuse of notation, in some previous lectures we used this to mean that the repression was repressed - here we just mean three separate repression 'equations'. 

- Elowitz created a system in vitro doing this, using GFP and IPTG to synchronise the starting signal. However, he found that due to noise there was a phase drift, and he got damped oscillations. This led him to look at the single cell level, and he found that they do indeed oscillate, but not very well. Only 40% of the cells were showing oscillations, and the period of oscillations was very noisy. 

We are going to analyse the 'protein only' symmetric version of the repressilator - because the full version uses a 6x6 matrix which is a bit unweildy. 


1. $$\dot{p_1} = -p_1 + \frac{\alpha}{1+p_3^n}$$


2. $$\dot{p_2} = -p_2 + \frac{\alpha}{1+p_1^n}$$


3. $$\dot{p_3} = -p_3 + \frac{\alpha}{1+p_2^n}$$


The fixed points can be computed explicitly. 

There are three eigenvalues, and we get basically the same thing that we had before:


$$\begin{pmatrix} \dot{\epsilon_1} \\ \dot{\epsilon_2} \\ \dot{\epsilon_3} \end{pmatrix} = \begin{pmatrix} -1 & 0 & X \\ X & -1 & 0 \\ 0 & X & -1 \end{pmatrix}\begin{pmatrix} \epsilon_1 \\ \epsilon_2  \\ \epsilon_3 \end{pmatrix}$$. 

$X$ is the same $X$ as before. We need to find the eigenvalues of this matrix, we get from the characteristic equation that:

$$-(1+\lambda)^3 + X^3 = 0$$ and so if we **plot this in the complex plane**,  we see that as long as $\frac{|X|}{2} < 1$, all of the eigenvalues will have real part less than 0, and so the fixed point will be stable. Remembering the definition of $X$, we see that as long as $n \gtrsim 2, \alpha \gg 1$, we get oscillations. 
