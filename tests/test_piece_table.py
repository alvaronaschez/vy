# from ../src/piece_table import PieceTable
from piece_table import PieceTable, SENTINEL


def test_empty():
    p = PieceTable("")
    assert str(p) == ""


def test_not_empty():
    p = PieceTable("foobar")
    assert str(p) == "foobar"


def test_add():
    p = PieceTable("foo")
    p.insert(3, "bar")
    assert str(p) == "foobar"

    p = PieceTable("foo")
    p.insert(0, "bar")
    assert str(p) == "barfoo"

    p = PieceTable("foo")
    p.insert(1, "bar")
    assert str(p) == "fbaroo"


def test_delete():
    p = PieceTable("asdf")
    p.delete(0, 4)
    assert str(p) == ""
    assert p.pieces == [SENTINEL]

    p = PieceTable("asdf")
    p.delete(1,2)
    assert str(p) == "af"

    p = PieceTable("asdfg")
    p.delete(2, 1)
    p.delete(0, 4)
    assert str(p) == ""
    assert p.pieces == [SENTINEL]
