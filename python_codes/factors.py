def factors(n):
    fact=[]
    for i in range(1,(n//2)+1):
        if n%i==0:
            fact.append(i)
    return fact


print(factors(12))
