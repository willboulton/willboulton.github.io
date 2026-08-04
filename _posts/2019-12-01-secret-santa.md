---
layout: post
title: "The Secret Santa Problem"
date: 2019-12-01 00:00:00 +0000
description: "How many ways can n people exchange gifts without anyone drawing themselves?"
tags: ["maths", "probability", "combinatorics"]
categories: []
---

# Secret Santa Problem

### 21 Sept. 2019

In the UK, around Christmas time, lots of schools and offices play a game called "Secret Santa". In this game, each person writes their name on a piece of paper, and puts that piece of paper into a hat. Then, everyone in the office/ class will draw a name from the hat (without replacing it), and will buy that person a Christmas present. Say there are $n$ people in the office, what is the chance there being some three people who form a "triangle" i.e. person 1 ends up buying for person 2, person 2  buys a present for person 3, and person 3 for person 1? More generally, what is the chance of a $k$-cycle being formed for any $k$? (A $k$-cycle means a "circle" of $k$ people, each buying a present for the next and the last person buying a present for the first, e.g. a 2-cycle would be when person A and person B (unknowingly) get allocated each other and are just swapping gifts, and a 1-cycle would be a personing getting allocated themselves, and then (sadly) buying their own gift. Of course, $k$ must be an integer greater than 0 and less than or equal to $n$.) If you use an online Secret Santa pairing generator then this the algorithm it uses should make sure to avoid the kind of situation where anyone has to buy themselves a gift.

This question was asked by someone in my office, and it is surprisingly difficult to answer! In fact, this question is an extension to the *Bernoulli Letter problem*, which is a fairly well-known puzzle, where a clumsy office clerk has randomly put all the letters on his desk into the named envelopes at random - and now wants to know the probability that none of the letters will get to the correct person. 

### **Problem Statement**

There are $n$ people, labelled $a_1, ... a_n$. From basic combinatorics, we know that there are $n!$ permutations of these $n$ people (a *permutation* is just an assignment from this set $[n] =\{ a_1, ..., a_n \}$ to itself, such that no two elements are assigned the same target element; this kind of assignment is called *bijective*). 

We can write any permutation $\pi$ using *disjoint cycle notation*, which I am giving three examples of here, for permutations on the set $[5]$, the set of 5 elements $\{1,2,3,4,5\}$:

- $\pi = (1 2 3 4 5)$, this assigns 1 to 2, 2 to 3, 3 to 4, 4 to 5, 5 to 1 (wraps around)

- $\pi = (1)(2)(3)(4)(5)$, this assigns 1 to 1, 2 to 2, 3 to 3, 4 to 4, 5 to 5 (each element assigned to itself)

- $\pi = (1 3)(2 4 5)$, this assigns 1 to 3 and 3 to 1, 2 to 4, 4 to 5 and 5 to 2

A couple of obvious points:

- every permutation can be written using this disjoint cycle notation, and apart from the order of the cycles, each permutation can only be represented in one way. 

- $k$-cycles in the disjoint cycle notation are exactly what we mean by $k$-cycles of the permutation, i.e. in the third example above, $(1 3)$ is a 2-cycle where 1 maps to 3 and 3 maps to 1, $(2 4 5)$ is a 3-cycle where 2 maps to 4, 4 maps to 5, and 5 maps back to 2. 

So we can state the Secret Santa problem more precisely:

**given a randomly chosen permutation $\pi$ (chosen uniformly at random from the $n!$ available options) what is the probability that $\pi$ contains a $k$-cycle when written in disjoint cycle notation?**


### **Simulations**

If we notice a trick then we can find a recursive way to solve this problem exactly, and it also helps us simulate this problem. The trick is this: 

- if you start off with $n$ elements, and starting with element $1$, assign it element $a_1$ uniformly at random, and then for $a_1$ assign that an element $a_2$ uniformly at random from the remaining $n-1$ elements, and so on, until after some number of steps (say $k$ many steps), $a_k$ is assigned back to $1$, then you will have created a $k$-cycle. The probability of generating a $k$-cycle in this way is $1/n$, i.e. **when you start off with $n$ elements and create a cycle, the cycle length $k$ is equally likely to be any of the $n$ different options from 1 to $n$.**

