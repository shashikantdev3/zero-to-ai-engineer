"""Zero to AI Engineer · RAG and Vector Search · Part 20 of 26
Slide: Validator part three: tables and limit
Run: python 03_validator_part_three_tables_and_limit.py
"""
# Corrected after the video. The part README says what changed and why.
# Note: this is a fragment from the slide. It uses names set up in the files before it (FUNCS, VIEWS, exp, parse_one),
# so its functions stop with NameError when you call them on their own.
def check(sql: str) -> str:
    tree = parse_one(sql)
    found = tree.find_all(exp.Table)
    tables = {(t.db, t.name) for t in found}
    if not tables or not tables <= VIEWS:
        raise ValueError(f"tables: {tables}")
    for f in tree.find_all(exp.Func):
        if not isinstance(f, FUNCS):
            raise ValueError(f"function: {f}")
    old = tree.args.get("limit")
    n = old.text("expression") if old else 1000
    tree = tree.limit(min(int(n), 1000))
    return tree.sql("postgres")
