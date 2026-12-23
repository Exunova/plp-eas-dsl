#!/usr/bin/env python3
"""Pipeline interpreter aturan penamaan Java.

Adaptasi varian 01 karya Kemal Ardian.

Pemakaian:
    python pipeline.py aturan.dsl contoh.java

Alur:
    1. Lark mem-parsing aturan.dsl menjadi aturan jenis -> konvensi.
    2. Tree-sitter mem-parsing contoh.java, lalu nama deklarasi dikumpulkan.
    3. Setiap nama dicocokkan dengan regex konvensi dari aturannya.

Kode keluar: 0 tanpa error, 1 ada pelanggaran error, 2 aturan atau sumber ERROR.
"""
import re
import sys
from pathlib import Path

import tree_sitter_java as tsjava
from lark import Lark, Token
from lark.exceptions import UnexpectedInput
from tree_sitter import Language, Parser

POLA = {
    "PascalCase": r"[A-Z][A-Za-z0-9]*",
    "camelCase": r"[a-z][A-Za-z0-9]*",
    "snake_case": r"[a-z][a-z0-9]*(?:_[a-z0-9]+)*",
    "UPPER_SNAKE_CASE": r"[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)*",
}


def buat_parser_dsl():
    return Lark.open("grammar.lark", rel_to=__file__, parser="lalr",
                     start="program")


def baca_aturan(pohon):
    aturan = {}
    for node in pohon.children:
        jenis = next(str(t) for t in node.children
                     if isinstance(t, Token) and t.type == "JENIS")
        gaya = next(str(t) for t in node.children
                    if isinstance(t, Token) and t.type == "GAYA")
        if jenis in aturan:
            raise ValueError(f"aturan ganda untuk {jenis}")
        level = next((str(t) for t in node.children
                      if isinstance(t, Token) and t.type == "LEVEL"), "warning")
        aturan[jenis] = (gaya, level)
    return aturan


def buat_parser_java():
    return Parser(Language(tsjava.language()))


def ekstrak(node, hasil):
    if node.type == "class_declaration":
        nama = node.child_by_field_name("name")
        if nama is not None:
            hasil.append((nama.start_point[0] + 1, "class", nama.text.decode()))
    elif node.type == "formal_parameter":
        nama = node.child_by_field_name("name")
        if nama is not None:
            hasil.append((nama.start_point[0] + 1, "parameter", nama.text.decode()))
    elif node.type == "method_declaration":
        nama = node.child_by_field_name("name")
        if nama is not None:
            hasil.append((nama.start_point[0] + 1, "method", nama.text.decode()))
    elif node.type == "variable_declarator":
        induk = node.parent
        jenis = None
        if induk is not None and induk.type == "local_variable_declaration":
            jenis = "local"
        elif induk is not None and induk.type == "field_declaration":
            mods = next((c for c in induk.children if c.type == "modifiers"), None)
            kata = {c.type for c in mods.children} if mods else set()
            jenis = "constant" if {"static", "final"} <= kata else "field"
        if jenis is not None:
            nama = node.child_by_field_name("name")
            if nama is not None:
                hasil.append((nama.start_point[0] + 1, jenis,
                              nama.text.decode()))
    for anak in node.named_children:
        ekstrak(anak, hasil)


def periksa(jenis, nama, aturan):
    gaya, level = aturan.get(jenis, (None, None))
    if gaya is None:
        return "-", "DILEWATI"
    cocok = re.fullmatch(POLA[gaya], nama)
    return gaya, "VALID" if cocok else "TIDAK VALID " + level


def main():
    if len(sys.argv) != 3:
        print("Pemakaian: python pipeline.py aturan.dsl contoh.java")
        return 2
    jalur_aturan = Path(sys.argv[1])
    jalur_java = Path(sys.argv[2])
    if not jalur_aturan.exists():
        print("ERROR: berkas aturan tidak ditemukan:", jalur_aturan)
        return 2
    if not jalur_java.exists():
        print("ERROR: berkas Java tidak ditemukan:", jalur_java)
        return 2

    sumber = jalur_aturan.read_text(encoding="utf-8")
    try:
        pohon = buat_parser_dsl().parse(sumber)
    except UnexpectedInput as e:
        print(f"ERROR aturan DSL baris {e.line} kolom {e.column}")
        print(e.get_context(sumber).rstrip())
        return 2
    try:
        aturan = baca_aturan(pohon)
    except ValueError as e:
        print("ERROR:", e)
        return 2

    data = jalur_java.read_bytes()
    root = buat_parser_java().parse(data).root_node
    if root.has_error:
        print(f"ERROR: {jalur_java.name} tidak dapat diurai Tree-sitter")
        return 2

    hasil = []
    ekstrak(root, hasil)

    print("PARSE TREE DSL (LARK)")
    print(pohon.pretty().rstrip())
    print()
    print("TREE-SITTER CST")
    print(root)
    print()
    print(f"{'Baris':<5} | {'Jenis':<8} | {'Nama':<18} | {'Konvensi':<17} | Status")
    error = 0
    tidak_valid = 0
    for baris, jenis, nama in hasil:
        gaya, status = periksa(jenis, nama, aturan)
        if status.startswith("TIDAK VALID"):
            error += int(status.endswith(" error"))
            tidak_valid += 1
        print(f"{baris:<5} | {jenis:<8} | {nama:<18} | {gaya:<17} | {status}")
    print(f"{len(hasil)} identifier, {tidak_valid} tidak valid, {error} error")
    return 1 if error else 0


if __name__ == "__main__":
    sys.exit(main())