(Why is this true? We can see that this is true with a simple calculation. A $k$-cycle can appear in this way only if:

- Element 1 is assigned any element other than itself - call it $a_1$ (probability $(n-1)/n$ of this happening). 
- Element $a_1$ is assigned $a_2$, which can be any element other than element 1 (it can't be assigned itself, because $a_1$ was already assigned to element 1. The probability of this happening is $(n-2)/(n-1)$. 
- Element $a_2$ is assigned $a_3$, which can be any element other than element 1 (it can't be assigned itself, or to $a_1$ because $a_1$ was already assigned to element 1 and $a_2$ was assigned to $a_1$. The probability of this happening is $(n-3)/(n-2)$. 
- ... and so on... until we get down to $n-k$ elements. At the $i$th stage in this process, the probability of the process being able to continue is $(n-i+1)/(n-i)$. 
- At the $k$th stage, to get a $k$-cycle, element $a_k$ *must* get assigned back to 1 (to close the loop). This has a chance of $1/(n-k)$. 
- Each of these stages has been independant, so to get the total probability, we can multiply the probability from each stage. If we do this we get:

$$ \frac{n-1}{n} \times \frac{n-2}{n-1} \times \frac{n-3}{n-2} \times ... \times \frac{1}{n-k} $$

In this expression, the numerator of each term cancels with the denominator of the next term, leaving just $1/n$, Q.E.D..)

This is helpful, because it means that to simulate this problem we don't have to both creating any permuations and computing their cycle types. Instead, we can use this algorithm;

1. Start off with $n$, the total number of elements. 
2. Pick a number less than or equal to $n$, (call it $k$) uniformly at random. (This represents the first cycle type.)
3. Set $n \rightarrow n - k$ and go back to step 2, until you get to $n = 0$. 

The above steps 1 to 3 have generated a cycle type - now just repeat this say a thousand or a million times and look at the distribution of cycle types you end up with. 

### **Empirical Solution**

If you do the simulations, you get a distribution of cycle types that looks like this:

```python
n_people = 40
occurrences = simulate_and_count(n_people, N_simulations=10000)
plt.grid()
X = np.arange(1, n_people + 1)
plt.bar(x=X,height=occurrences)
plt.title("Probability that a $k$-cycle exists in a random permutation of 40 elements")
plt.xlabel("$k$")
plt.ylabel("Prob(k-cycle)")
```

```
Text(0, 0.5, 'Prob(k-cycle)')
```

![](/assets/img/posts/secret-santa/img_000.png)

It sort of looks like it might be exponentially decreasing, so we could have a guess at the form of the answer, and try fitting a curve of the form $e^{-p}$ to this data ($p$ being the probability of there being a $k$-cycle). This doesn't work, so the next thing would be to look at a a log-log plot. However, because we are dealing with probabilities, it also makes sense to look at graphs of both $p$ and $1-p$, and it turns out that $1-p$ follows a much more obvious pattern, when graphed on a log-log plot. 

```python
plt.scatter(x=np.log(X), y=np.log(-1*np.log(1-occurrences)))
plt.plot(np.log(X), -1*np.log(X), color = "green")
plt.grid()
plt.xlabel("$\log(k)$")
plt.ylabel("$\log(1-p)$")
plt.title("log-log plot of $k$ against $1-p$ i.e. Prob(No k-cycle) - set size = 40")
```

```
Text(0.5, 1.0, 'log-log plot of $k$ against $1-p$ i.e. Prob(No k-cycle) - set size = 40')
```

![](/assets/img/posts/secret-santa/img_001.png)

A nice straight line with gradient of -1! This means we can expect the final answer to look like $1 - e^{-1/x}$. 
This kind of analysis would be good enough for a physicist or engineer, but if you are thinking like a mathematician then you will want to have better proof that this hypothesis is correct.

```python
def plot_results():
    n_people = 40
    occurrences = simulate_and_count(n_people)
    plt.grid()
    X = np.arange(1, n_people + 1)
    plt.bar(x=X,height=occurrences)
    plt.plot(X, 1 -  np.exp(-1.0/X), color='g')

plot_results()
```

![](/assets/img/posts/secret-santa/img_002.png)

### **Mathematical Solution**

To look for a mathematical solution to this problem, the first thing to do is invent some notation. Let's write $p_k(n)$ for the probability that a randomly chosen permutation of $n$ elements contains a $k$-cycle. Earlier we had been calling this value $p$, but we need more notation than this because this probability will depend on $k$, the cycle length of interest, as well as on $n$, the total number of elements. We know from the trick we spotted earlier that when we generate a permutation, we remove some number of elements in the first cycle (call that amount $i$), which with equal likelihood will be one of 1, 2, 3, ... up to $n$. So we can write down a recursive equation for $p_k(n)$:

$$p_k(n) = \frac{1}{n}  + \frac{1}{n} \sum_{i=1, i \neq n-k}^{n} p_k(n-i)$$

Where does equation this come from? It is just the statement of our trick, written mathematically. The probability of generating a permutation with a $k$-cycle is the sum of two factors:

- There is a $1/n$ chance that the first cycle generated (which we are indexing with $i$) is a $k$-cycle. 
- Otherwise, for any $i \neq k$, an $i$ cycle has been generated (with probability $1/n$) and there are $n-i$ remaining elements, from which we still need to create a $k$-cycle. The chance of generating a $k$-cycle from the remaining $n-i$ elements is by definition $p_k(n-i)$. 

Now we can just do some standard algebraic trickery to turn this recursive equation into nice formula. Replacing n with n-1 in the equation above, we get:

$$p_k(n-1) = \frac{1}{n-1} (1 + \sum_{i=1, i\neq n-1-k}^{n-1} p_k(n-1-i))$$

This is exactly the same equation as before, but with $n$ replaced with $n-1$. However, if we clear the denominators in these equations and subtract one equation from the other, we can get the horrible summations to disappear, leaving only:

$$np_k(n) - (n-1)p_k(n-1) = p_k(n-1-k) - p_k(n-k) + p_k(n-1)$$

This can be further simplified to

$$n(p_k(n) - p_k(n-1)) = p_k(n-1-k) - p_k(n-k),$$

which looks much nicer. 

Let's call $\delta_k(n) = p_k(n) - p_k(n-1)$ for the difference between two consecutive terms. Then, after simplifying, 

$$\delta(n) = \frac{-1}{n}\delta(n-k)$$

Furthermore, if we think about the initial conditions, then we can see that $p_k(t) = 0$ for $t<k$ and $p_k(k) = 1/k$. (Why? Because you can't get a $k$-cycle if you start off with fewer than $k$ elements, and when you have exactly $k$ elements then the chance of a $k$-cycle is exactly $1/n$. So we can completely solve this equation for the deltas. We get that: 

$$ \delta_k(rk) = \frac{1}{r!} (-1/k)^r$$ 

for integer $r$, and $\delta_k(n)$ is 0 whenever $n$ is not a multiple of $k$.

Remember that we are defining $\delta_k$ as the difference $p_k(n) - p_k(n-1)$, so if we sum all the deltas we recover $p_k(n)$. Thus, 

$$p_k(n) = \sum_{i\leq n/k}\frac{1}{i!}(-1/k)^i$$

This is just the first few terms in the series expansion of $1 - e^{-1/k}$ (remember that $e^x = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + ...$). 

In full:
    

$$p_k(n) = \frac{1}{1!}(1/k)^1 - \frac{1}{2!}(1/k)^2 + \frac{1}{3!}(1/k)^3 - \frac{1}{4!}(1/k)^4 + ...  \approx 1 - e^{-1/k}$$

### **Follow-up questions**

There are a few obvious questions we can ask:

- What is the probability that a randomly chosen person will be in a $k$-cycle?

- What is the expected number of $k$ cycles? 

- How do all these things behave for large $n$?

I'll leave these for you to think about because these are all quite easy to answer, especially once you understand the problem we've just seen. 

There's a different way to solve this question (which I didn't come up with) that uses the inclusion-exclusion principle! This is clever and is a more straightforward counting method, and doesn't bother messing around with all these probabilities. 

**That's it! I hope you have found this interesting. Merry Xmas!**

```python
import numpy as np
import matplotlib.pyplot as plt
import profile
import seaborn as sns

np.random.seed(1234321)

def brute_force_simulator(n):
    """
    First creates a random permutation and then calculates the cycle types by looking through permutations. 
    """
    
    #list of cycle types seen so far
    occurrences = []
    
    #use numpy to shuffle a permutation from 0 to n-1
    people_permutation = list(range(n))
    np.random.shuffle(people_permutation)
    
    #now compute the cycle type of the permutation
    first_valid, cycle_type = 0, 1
    current_index = first_valid
    while(first_valid < n):
        next_index = people_permutation[current_index]
        people_permutation[current_index] = -1 #-1 means done
        
        
        if people_permutation[next_index] == -1: #now completely reset and append to seen cycle types
            occurrences.append(cycle_type)
            
            first_valid, cycle_type = 0, 1
            while(people_permutation[first_valid] == -1):
                first_valid +=1
                if first_valid == n:
                    break
            
            current_index = first_valid
        
        else:
            cycle_type +=1
            current_index = next_index
                      
    return np.unique(occurrences)
    
    

def create_random_cycle_type(n):
    """
    Use the quick method to create cycle types
    """
    cycle_type = np.zeros(n+1)
    total_elements_left = n
    
    
    while(total_elements_left > 0):
        
        #each cycle type length is equally likely to be generated so just pick one at random
        remove = np.random.randint(total_elements_left) + 1
        cycle_type[remove] = 1
        total_elements_left -= remove
        
    #remove duplicates
    return [ind for ind,x in enumerate(cycle_type) if x]


def simulate_and_count(n, N_simulations=10**3, simulator=create_random_cycle_type):
    """
    Runs the simulator a number of times and keeps track of how many times each cycle type appeared
    in the generated permutation. 
    """
    occurrences = np.zeros(n)
    
    for s in range(N_simulations):
        cycle_type = simulator(n)
        for c in cycle_type:
            occurrences[c-1] += 1.0
            
    return occurrences/N_simulations


```
