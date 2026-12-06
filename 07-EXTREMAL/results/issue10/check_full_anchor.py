"""Independent m=2 core test for a fixed threefold doubled letter (integer 0)."""
from itertools import combinations, combinations_with_replacement, permutations, product


ROLES = tuple(permutations(range(3)))


def words_for_row(row, roles, types):
    bins = [[], [], []]
    for letter, (role, typ) in enumerate(zip(roles, types), start=1):
        count = 1 + (typ is not None and typ != row)
        bins[role[row]].extend([letter] * count)
    choices = [sorted(set(permutations(part))) for part in bins]
    for before, middle, after in product(*choices):
        yield before + (0,) + middle + (0,) + after


def check(e, d):
    types = [None] * (e - 1 - sum(d))
    choices = [combinations_with_replacement(ROLES, len(types))]
    for row, count in enumerate(d):
        types.extend([row] * count)
        choices.append(combinations_with_replacement(
            tuple(role for role in ROLES if role[row] == 1), count))
    checked = 0
    for groups in product(*choices):
        roles = sum(groups, ())
        checked += 1
        rows = [[(w, set(combinations(w, 3))) for w in words_for_row(i, roles, types)]
                for i in range(3)]
        rows.sort(key=len)
        for a, u in rows[0]:
            for b, v in rows[1]:
                if not u.isdisjoint(v):
                    continue
                if any(outputs.isdisjoint(u) and outputs.isdisjoint(v) for _, outputs in rows[2]):
                    return True, checked
    return False, checked


if __name__ == '__main__':
    for e, d in [(3,(0,1,1)),(4,(0,0,2)),(4,(0,1,1)),
                 (5,(0,0,1)),(6,(0,0,0))]:
        present, assignments = check(e, d)
        print(f'e={e}, d={d}: exists={present}, assignments={assignments}', flush=True)
        if present:
            raise RuntimeError('Unexpected compatible profile')
