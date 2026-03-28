#!/usr/bin/env python3
"""levenshtein - Edit distance calculator with alignment visualization."""
import sys

def distance(a, b):
    m, n = len(a), len(b)
    dp = [[0]*(n+1) for _ in range(m+1)]
    for i in range(m+1): dp[i][0] = i
    for j in range(n+1): dp[0][j] = j
    for i in range(1, m+1):
        for j in range(1, n+1):
            cost = 0 if a[i-1] == b[j-1] else 1
            dp[i][j] = min(dp[i-1][j]+1, dp[i][j-1]+1, dp[i-1][j-1]+cost)
    return dp[m][n]

def alignment(a, b):
    m, n = len(a), len(b)
    dp = [[0]*(n+1) for _ in range(m+1)]
    for i in range(m+1): dp[i][0] = i
    for j in range(n+1): dp[0][j] = j
    for i in range(1, m+1):
        for j in range(1, n+1):
            cost = 0 if a[i-1] == b[j-1] else 1
            dp[i][j] = min(dp[i-1][j]+1, dp[i][j-1]+1, dp[i-1][j-1]+cost)
    # Traceback
    i, j = m, n
    top, mid, bot = [], [], []
    while i > 0 or j > 0:
        if i > 0 and j > 0 and dp[i][j] == dp[i-1][j-1] + (0 if a[i-1]==b[j-1] else 1):
            top.append(a[i-1]); bot.append(b[j-1])
            mid.append('|' if a[i-1]==b[j-1] else 'x')
            i -= 1; j -= 1
        elif i > 0 and dp[i][j] == dp[i-1][j]+1:
            top.append(a[i-1]); bot.append('-'); mid.append(' '); i -= 1
        else:
            top.append('-'); bot.append(b[j-1]); mid.append(' '); j -= 1
    return ''.join(reversed(top)), ''.join(reversed(mid)), ''.join(reversed(bot))

def similar(word, words, n=5):
    scored = [(distance(word.lower(), w.lower()), w) for w in words]
    return sorted(scored)[:n]

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage:\n  levenshtein.py WORD1 WORD2\n  levenshtein.py similar WORD --dict FILE"); return
    if args[0] == 'similar':
        dictfile = args[args.index('--dict')+1] if '--dict' in args else '/usr/share/dict/words'
        words = [w.strip() for w in open(dictfile)]
        for d, w in similar(args[1], words):
            print(f"  {d}: {w}")
    else:
        a, b = args[0], args[1]
        d = distance(a, b)
        t, m, bo = alignment(a, b)
        print(f"  Distance: {d}")
        print(f"  {t}\n  {m}\n  {bo}")

if __name__ == '__main__': main()
