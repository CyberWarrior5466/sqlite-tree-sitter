```sh
# generate rules.txt from parse.sql
mkdir src-sqlite && cd src-sqlite
cp ../../build/parse.sql .
sqlite3 parse.db parse.sql
echo "select txt from rule" | sqlite3 parse.db -list > rules.txt

# install cli
pnpm add -g tree-sitter-cli
mkdir tree-sitter && cd tree-sitter
tree-sitter init # run through setup and ony select node bindings
pnpm approve-builds # select build
pnpm i

# run `example-file`
echo 'hello' > example-file
tree-sitter generate && tree-sitter parse example-file

# run tests
tree-sitter test
# update tests with current parser output
tree-sitter test -u
```

**Todo**:

- [ ] implement qnumber (quoted number)
- [ ] implement comments
- [ ] make STAR in select * not highlighted as operator, only in exprs 1 * 2hg
- [ ] make `t1` in `create table t1(` a function

- [ ] also include type, notnull
- [ ] write more tests
- [ ] adapt official sqlite test suite
- [ ] write textmate grammar and use it in vscode
- [ ] find out how to use tree sitter for syntax highlighting

---

**syntax highlighting**:

- [ ] _@boolean_ is parsed as ID, (identifer)
- [ ] _@comment_ is not parsed
- [ ] _@function_ is parsed as ID LP ("" | expr (COMMA expr)*) RP
    note an app can define additional functions in C using sqlite3_create_function() api
- [x] _@keyword_ is a lot of rules, see `generate_terminals.py`
- [x] _@number_ is parsed as INTEGER | FLOAT | QNUMBER
- [x] _@operator_ is parsed as PLUS | STAR | SLASH | REM | EQ | LE | NE | LSHIFT | LT | GE | RSHIFT | GT | BITAND | BITNOT | BITOR | CONCAT | PTR
    note STAR is not always an operator for example in `select * from table`
- [ ] _@punctuation.bracket_
   I'm not sure if @punctuation.bracket can be "(" | ")" because regex `ID = /[\(\)]/`, does "(" only reference LP or can it include inside of a regex
- [x] _@punctuation.delimiter_ is parsed as COMMA
- [x] _@string_ is parsed as STRING
- [ ] _@string.escape_, double '' in a string is escaped as a single '
- [ ] _@string.regex_ is `regexp('pattern', 'string')` or `'string' REGEXP 'pattern'`
- [ ] _@string.special_ maybe use this for (glob, match, like) patterns
- [ ] _@property_ 
  columnname.0 in create table statements
  ... for select statements
- [x] _@type.builtin_ is parsed as (typetoken)
- [x] _@variable_ is parsed as VARIABLE

---

```example-file.sqlite
select 1 + 1, 's';

create table t1(name text not null) strict;

select * from t1;
```
