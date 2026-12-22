#!/usr/bin/env python3
"""Pipeline interpreter aturan penamaan Java dengan banyak jenis deklarasi.

Nama  : Kemal Ardian
NIM   : 251524053
Kelas : 2B

Pemakaian:
    python pipeline.py aturan.dsl contoh.java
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

JENIS_SIMPUL = {
    "class_declaration": "class",
    "interface_declaration": "interface",
    "enum_declaration": "enum",
    "record_declaration": "record",
    "annotation_type_declaration": "annotation",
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
        aturan[jenis] = gaya
    return aturan


def buat_parser_java():
    return Parser(Language(tsjava.language()))


def tambah(hasil, jenis, nama):
    if nama is not None:
        hasil.append((nama.start_point[0] + 1, jenis, nama.text.decode()))


def ekstrak(node, hasil):
    if node.type in JENIS_SIMPUL:
        tambah(hasil, JENIS_SIMPUL[node.type], node.child_by_field_name("name"))
    elif node.type == "enum_constant":
        tambah(hasil, "enum_constant", node.child_by_field_name("name"))
    elif node.type == "method_declaration":
        tambah(hasil, "method", node.child_by_field_name("name"))
    elif node.type == "constructor_declaration":
        tambah(hasil, "constructor", node.child_by_field_name("name"))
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
            tambah(hasil, jenis, node.child_by_field_name("name"))
    elif node.type == "formal_parameter":
        tambah(hasil, "parameter", node.child_by_field_name("name"))
    elif node.type == "type_parameter":
        nama = next((c for c in node.named_children
                     if c.type == "type_identifier"), None)
        tambah(hasil, "type_parameter", nama)
    for anak in node.named_children:
        ekstrak(anak, hasil)


def main():
    if len(sys.argv) != 3:
        print("Pemakaian: python pipeline.py aturan.dsl contoh.java")
        return 2
    jalur_aturan = Path(sys.argv[1])
    jalur_java = Path(sys.argv[2])
    if not jalur_aturan.exists() or not jalur_java.exists():
        print("ERROR: berkas aturan atau Java tidak ditemukan")
        return 2

    sumber = jalur_aturan.read_text(encoding="utf-8")
    try:
        pohon = buat_parser_dsl().parse(sumber)
        aturan = baca_aturan(pohon)
    except UnexpectedInput as e:
        print(f"ERROR aturan DSL baris {e.line} kolom {e.column}")
        print(e.get_context(sumber).rstrip())
        return 2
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
    print(f"{'Baris':<5} | {'Jenis':<14} | {'Nama':<16} | {'Konvensi':<17} | Status")
    tidak_valid = 0
    for baris, jenis, nama in hasil:
        gaya = aturan.get(jenis)
        if gaya is None:
            label, status = "-", "DILEWATI"
        else:
            label = gaya
            status = "VALID" if re.fullmatch(POLA[gaya], nama) else "TIDAK VALID"
        if status == "TIDAK VALID":
            tidak_valid += 1
        print(f"{baris:<5} | {jenis:<14} | {nama:<16} | {label:<17} | {status}")
    print(f"{len(hasil)} identifier, {tidak_valid} tidak valid")
    return 1 if tidak_valid else 0


if __name__ == "__main__":
    sys.exit(main())
