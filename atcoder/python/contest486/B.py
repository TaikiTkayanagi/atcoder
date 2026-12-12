N, M = map(int, input().split())
A = list(map(int, input().split()))

memo = [0] * 101

for a in A:
    memo[a] += 1

for _ in range(M):
    X, Y = map(int, input().split())
    memo[X] -= 1
    memo[Y] += 1

for i, exist in enumerate(memo):
    if exist == 1:
        print(i, end=" ")
    