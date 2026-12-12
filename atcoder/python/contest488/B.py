S = input()

se = set()

ans = ""
for s in S:
    if s in se:
        continue
    ans += s
    se.add(s) 

print(ans)