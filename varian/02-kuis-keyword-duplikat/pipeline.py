#!/usr/bin/env python3
"""Pipeline aturan penamaan, keyword, dan duplikat.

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

KATA_KUNCI = {
    "abstract", "assert", "boolean", "break", "byte", "case", "catch",
    "char", "class", "const", "continue", "default", "do", "double",
    "else", "enum", "extends", "final", "finally", "float", "for",
    "goto", "if", "implements", "import", "instanceof", "int",
    "interface", "long", "native", "new", "package", "private",
    "protected", "public", "return", "short", "static", "strictfp",
    "super", "switch", "synchronized", "this", "throw", "throws",
    "transient", "try", "void", "volatile", "while",
    "true", "false", "null", "_",
}


def buat_parser_dsl():
    return Lark.open("grammar.lark", rel_to=__file__, parser="lalr",
                     start="program")


def baca_perintah(pohon):
    aturan = {}
    cek_kata = set()
    cek_ganda = set()
    for node in pohon.children:
        node = node.children[0]
        if node.data == "aturan":
            jenis = next(str(t) for t in node.children
                         if isinstance(t, Token) and t.type == "JENIS")
            gaya = next(str(t) for t in node.children
                        if isinstance(t, Token) and t.type == "GAYA")
            if jenis in aturan:
                raise ValueError(f"aturan ganda untuk {jenis}")
            aturan[jenis] = gaya
        elif node.data == "larangan_keyword":
            for t in node.children:
                if isinstance(t, Token) and t.type == "JENIS":
                    cek_kata.add(str(t))
        elif node.data == "larangan_duplikat":
            for t in node.children:
                if isinstance(t, Token) and t.type == "JENIS":
                    cek_ganda.add(str(t))
    return aturan, cek_kata, cek_ganda


def buat_parser_java():
    return Parser(Language(tsjava.language()))


def ekstrak(node, hasil, kelas="-"):
    if node.type == "class_declaration":
        nama = node.child_by_field_name("name")
        nama_kelas = nama.text.decode() if nama is not None else kelas
        if nama is not None:
            hasil.append({"baris": nama.start_point[0] + 1, "jenis": "class",
                          "nama": nama.text.decode(), "kelas": nama_kelas})
        for anak in node.named_children:
            ekstrak(anak, hasil, nama_kelas)
        return
    if node.type == "method_declaration":
        nama = node.child_by_field_name("name")
        if nama is not None:
            hasil.append({"baris": nama.start_point[0] + 1, "jenis": "method",
                          "nama": nama.text.decode(), "kelas": kelas})
    elif node.type == "variable_declarator":
        induk = node.parent
        jenis = None
        if induk is not None and induk.type == "field_declaration":
            mods = next((c for c in induk.children if c.type == "modifiers"), None)
            kata = {c.type for c in mods.children} if mods else set()
            jenis = "konstanta" if {"static", "final"} <= kata else "atribut"
        if jenis is not None:
            nama = node.child_by_field_name("name")
            if nama is not None:
                hasil.append({"baris": nama.start_point[0] + 1, "jenis": jenis,
                              "nama": nama.text.decode(), "kelas": kelas})
    for anak in node.named_children:
        ekstrak(anak, hasil, kelas)


def periksa_semua(daftar, aturan, cek_kata, cek_ganda):
    hasil = []
    kemunculan = {}
    for x in daftar:
        alasan = []
        gaya = aturan.get(x["jenis"])
        if gaya is not None and not re.fullmatch(POLA[gaya], x["nama"]):
            alasan.append(f"tidak sesuai {gaya}")
        if x["jenis"] in cek_kata and x["nama"] in KATA_KUNCI:
            alasan.append("kata kunci Java")
        if x["jenis"] in cek_ganda:
            kunci = (x["kelas"], x["nama"])
            kemunculan[kunci] = kemunculan.get(kunci, 0) + 1
            if kemunculan[kunci] > 1:
                alasan.append(f"duplikat di class {x['kelas']}")
        if alasan:
            status = "TIDAK VALID"
            ket = "; ".join(alasan)
        elif gaya is not None:
            status = "VALID"
            ket = ""
        else:
            status = "DILEWATI"
            ket = ""
        hasil.append((x["baris"], x["jenis"], x["nama"], gaya or "-",
                      status, ket))
    return hasil, kemunculan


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
    except UnexpectedInput as e:
        print(f"ERROR aturan DSL baris {e.line} kolom {e.column}")
        print(e.get_context(sumber).rstrip())
        return 2
    try:
        aturan, cek_kata, cek_ganda = baca_perintah(pohon)
    except ValueError as e:
        print("ERROR:", e)
        return 2

    data = jalur_java.read_bytes()
    root = buat_parser_java().parse(data).root_node
    if root.has_error:
        print(f"ERROR: {jalur_java.name} tidak dapat diurai Tree-sitter")
        return 2

    daftar = []
    ekstrak(root, daftar)
    hasil, kemunculan = periksa_semua(daftar, aturan, cek_kata, cek_ganda)

    print("PARSE TREE DSL (LARK)")
    print(pohon.pretty().rstrip())
    print()
    print("TREE-SITTER CST")
    print(root)
    print()
    print(f"{'Baris':<5} | {'Jenis':<9} | {'Nama':<14} | {'Konvensi':<17} | "
          f"{'Status':<11} | Keterangan")
    tidak_valid = 0
    for baris, jenis, nama, gaya, status, ket in hasil:
        if status == "TIDAK VALID":
            tidak_valid += 1
        print(f"{baris:<5} | {jenis:<9} | {nama:<13} | {gaya:<17} | "
              f"{status:<11} | {ket}")
    print()
    duplikat = [f"{kelas}.{nama} ({n}x)"
                for (kelas, nama), n in kemunculan.items() if n > 1]
    if duplikat:
        print("Duplikat:", ", ".join(duplikat))
    print(f"{len(hasil)} identifier, {tidak_valid} tidak valid")
    return 1 if tidak_valid else 0


if __name__ == "__main__":
    sys.exit(main())
