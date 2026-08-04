---
layout: post
title: "Systems Biology: Lecture 7"
date: 2019-02-19 00:00:00 +0000
description: "MIT 8.591J Systems Biology lecture notes, part 7."
tags: ["biology", "systems-biology"]
categories: []
---

# Systems Biology Lecture 7

## Single Molecule Dynamics In Vivo - Introduction to Stochastic Gene Expression

These papers are very impressive, and Jeff really loves them. He says that he did not think that it would be possible to do this kind of experiment ("mind blowing stuff"). 

### Challenges

- Lasering a cell; without killing the cell
- Many molecules - how to separate?
- Diffusion is fast
- Signal to noise - noise is autofluorenscence from the cell. The signal is photons from the single gfp-like molecule. Many thousands of photons are collected per second; $10^4 \text{photons}/s \times 10-100 s$. 
- Quantum efficiency; fraction of photons detected, this is actually approximately 1. So number of photons is not the problem, the noise is the big problem. 

### A Sense of Scale

- Typical protein (e.g. gfp): 3 nm
- Size of a fluorescent spot: 300 nm 
This is what's known as a diffraction limited spot. If you are imagining something with wavelength of order $\lambda$, using $\lambda_{in} = 514nm$, you get out $\lambda_{em} > 514nm$. It will be very hard to tell if you have two proteins next to each other from the size of the spot; the intensity of light will go up but this is very hard to determine. 
- Where is the protein in the spot? In principle we can determine the position of the protein in the spot, and we are measuring multiple phtons, so we can determine position of the spot with an uncertainty of $\sigma / \sqrt{N}$. Here $N$ is the number of photons, which we were saying was on the order of $10^4$. We end up with approx. 1nm resolution. 

### Superesolution

- Fluorescent Imagining with 1 Nanometre Accuracy (FIONA)
- SHREK
- STORM (Stochastic Reconstruction blah blah...)
- PALM

Just to get an idea of what the microscopy people are up to. 

### Diffusion

- protein anchored to membrane - reduces diffusion. We can see this is necessary from the following calculation:
- Image collected (exposure time) $\Delta T$ was 0.1
- How far will the protein diffuse in that time? $D = \frac{kT}{\gamma}$, where $F = \gamma v$ is to do with viscocity and is down to an effect of small objects in viscous liquids (low Reynold's number). $k$ has to do with the temperature. For a protein sized object in the cell we might get something like $D=10\mu m ^2/s$, and we end up that in 0.1s exposure time we might get a 1 micron movement of the protein due to diffusion - this is roughly the size of the cell in question. 
- They did this anchoring by fusing their gfp-like protein to a membrane protein (TSR protein). 


How do we know we are looking at a single molecule? Because the emitted intensity drops off suddenly as a function of time (bleach event) when the laser light is shone on it. If instead, it were a collection of molecules, we would see a slower exponential decay as the fluorescence 'turns off' on each molecule after a random time, this should drop off like the characteristic timescale for the bleach event ~250ms. The sudden drop-off bleaching corresponds to a discrete jump in energy level. Supporting evidence: the intensity of the fluorescence matched what they measured on a slide. 

**Draw a graph!**

In the experiment, every 3 minutes they illuminated with a laser, with a pulse duty cycle of 1.2 seconds. At the start of this duty cycle they collected fluorescence data for 0.1s exposure time. The extra 1.1 seconds is to bleach. Question: what fraction of the molecules survive the bleaching step? It should be almost 1%, since we are waiting almost 5 times the characteristic timescale for bleaching and $e^{-5}$ is around 1%. 



### Conclusions

- They talk about "bursts". What is a "burst"?
A burst is a group of proteins made in successive sections of their 3 minute time windows. 

**plot a graph!**

- How many proteins are made in each gene-expression "burst"?
Distributed Poisson ($\lambda = 1.2$). 

- To find out how much mRNA there was they used rt-PCR; per cell the number of mRNA was the number of mRNA per burst multiplied by the number of bursts per minute times by the lifetime of the mRNA. 
