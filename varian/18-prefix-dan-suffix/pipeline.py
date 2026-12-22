#!/usr/bin/env python3
"""Pipeline interpreter aturan penamaan Java: larangan awalan field dan akhiran class.

Nama  : Kemal Ardian
NIM   : 251524053
Kelas : 2B

Pemakaian:
    python pipeline.py aturan.dsl contoh.java

Kode keluar: 0 semua valid, 1 ada yang tidak valid, 2 aturan atau sumber ERROR.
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


def baca_perintah(pohon):
    aturan = {}
    cek_prefix = []
    cek_suffix = []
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
        elif node.data in ("larangan_prefix", "larangan_suffix"):
            teks = next(str(t) for t in node.children
                         if isinstance(t, Token) and t.type == "STRING")
            jenis = next(str(t) for t in node.children
                         if isinstance(t, Token) and t.type == "JENIS")
            pasangan = (teks.strip('"'), jenis)
            if node.data == "larangan_prefix":
                cek_prefix.append(pasangan)
            else:
                cek_suffix.append(pasangan)
    return aturan, cek_prefix, cek_suffix


def buat_parser_java():
    return Parser(Language(tsjava.language()))


def ekstrak(node, hasil):
    if node.type == "class_declaration":
        nama = node.child_by_field_name("name")
        if nama is not None:
            hasil.append({"baris": nama.start_point[0] + 1, "jenis": "class",
                          "nama": nama.text.decode()})
    elif node.type == "method_declaration":
        nama = node.child_by_field_name("name")
        if nama is not None:
            hasil.append({"baris": nama.start_point[0] + 1, "jenis": "method",
                          "nama": nama.text.decode()})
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
                hasil.append({"baris": nama.start_point[0] + 1, "jenis": jenis,
                              "nama": nama.text.decode()})
    for anak in node.named_children:
        ekstrak(anak, hasil)


def periksa_semua(daftar, aturan, cek_prefix, cek_suffix):
    hasil = []
    for x in daftar:
        alasan = []
        gaya = aturan.get(x["jenis"])
        if gaya is not None and not re.fullmatch(POLA[gaya], x["nama"]):
            alasan.append(f"tidak sesuai {gaya}")
        for teks, jenis in cek_prefix:
            if x["jenis"] == jenis and x["nama"].startswith(teks):
                alasan.append(f"awalan {teks}")
        for teks, jenis in cek_suffix:
            if x["jenis"] == jenis and x["nama"].endswith(teks):
                alasan.append(f"akhiran {teks}")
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
    return hasil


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
        aturan, cek_prefix, cek_suffix = baca_perintah(pohon)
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

    daftar = []
    ekstrak(root, daftar)
    hasil = periksa_semua(daftar, aturan, cek_prefix, cek_suffix)

    print("PARSE TREE DSL (LARK)")
    print(pohon.pretty().rstrip())
    print()
    print("TREE-SITTER CST")
    print(root)
    print()
    print(f"{'Baris':<5} | {'Jenis':<6} | {'Nama':<18} | "
          f"{'Konvensi':<17} | {'Status':<11} | Keterangan")
    tidak_valid = 0
    for baris, jenis, nama, gaya, status, ket in hasil:
        if status == "TIDAK VALID":
            tidak_valid += 1
        print(f"{baris:<5} | {jenis:<6} | {nama:<18} | "
              f"{gaya:<17} | {status:<11} | {ket}")
    print()
    print(f"{len(hasil)} identifier, {tidak_valid} tidak valid")
    return 1 if tidak_valid else 0


if __name__ == "__main__":
    sys.exit(main())
