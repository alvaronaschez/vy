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
    """
    """
    buffer: str
    position: int
    length: int

    def __str__(self) -> str:
        return self.buffer[self.position:self.position+self.length]
    
    def __repr__(self) -> str:
        return self.buffer[self.position:self.position+self.length] if self.buffer else '\\0'


SENTINEL = Piece("", 0, 0)


class PieceTable:
    """
    """
    __slots__ = ("original_buffer", "add_buffer", "pieces")

    def __init__(self, original_buffer: str):
        self.original_buffer: str = original_buffer
        self.add_buffer: str = ""
        self.pieces: list[Piece] = [SENTINEL]
        if original_buffer:
            self.pieces.insert(0, Piece(self.original_buffer, 0, len(self.original_buffer)))

    def __str__(self) -> str:
        return "".join((str(piece) for piece in self.pieces))

    def __repr__(self) -> str:
        return "<| " + " | ".join(repr(piece) for piece in self.pieces) + " |>"

    def snapshot(self) -> "PieceTable":
        new = PieceTable(self.original_buffer)
        new.add_buffer = self.add_buffer
        new.pieces = list(self.pieces)
        return new

    def __len__(self) -> int:
        return self.pieces[-1].position + self.pieces[-1].length

    def insert(self, position: int, text: str):
        if position < 0: raise ValueError("position cannot be negative")
        if not text:
            return

        # find the insert position in the piece list
        idx: int = 0                # index of the piece in the piece list
        pos: int = position         # position within the piece
        piece: Piece = SENTINEL     # insertion piece
        for idx, piece in enumerate(self.pieces):
            if pos < piece.length:
                break
            pos -= piece.length

        # if `position` is in between pieces, insert a new piece
        if pos == 0: # insert before piece
            self.add_buffer = self.add_buffer + text
            new_piece = Piece(self.add_buffer, len(self.add_buffer), len(text))
            self.pieces.insert(idx, new_piece)
        # insert inside piece
        else:
            # TODO
            # split piece
            # REVIEW
            p1 = Piece(piece.buffer, piece.position, pos)
            p2 = Piece(piece.buffer, piece.position + pos, piece.length-pos)

            # create new piece
            new_piece = Piece(self.add_buffer, len(self.add_buffer), len(text))
            self.add_buffer = self.add_buffer + text

            # update pieces
            self.pieces = self.pieces[:pos] + [p1, new_piece, p2] + self.pieces[pos+1:]

    def delete(self, position: int, length: int):
        pass
