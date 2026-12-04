def factorial(n):
    if n == 0: 
        return 1
    elif n == 1:
        return 1
    else:
        return n * factorial(n-1)

def combination(n, r):
    return factorial(n) / (factorial(r) * factorial(n-r))

def chance_of_heads(flips, heads, p):
    # flips: how many times the coin is flipped
    # heads: how many heads you want, exactly
    # p: the chance that one flip lands heads, e.g. 0.5 for a fair coin
    # return the chance of exactly that many heads
    n_combinations = combination(flips, heads)
    return p**heads * (1-p)**(flips-heads) * n_combinations
