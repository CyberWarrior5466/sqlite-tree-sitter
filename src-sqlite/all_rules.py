import sqlite3
from collections import defaultdict

if __name__ == "__main__":
    db = sqlite3.connect("src-sqlite/parse.db")

    cu = db.execute("""
        select rulerhs.ruleid, symbol2.name, pos, symbol.name from rulerhs
        inner join symbol on rulerhs.sym = symbol.id
        inner join rule on rulerhs.ruleid = rule.ruleid
        inner join symbol as symbol2 on symbol2.id = rule.lhs
    """)

    dict_: defaultdict[str, list[list[list[str]]]] = defaultdict(list)
    lhs_to_ruleid: defaultdict[str, list[int]] = defaultdict(list)

    for ruleid, lhs_name, pos, name in cu:
        # is this lhs_name for a new ruleid
        if ruleid in lhs_to_ruleid[lhs_name]:
            idx = lhs_to_ruleid[lhs_name].index(ruleid)
        else:
            dict_[lhs_name].append([])
            lhs_to_ruleid[lhs_name].append(ruleid)
            idx = len(lhs_to_ruleid[lhs_name]) - 1

        if pos < len(dict_[lhs_name][idx]):
            dict_[lhs_name][idx][pos].append(name)
        else:
            dict_[lhs_name][idx].append([name])

    # find emptys
    emptys: set[str] = set()
    for lhs in lhs_to_ruleid:
        cu = db.execute(
            """
            select ruleid from (
                select ruleid from rule where lhs = (
                    select id from symbol where name = ?
                )
            ) where ruleid not in (select ruleid from rulerhs)
        """,
            (lhs,),
        )

        if any(cu):
            emptys.add(lhs)

    def maybe_optional(s: str):
        return f"optional({s})" if s[2:] in emptys else s

    # build grammar.js
    out = ""
    for lhs_name in dict_:
        out += f"{lhs_name}: ($) => "

        if len(dict_[lhs_name]) > 1:
            out += "choice("

        for i, rule in enumerate(dict_[lhs_name]):
            if len(rule) > 1:
                out += "seq("

            for j, options in enumerate(rule):
                if len(options) == 1:
                    out += maybe_optional(f"$.{options[0]}")
                else:
                    out += f"choice({', '.join([maybe_optional(f'$.{o}') for o in options])})"

                if len(rule) > 1 and j < len(rule) - 1:
                    out += ", "

            if len(rule) > 1:
                out += ")"

            # if not the last element in dict_[lhs_name]
            out += ", "

        if len(dict_[lhs_name]) > 1:
            out += "),\n"

    print(out)
