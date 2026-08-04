---
layout: post
title: "How to Use the ADA HPC Cluster"
date: 2020-11-01 00:00:00 +0000
description: "Guide to using the ADA high-performance computing cluster at UEA."
tags: ["computing", "HPC"]
categories: []
---

# How to use the ADA cluster

## Basic steps for idiots who just want to do some bioinformatics

ADA is the name of the UEA cluster. This tutorial is correct as of Nov 2021, but I would recommend referring to the newest tutorial rather than following this (and regarding this tutorial as more of a cheatsheet rather than proper guidance on the best up-to-date practice). 

1. **Connect to the UEA network via VPN** Step 1 depends on whether you are already on the UEA network or not. I think if you are on eduroam or on wired internet within UEA, you are probably already on the UEA network. Otherwise, you aren't, so use need to use a VPN to 'tunnel' yourself into the UEA. The reason for this is that you can't access the cluster unless you are connected to the UEA network. These instructions assume that you're using Linux or Mac and that you have the VPN client f5fpc set up, which is what the UEA recommends you do. For Windows you need to use Putty, which is an equilvalent kind of thing. 
    Run 
    - ```$ f5fpc -s -t https://vpn2020.uea.ac.uk/ -x``` then type your username and password when prompted. 
    - If you then type ```$ f5fpc --info``` you should get a message like ```Connection status: session established```. 
    
    
2. **Using SSH to access ADA** Now ssh to ADA. The first time you do this, you probably need to set up ssh. But after that, you can just type: 
    - ```$ ssh -X <your_username_here>@ada.uea.ac.uk``` followed by your password when prompted. 
    You're now logged in to ADA, and your terminal prompt should look something like ```[<your_username>@login01~]$```. Congrats!
    
    
3. **Start an interactive session using** ```$ interactive```. This is important to do because when you login, you log in to a login node (which is why your terminal has login appended to the name). If you use this node to do lots of computationally intensive work, other people trying to log in to the cluster are going to have a bad time. Note: the command interactive is actually just an alias for a different command which is a bit more annoying to type. However, if you type ```$ which interactive``` from the login node, it will show you the full command. This is useful because you can then fiddle with it if you want to do something slightly different (e.g. log in to a particular node). The only things you should be doing from the login node is submitting jobs, and trivial things such as printing your current directory, **not** any actual computing work. 


4. You might want to set up an ssh key in your home directory (if you're using ssh for git, for example). To do this:
    - ```$ ssh-keygen -t ed25519 -C "your_email@example.com"```
    - ```$ eval "$(ssh-agent -s)"```
    - ```$ ssh-add ~/.ssh/id_ed25519```
    - These steps are all on the github help pages - you finally need to copy this key into github's ssh key manager and you are ready to go. 


5. 
10. **Disconnect properly**:
    - If you're in an interactive session you will need to ```$ exit```
    - ```$ exit``` again from the login node. A message will come up, something like ```Connection to ada.ac.uk closed.```
    - Finally: ```$ f5fpc -o``` will disconnect you from the VPN. 

Typing some of this nonsense seems an awful lot like just repeating some magic incantation without really understanding why. I am not going to try to explain every step in a lot of detail but just give an overview. 

1. **What is a cluster and why do I care and why am I using it?** 

2. **What is SSH and what is a VPN?**

3. **What is Linux? Why isn't there a screen? Where is the C drive?**

4. **What is SLURM and what are partitions (are they queues)?**
