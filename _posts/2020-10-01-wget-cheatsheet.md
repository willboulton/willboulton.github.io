---
layout: post
title: "wget Cheatsheet"
date: 2020-10-01 00:00:00 +0000
description: "Common wget patterns for downloading data in bioinformatics."
tags: ["computing", "tools"]
categories: []
---

# My wget cheatsheet

This is my cheatsheet for using wget to pull data off an ftp server, which is quite a common thing to need to do, especially in bioinformatics. 

wget
-r recursive
-nH no 
-np no parent
--cut-dirs 3 cut a certain number of directories from the top directory
-w 0.5 wait half a second between requests
-A "*.fasta","*.fa" A is for accept
-R "index.html*" R is for reject
--directory-prefix or -P <some path here> path to where you want the downloads to go (default is the current directory)
-c continued
-b background
-q quiet
--limit-rate 20k limit the download rate to 20kB/s

Hope this helps!

Some tips:

- putting in a wait is very useful, especially for testing, since if anything goes wrong you can stop your command from spamming the server before you have time to press ctrl + c and quit. 

- you basically always want to reject "index.html*" files, especially if you're in recursive mode. 

- the order when traversing the links in recursive mode is breadth-first - so it might be that all the folder links are copied first and then their contents are copied next. 
