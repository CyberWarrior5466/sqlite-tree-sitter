(EXPLAIN) @keyword
(QUERY) @keyword
(PLAN) @keyword
(BEGIN) @keyword
(TRANSACTION) @keyword
(DEFERRED) @keyword
(IMMEDIATE) @keyword
(EXCLUSIVE) @keyword
(COMMIT) @keyword
(END) @keyword
(ROLLBACK) @keyword
(SAVEPOINT) @keyword
(RELEASE) @keyword
(TO) @keyword
(TABLE) @keyword
(CREATE) @keyword
(IF) @keyword
(NOT) @keyword
(EXISTS) @keyword
(TEMP) @keyword
(AS) @keyword
(WITHOUT) @keyword
(ABORT) @keyword
(ACTION) @keyword
(AFTER) @keyword
(ANALYZE) @keyword
(ASC) @keyword
(ATTACH) @keyword
(BEFORE) @keyword
(BY) @keyword
(CASCADE) @keyword
(CAST) @keyword
(CONFLICT) @keyword
(DATABASE) @keyword
(DESC) @keyword
(DETACH) @keyword
(EACH) @keyword
(FAIL) @keyword
(OR) @keyword
(AND) @keyword
(IS) @keyword
(MATCH) @keyword
(BETWEEN) @keyword
(IN) @keyword
(ISNULL) @keyword
(NOTNULL) @keyword
(ESCAPE) @keyword
(DO) @keyword
(FOR) @keyword
(IGNORE) @keyword
(INITIALLY) @keyword
(INSTEAD) @keyword
(NO) @keyword
(KEY) @keyword
(OF) @keyword
(OFFSET) @keyword
(PRAGMA) @keyword
(RAISE) @keyword
(RECURSIVE) @keyword
(REPLACE) @keyword
(RESTRICT) @keyword
(ROW) @keyword
(ROWS) @keyword
(TRIGGER) @keyword
(VACUUM) @keyword
(VIEW) @keyword
(VIRTUAL) @keyword
(WITH) @keyword
(NULLS) @keyword
(FIRST) @keyword
(LAST) @keyword
(CURRENT) @keyword
(FOLLOWING) @keyword
(PARTITION) @keyword
(PRECEDING) @keyword
(RANGE) @keyword
(UNBOUNDED) @keyword
(EXCLUDE) @keyword
(GROUPS) @keyword
(OTHERS) @keyword
(TIES) @keyword
(GENERATED) @keyword
(ALWAYS) @keyword
(MATERIALIZED) @keyword
(REINDEX) @keyword
(RENAME) @keyword
(COLLATE) @keyword
(ON) @keyword
(INDEXED) @keyword
(CONSTRAINT) @keyword
(DEFAULT) @keyword
(NULL) @keyword
(PRIMARY) @keyword
(UNIQUE) @keyword
(CHECK) @keyword
(REFERENCES) @keyword
(INSERT) @keyword
(DELETE) @keyword
(UPDATE) @keyword
(SET) @keyword
(DEFERRABLE) @keyword
(FOREIGN) @keyword
(DROP) @keyword
(UNION) @keyword
(ALL) @keyword
(EXCEPT) @keyword
(INTERSECT) @keyword
(SELECT) @keyword
(VALUES) @keyword
(DISTINCT) @keyword
(FROM) @keyword
(JOIN) @keyword
(USING) @keyword
(ORDER) @keyword
(GROUP) @keyword
(HAVING) @keyword
(LIMIT) @keyword
(WHERE) @keyword
(RETURNING) @keyword
(INTO) @keyword
(NOTHING) @keyword
(CASE) @keyword
(WHEN) @keyword
(THEN) @keyword
(ELSE) @keyword
(INDEX) @keyword
(ALTER) @keyword
(ADD) @keyword
(WINDOW) @keyword
(OVER) @keyword
(FILTER) @keyword
(CTIME_KW) @keyword
(JOIN_KW) @keyword
(LIKE_KW) @keyword
(COLUMNKW) @keyword
(AUTOINCR) @keyword
(STRING) @string
(VARIABLE) @variable
(SEMI) @punctuation
(COMMA) @punctuation.delimiter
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

(columnname (nm) @property)
(typetoken) @type.builtin
