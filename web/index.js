// @ts-check

import { Language, Parser, Node } from "web-tree-sitter";
import { strict as assert } from "node:assert";

if (import.meta.main) {
  await Parser.init();
  const parser = new Parser();
  const sqlite = await Language.load("tree-sitter-sqlite.wasm");
  parser.setLanguage(sqlite);

  const src = `
      create table person(
        id integer primary key,
        name text not null,
        isVip integer not null
      ) strict;
      explain select 1;
  `;
  for (const column of get_create_table_columns(parser, src)) {
    console.log(column);
  }
}

/** @param {Parser} parser @param {string} src*/
function* get_create_table_columns(parser, src) {
  const tree = parser.parse(src);

  if (tree === null) {
    throw new Error();
  }

  const create_table_args_children =
    tree.rootNode.descendantsOfType("create_table_args")[0].children;

  assert.strictEqual(create_table_args_children[0].type, "LP");
  assert.strictEqual(create_table_args_children[2].type, "RP");

  const columnlist = create_table_args_children[1];
  for (const column_name of each_columnlist(columnlist)) {
    yield column_name;
  }
}

/** @param {Node} columnlist @returns {Iterable<string>} */
function* each_columnlist(columnlist) {
  const cl = columnlist.children;
  if (
    cl.length === 3 &&
    cl[0].type === "columnlist" &&
    cl[1].type === "COMMA" &&
    cl[2].type === "columnname"
  ) {
    if (cl[2].firstChild === null) {
      throw new Error();
    }
    yield cl[2].firstChild.text;
    yield* each_columnlist(cl[0]);
  } else if (cl.length === 1 && cl[0].type === "columnname") {
    if (cl[0].firstChild === null) {
      throw Error();
    }
    yield cl[0].firstChild.text;
  } else {
    throw new Error();
  }
}
