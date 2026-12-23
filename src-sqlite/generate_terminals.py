import sqlite3

terminals = {
    # keywords
    # SEE: https://www2.sqlite.org/hlr40000.html
    "CTIME_KW": "/current_date|current_time|current_stamp/i",
    "JOIN_KW": "/cross|full|inner|left|natural|outer|right/i",
    "LIKE_KW": "/glob|like|regexp/i",
    "COLUMNKW": "/column/i",
    "AUTOINCR": "/autoincrement/i",
    #
    # symbols
    "MINUS": '"-"',
    "LP": '"("',
    "RP": '")"',
    "SEMI": '";"',
    "PLUS": '"+"',
    "STAR": '"*"',
    "SLASH": '"/"',
    "REM": '"%"',
    "EQ": '"/=|==/"',
    "LE": '"<="',
    "NE": '"/!=|<>/"',
    "LSHIFT": '"<<"',
    "LT": '"<"',
    "GE": '">:() =>"',
    "RSHIFT": '">>"',
    "GT": '">"',
    "COMMA": '","',
    "BITAND": '"&"',
    "BITNOT": '"~"',
    "BITOR": '"|"',
    "CONCAT": '"||"',
    "DOT": '"."',
    "PTR": "/->|->>/",
    "ANY": "/.*/",
    #
    # types
    "BLOB": r"/[xX]'[0-9a-fA-F]*'/",
    # integer can be in hex form
    "INTEGER": r"/[+-]?(?:\d+|0[xX][0-9a-fA-F]+)/",
    "STRING": r"/'(?:[^']|'')*'/",
    # float can be 1. .1 1.1 with optional exponent
    # '1' is invalid as its an integer, unless followed by required exponent
    "FLOAT": r"/(?:\d+\.|\.\d+|\d+\.\d+)(?:[eE][+-]?\d+)?|\d+[eE][+-]?\d+/",
    # quoted number is an int or float that contains a digit seperator '_'
    # digits : /\d+_[\d_]*\d/
    # hexa : /0[xX][0-9a-fA-F]+_[_0-9a-fA-F]*[0-9a-fA-F]/
    # float can be:
    # 1_1. (\d+|\d_[\d_]*\d).
    # .1_1
    # 1_1.1_1
    # ... TODO, for now just digits
    "QNUMBER": r"/\d+_[\d_]*\d/",
    # SEE:
    # - https://www.sqlite.org/lang_expr.html#parameters
    # - https://www.sqlite.org/c3ref/bind_blob.html
    # TODO: make $AAAA also supports "::" and a suffix enclosed in "()"
    "VARIABLE": r"/\?(?:[1-9]\d*)?|[:@$]\w+/",
    # identifer, can alphanumeric that begins with alphabetic
    # can include spacecs if surrounded with [], "", ``
    "ID": r'/[_a-zA-Z][\w$]*|\[[^\]]*\]|"(?:[^"]|"")*"|`(?:[^`]|``)*`/',
}


def generate_gramar(cu: sqlite3.Cursor):
    name: str
    for (name,) in cu:
        terminals[name] = f"/{name.lower()}/i"

    for term, rhs in terminals.items():
        print(f"{term}: () => {rhs},")


def generate_highlights(cu: sqlite3.Cursor):
    name: str
    for (name,) in cu:
        print(f"({name}) @keyword")

    print("""(CTIME_KW) @keyword
(JOIN_KW) @keyword
(LIKE_KW) @keyword
(COLUMNKW) @keyword
(AUTOINCR) @keyword
(STRING) @string
(VARIABLE) @variable
(COMMA) @punctuation.delimiter
(SEMI) @punctuation
[(LP) (RP)] @punctuation.bracket
[(INTEGER) (FLOAT) (QNUMBER)] @number
[
    (PLUS)
    (STAR)
    (SLASH)
    (REM)
    (EQ)
    (LE)
    (NE)
    (LSHIFT)
    (LT)
    (GE)
    (RSHIFT)
    (GT)
    (BITAND)
    (BITNOT)
    (BITOR)
    (CONCAT)
    (PTR)
    ] @operator

(typetoken) @type.builtin
(columnname (nm) @property)
""")


if __name__ == "__main__":
    db = sqlite3.connect("src-sqlite/parse.db")

    terminals_str = ",".join(f"'{key}'" for key in terminals)
    cu = db.execute(f"""
        select name from symbol
        where isterminal
            and name not in ({terminals_str})
            and id in (select sym from rulerhs)
    """)

    # generate_gramar(cu)
    generate_highlights(cu)
