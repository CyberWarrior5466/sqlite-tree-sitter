/**
 * @file Sqlite grammar for tree-sitter
 * @author Ali Saleem
 * @license MIT
 */

/// <reference types="tree-sitter-cli/dsl" />
// @ts-check

export default grammar({
  name: "sqlite",

  rules: {
    // TODO: add the actual grammar rules
    source_file: ($) => $.oneselect,
    oneselect: ($) => seq(/select/i, optional($.distinct), $.selcollist, optional($.from)),
    distinct: () => choice(/distinct/i, /all/i),

    selcollist: ($) =>
      seq(
        optional($.sclp),
        choice(seq($.expr, optional($.as)), seq(optional(seq($.nm, ".")), "*")),
      ),
    sclp: ($) => seq($.selcollist, ","),
    expr: () => "TODO",
    as: ($) => choice(seq("as", $.nm), choice("id", "string")),
    nm: () => choice("id", "indexed", "join_kw", "string"),

    from: ($) => seq(/from/i, $.seltablist),
    seltablist: ($) => seq($.nm, optional($.dbnm)),
    dbnm: ($) => seq(".", $.nm)
  },
});
