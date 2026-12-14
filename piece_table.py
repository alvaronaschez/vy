# from typing import Callable, Iterable, TypeVar
from collections.abc import Callable, Collection
from dataclasses import dataclass
from typing import TypeVar

T = TypeVar("T")


def find_index(iterable: Collection[T], test: Callable[[T], bool]) -> int:
    for i, v in enumerate(iterable):
        if test(v):
            return i
    return len(iterable)


# def find(iterable: Collection[T], test: Callable[[T], bool]) -> T | None:
#     for v in iterable:
#         if test(v):
#             return v
#     return None


@dataclass(slots=True)
class Piece:
    buffer: str
    position: int
    length: int


class PieceTable:
    __slots__ = ("original_buffer", "add_buffer", "pieces")

    def __init__(self, original_buffer: str):
        self.original_buffer: str = original_buffer
        self.add_buffer: str = ""
        self.pieces: list[Piece] = [
            Piece(self.original_buffer, 0, len(self.original_buffer))
        ]

    def snapshot(self) -> "PieceTable":
        new = PieceTable(self.original_buffer)
        new.add_buffer = self.add_buffer
        new.pieces = list(self.pieces)
        return new

    def __len__(self) -> int:
        return self.pieces[-1].position + self.pieces[-1].length

    def insert(self, position: int, text: str):
        if not text:
            return

        # create new piece
        new_piece = Piece(self.add_buffer, len(self.add_buffer), len(text))
        self.add_buffer = self.add_buffer + text

        piece_idx = find_index(self.pieces, lambda p: position <= p.position + p.length)
        piece: Piece | None = (
            self.pieces[piece_idx] if piece_idx < len(self.pieces) else None
        )
        # piece: Piece | None = find(self.pieces, lambda p: position <= p.position + p.length)
        if not piece:
            assert position == self.pieces[-1].position + self.pieces[-1].length

        # TODO
        # if `position` is in between pieces, insert a new piece
        if not piece or position - piece.position == 0:
            pass
        # if `position` is at the last position of a piece, append to add_buffer and increase lenght of the piece
        elif position - piece.position == piece.length - 1:
            pass
        # if `position` is inside a piece, split the piece in two, add a new piece
        else:
            pass

    def delete(self, position: int, length: int):
        pass
