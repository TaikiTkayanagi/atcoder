# もっと計算量落とせるかな?

N, K = map(int, input().split())
S = input()
up_dict = {}
up_list = []

for i, s in enumerate(S):
    if s == '.':
        continue
    up_list.append(i)
    up_dict[i] = 0

index = 0
ans = 0
for u in up_list:
    if up_dict[u] != 0:
        continue

    up_dict[u] += 1
    iterator = u
    while iterator + K in up_dict:
        up_dict[iterator + K] += 1
        iterator += K
    
    ans += 1


print(ans)