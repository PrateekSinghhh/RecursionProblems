def powerof2(n):
    if n==0:
        return 1
    return 2*powerof2(n-1)
n=int(input())

result=powerof2(n)

print(result)