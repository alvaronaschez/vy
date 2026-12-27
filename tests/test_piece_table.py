#from ../src/piece_table import PieceTable
from piece_table import PieceTable


def test_empty():
    p = PieceTable("")
    # print(repr(p))
    assert str(p) == ""

def test_not_empty():
    p = PieceTable("foobar")
    # print(repr(p))
    assert str(p) == "foobar"

def test_add():
    p = PieceTable("foo")
    p.insert(3, "bar")
    # print('Hola')
    print(repr(p))
    # print(p.add_buffer)
    print(p.pieces)
    print(p.add_buffer)
    # #assert str(p) == "foobar"
