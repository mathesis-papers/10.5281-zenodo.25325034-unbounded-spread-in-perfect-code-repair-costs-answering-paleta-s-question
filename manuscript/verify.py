from itertools import combinations, product


def graph(degree, count):
    order = (degree + 1) * count
    blocks = tuple(tuple(range(index * (degree - 1), (index + 1) * (degree - 1))) for index in range(count))
    bridges = tuple(range((degree - 1) * count, degree * count)), tuple(range(degree * count, order))
    edges = set()
    for index, block in enumerate(blocks):
        edges.update(combinations(block, 2))
        edges.update((vertex, bridges[0][index]) for vertex in block)
        edges.update((vertex, bridges[1][(index - 1) % count]) for vertex in block)
        edges.add((bridges[0][index], bridges[1][index]))
    return order, blocks, bridges, edges


def mask(vertices):
    return sum(1 << vertex for vertex in vertices)


def perfect_codes(order, edges, absent=()):
    hoods = [1 << vertex for vertex in range(order)]
    for left, right in edges:
        hoods[left] |= 1 << right
        hoods[right] |= 1 << left
    universe = (1 << order) - 1 - mask(absent)
    containing = [[(1 << center, hood) for center, hood in enumerate(hoods) if universe & (1 << center) and hood & (1 << vertex)] for vertex in range(order)]

    def cover(remaining, code):
        if not remaining:
            yield code
            return
        vertex = (remaining & -remaining).bit_length() - 1
        for center, hood in containing[vertex]:
            if remaining & hood == hood:
                yield from cover(remaining ^ hood, code | center)

    return set(cover(universe, 0))


def worst_cost(order, edges, codes, failure_sets):
    worst = dict.fromkeys(codes, 0)
    cases = 0
    for failures in failure_sets:
        cases += 1
        survivors = perfect_codes(order, edges - set(failures))
        forbidden = mask(set().union(*map(set, failures)))
        assert survivors and survivors == {code for code in codes if not code & forbidden}
        for code in codes:
            worst[code] = max(worst[code], min((code ^ repair).bit_count() for repair in survivors))
    return worst, cases


def verify_single():
    graphs, deletions, costs = 0, 0, 0
    for degree, count in product(range(2, 8), range(1, 5)):
        order, blocks, bridges, edges = graph(degree, count)
        codes = perfect_codes(order, edges)
        connector_codes = {mask(bridge) for bridge in bridges}
        assert codes == connector_codes | {mask(choices) for choices in product(*blocks)}
        worst, cases = worst_cost(order, edges, codes, ((edge,) for edge in sorted(edges)))
        assert all(value == (2 * count if code in connector_codes or degree < 4 else 2) for code, value in worst.items())
        graphs += 1
        deletions += cases
        costs += cases * len(codes)
    print(f'Single-edge deletions: degrees 2–7 and k=1–4; {graphs} graphs, {deletions} deletions, {costs} initial-code costs.')


def verify_quartic():
    pairs, pair_costs, insertions, vertex_deletions = 0, 0, 0, 0
    for count in range(1, 5):
        order, blocks, bridges, edges = graph(4, count)
        codes = perfect_codes(order, edges)
        connector_codes = {mask(bridge) for bridge in bridges}
        worst, cases = worst_cost(order, edges, codes, combinations(sorted(edges), 2))
        assert set(worst.values()) == {2 * count}
        pairs += cases
        pair_costs += cases * len(codes)
        first, second, third = blocks[0]
        assert not perfect_codes(order, edges - {(first, second), (first, third), (bridges[0][0], bridges[1][0])})
        insertion_worst = dict.fromkeys(codes, 0)
        for edge in sorted(set(combinations(range(order), 2)) - edges):
            survivors = perfect_codes(order, edges | {edge})
            assert survivors and survivors == {code for code in codes if not code & mask(edge)}
            for code in codes:
                value = min((code ^ repair).bit_count() for repair in survivors)
                insertion_worst[code] = max(insertion_worst[code], value)
            insertions += 1
        if count > 1:
            assert all(value == (2*count if code in connector_codes else 4) for code, value in insertion_worst.items())
        for vertex in range(order):
            survivors = perfect_codes(order, {edge for edge in edges if vertex not in edge}, (vertex,))
            assert survivors and survivors == {code for code in codes if not code & (1 << vertex)}
            for code in codes:
                value = min(((code & ~(1 << vertex)) ^ repair).bit_count() for repair in survivors)
                expected = (2 * count - 1 if code in connector_codes else 1) if code & (1 << vertex) else 0
                assert value == expected
            vertex_deletions += 1
    print(f'Two-edge deletions in degree four: k=1–4; {pairs} deletion pairs, {pair_costs} initial-code costs.')
    print(f'One irreparable three-edge deletion in each quartic graph, k=1–4.')
    print(f'Quartic graphs, k=1–4: {insertions} single-edge insertions and {vertex_deletions} single-vertex deletions.')


verify_single()
verify_quartic()
