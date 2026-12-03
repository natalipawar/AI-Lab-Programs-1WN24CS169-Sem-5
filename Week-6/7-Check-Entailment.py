# Checking whether a query is entailed by a propositional knowledge base

from itertools import product

def evaluate(expr, assignment):

    if expr in assignment:
        return assignment[expr]

    op, *args = expr

    if op == 'NOT':
        return not evaluate(args[0], assignment)

    if op == 'AND':
        return all(evaluate(x, assignment) for x in args)

    if op == 'OR':
        return any(evaluate(x, assignment) for x in args)

    if op == 'IMPLIES':
        return not evaluate(args[0], assignment) or evaluate(args[1], assignment)

    if op == 'IFF':
        return evaluate(args[0], assignment) == evaluate(args[1], assignment)


def check_entailment(kb, query):

    symbols = set()

    def extract(expr):
        if isinstance(expr, str):
            symbols.add(expr)
        else:
            for x in expr[1:]:
                extract(x)

    for statement in kb:
        extract(statement)

    extract(query)

    symbols = sorted(symbols)

    for values in product([False, True], repeat=len(symbols)):

        assignment = dict(zip(symbols, values))

        if all(evaluate(stmt, assignment) for stmt in kb):

            if not evaluate(query, assignment):
                print("NOT ENTAILED")
                print("Counterexample:", assignment)
                return

    print("ENTAILED")


# Knowledge Base: R -> W, R
kb = [
    ('IMPLIES', 'R', 'W'),
    'R'
]

# Query
query = 'W'

check_entailment(kb, query)

