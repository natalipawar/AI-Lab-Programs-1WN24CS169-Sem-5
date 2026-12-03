# Proving a query using resolution in propositional logic

def resolve(c1, c2):

    resolvents = set()

    for literal in c1:
        opposite = literal[1:] if literal.startswith('~') else '~' + literal

        if opposite in c2:
            result = (c1 - {literal}) | (c2 - {opposite})

            # Remove tautological clauses
            if not any(
                (x[1:] if x.startswith('~') else '~' + x) in result
                for x in result
            ):
                resolvents.add(frozenset(result))

    return resolvents


def resolution_prove(kb, query):

    clauses = set(frozenset(c) for c in kb)

    # Add negation of query
    clauses.add(frozenset({'~' + query}))

    while True:

        new_clauses = set()
        clause_list = list(clauses)

        for i in range(len(clause_list)):
            for j in range(i + 1, len(clause_list)):

                resolvents = resolve(
                    clause_list[i],
                    clause_list[j]
                )

                if frozenset() in resolvents:
                    print("PROVED")
                    return

                new_clauses.update(resolvents)

        new_clauses -= clauses

        if not new_clauses:
            print("NOT PROVED")
            return

        clauses.update(new_clauses)


# Knowledge Base: R -> W, W -> G, R
# CNF: (~R OR W), (~W OR G), R

kb = [
    {'~R', 'W'},
    {'~W', 'G'},
    {'R'}
]

query = 'G'

resolution_prove(kb, query)

