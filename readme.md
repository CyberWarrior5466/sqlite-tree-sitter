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

- [ ] also include type, notnull

---

- [ ] write more tests
- [ ] adapt official sqlite test suite
- [ ] implement qnumber (quoted number)
- [ ] write textmate grammar and use it in vscode
- [ ] write a simple node script to autocomplete a create table
- [ ] find out how to use tree sitter for syntax highlighting
