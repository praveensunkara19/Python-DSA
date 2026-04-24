'''
Printing all divisors
 
TC: O(sq(N) + k(log k))
SC: O(k) = O(√N) i.e k<= 2*sq(N)

Optimal: we can use to list l1 and l2,  then we can reverse the l2 and add l1 + l2. this gives O(K)

'''
import math

def divisors(n:int)->list:
    ls = []
    for i in range(1, int(math.sqrt(n)+1)):
        if n % i == 0: 
            ls.append(i)  #l1

            if n//i != i:
                ls.append(n//i)  #l2

    ls.sort()
    return ls


res = divisors(36)
print(res)





