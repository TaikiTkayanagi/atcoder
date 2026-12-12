N = int(input())
S = input()

one_totals = 0

for s in S:
    if s == "1":
        one_totals += 1 


zero_count = 0
for i in range(0, one_totals):
    if S[i] == "0":
        zero_count += 1 

ans = zero_count 
for i in range(one_totals, N):
    zero_count -= int(S[i-one_totals] == "0") 
    zero_count += int(S[i] == "0") 

    ans = min(ans, zero_count)

print(ans)