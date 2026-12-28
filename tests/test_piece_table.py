from typing import Any

import hypothesis.strategies as st
from hypothesis.stateful import (RuleBasedStateMachine, initialize, invariant,
                                 rule)

from piece_table import SENTINEL, PieceTable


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
    p.delete(1, 2)
    assert str(p) == "af"

    p = PieceTable("asdfg")
    p.delete(2, 1)
    p.delete(0, 4)
    assert str(p) == ""
    assert p.pieces == [SENTINEL]


def test_delete2():
    pt = PieceTable("001")
    pt.delete(0, 1)
    assert str(pt) == "01"

    pt.delete(0, 1)
    assert str(pt) == "1"


def test_delete3():
    pt = PieceTable("000")
    pt.delete(0, 1)
    assert str(pt) == "00"

    pt.delete(1, 1)
    assert str(pt) == "0"


def test1():
    pt = PieceTable("0")
    pt.insert(0, "0")
    assert str(pt) == "00"

    pt.delete(1, 1)
    assert str(pt) == "0"


class ModelTest(RuleBasedStateMachine):
    # class Config:
    #     max_examples = 200  # default value = 50
    #     stateful_step_cont = 100  # default value = 50

    @initialize(initial=st.text())
    def initialize_table(self, initial: str):
        self.pt = PieceTable(initial)
        self.model = initial

    @invariant()
    def contents_match(self):
        assert str(self.pt) == self.model

    @rule(data=st.data(), text=st.text())
    def insert(self, data: Any, text: str):
        position = data.draw(st.integers(min_value=0, max_value=len(self.model)))
        self.pt.insert(position, text)
        self.model = self.model[:position] + text + self.model[position:]

    @rule(data=st.data())
    def delete(self, data: Any):
        position = data.draw(
            st.integers(min_value=0, max_value=max(0, len(self.model) - 1))
        )

        length = data.draw(
            st.integers(min_value=0, max_value=len(self.model) - position)
        )

        self.pt.delete(position, length)
        self.model = self.model[:position] + self.model[position + length :]


TestPieceTable = ModelTest.TestCase
