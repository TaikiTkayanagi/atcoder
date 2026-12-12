def main():
    N = int(input())
    action = []
    for _ in range(N):
        L, P = map(int, input().split())
        action.append([L, P])

    can_level = 1
    want_level = action[-1][0]

    if want_level == 1:
        print(action[-1][1])
        return

    if want_level > N:
        print(-1)
        return

    INF = N * 10**9 + 1
    memo = [INF] * (want_level + 1)
    memo[1] = 0
    for i, a in enumerate(action):
        if i == len(action) - 1:
            break

        L = a[0]
        P = a[1]

        if L > can_level:
            continue

        if L > want_level:
            continue

        if want_level >= can_level + 1:
            can_level += 1

        remaining = N - i - 2
        last = max(want_level - remaining - 1, L)
        for l in range(can_level, last, -1):
            candidate = P + memo[l - 1]
            if candidate < memo[l]:
                memo[l] = candidate

    ans = memo[want_level] + action[-1][1] if memo[want_level] != INF else -1

    print(ans)


if __name__ == "__main__":
    main()
