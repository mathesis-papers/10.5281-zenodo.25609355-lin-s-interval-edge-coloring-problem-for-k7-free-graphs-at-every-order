"""Reconstruct the interval edge-colorings and test orders 2 through 302."""
from fractions import Fraction
from math import floor


def starting(g):
    if g == 1:
        return [[(0, 1)], [(1, 2)]]
    rows = [[(0, 1)], [(0, 3), (1, 2)], [(0, 2), (1, 3)]]
    for i in range(g - 2):
        a, b, c, d, e, f, h = range(3*i+1, 3*i+8)
        rows.extend([[(a,d),(b,c)], [(a,f),(b,e),(c,d)], [(a,e),(b,d),(c,f)],
                     [(b,h),(c,e),(d,f)], [(b,f),(c,h),(d,e)]])
    a, b, c, d, e = range(3*g-5, 3*g)
    return rows + [[(a,d),(b,c)], [(b,e),(c,d)], [(b,d),(c,e)], [(d,e)]]


def witness(n):
    if n == 2:
        return [[(0, 1)]]
    g, r = divmod(n, 3)
    base = starting(g) if n != 4 else witness(2)
    if not r:
        return base
    if r == 1 and n != 4:
        return base + [[(base[-1][0][0], n-1)]]
    x, y = n-2, n-1
    u, v = base[0][0]
    return [[(x,y)], [(x,u),(y,v)], [(x,v),(y,u)]] + base


def clique(candidates, k, neighbors):
    while len(candidates) >= k:
        v = candidates.pop()
        if k == 1 or clique(candidates & neighbors[v], k-1, neighbors):
            return True
    return False


def upper(n, b):
    if b == 1:
        return n-1
    if b == 2:
        return (3*n-4)//2
    return {2: 1, 4: 4}.get(n, (5*n-9)//3)


def maximum(n, b):
    if b >= 3:
        return witness(n)
    if b == 1:
        return [[(i,i+1)] for i in range(n-1)]
    rows = [[(0,1)]]
    for i in range(2,n-1,2):
        rows.extend([[(i-2,i),(i-1,i+1)], [(i-2,i+1),(i-1,i)], [(i,i+1)]])
    if n % 2:
        rows.append([(n-2,n-1)])
    return rows


def construct(n, w, b):
    if w >= n-1:
        m = next(i for i in range(2,n+1) if upper(i,b)-i == w-n)
        rows = maximum(m,b)
        for x in range(m,n):
            rows.append([(rows[-1][0][1],x)])
        return rows
    return tree(n-1, w, b)


def tree(m, w, b):
    """Build an m-edge tree with the fewest leaves for span w and cap b."""
    assert 2 <= w <= m <= b*w
    k, r = divmod(w, 2)
    length = min(m, 2*k*b+r)
    extra, prefix = divmod(length-w, 2)
    copies = [1]*k
    for i in reversed(range(k)):
        added = min(extra, b-1)
        copies[i] += added
        extra -= added
    colors = [2]*prefix
    for i, count in enumerate(copies):
        colors.extend([2*i+1, 2*i+2]*count)
    if r:
        colors.append(w)
    assert len(colors) == length
    rows = [[] for _ in range(w)]
    for i, t in enumerate(colors):
        rows[t-1].append((i, i+1))
    for j in range(1, m-length+1):
        rows[-1].append((2*b*(k-1)+2*j, length+j))
    return rows


def verify(n, rows, w, b):
    assert len(rows) == w
    adj = [set() for _ in range(n)]
    spectra = [[] for _ in range(n)]
    for t, row in enumerate(rows, 1):
        assert 1 <= len(row) <= b
        for u, v in row:
            assert 0 <= u < n and 0 <= v < n and u != v and v not in adj[u]
            adj[u].add(v)
            adj[v].add(u)
            spectra[u].append(t)
            spectra[v].append(t)
    for colors in spectra:
        assert colors and colors == list(range(colors[0], colors[-1]+1))
    seen = {0}
    queue = [0]
    for v in queue:
        queue.extend(adj[v] - seen)
        seen.update(adj[v])
    assert len(seen) == n
    assert not clique(set(range(n)), 7, adj)
    return list(map(len, adj))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run Python with assertions enabled')
    for n in range(2, 303):
        bound = Fraction(5*n-9, 3) + (Fraction(4, 3*n) if n % 3 else 0)
        assert upper(n,3) == floor(bound)
        verify(n, witness(n), upper(n,3), 3)
    print('All 301 maximum-span colorings at orders 2 through 302 attain the rounded bound.')
    total = trees = 0
    for n in range(2, 61):
        for b in range(1,n+1):
            lower = 1 if n == 2 else max(2, (n+b-2)//b)
            for w in range(lower, upper(n,b)+1):
                degrees = verify(n, construct(n,w,b), w, b)
                if 2 <= w <= n-1:
                    if w == n-1:
                        degrees = verify(n, tree(n-1,w,b), w, b)
                    assert sum(degrees) == 2*(n-1)
                    assert max(degrees) <= 3
                    expected = max(2, n-b*(w-1)) if w % 2 else 2
                    assert degrees.count(1) == expected
                    trees += 1
                total += 1
    print(f'Checked {total} connected colorings for orders 2 through 60 and caps 1 through n.')
    print(f'Checked leaf counts and degree bounds for {trees} trees at orders 3 through 60.')
