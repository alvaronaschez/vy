from dataclasses import dataclass
from enum import Enum, auto


class Buffer(Enum):
    ORIGINAL = auto()
    ADD = auto()


@dataclass(slots=True)
class Piece:
    """ """

    buffer: Buffer
    position: int
    length: int


SENTINEL = Piece(Buffer.ADD, 0, 0)


class PieceTable:
    """ """

    __slots__ = ("original_buffer", "add_buffer", "pieces", "SENTINEL_PIECE")

    def __init__(self, original_buffer: str):
        self.original_buffer: str = original_buffer
        self.add_buffer: str = ""
        self.pieces: list[Piece] = [SENTINEL]
        if original_buffer:
            self.pieces.insert(0, Piece(Buffer.ORIGINAL, 0, len(self.original_buffer)))

    def __str__(self) -> str:
        def piece_to_str(p: Piece) -> str:
            buffer = (
                self.original_buffer if p.buffer == Buffer.ORIGINAL else self.add_buffer
            )
            return buffer[p.position : p.position + p.length]

        return "".join((piece_to_str(piece) for piece in self.pieces))

    def __repr__(self) -> str:
        def piece_repr(p: Piece) -> str:
            buffer = (
                self.original_buffer if p.buffer == Buffer.ORIGINAL else self.add_buffer
            )
            return buffer[p.position : p.position + p.length] if p.buffer else "\\0"

        return "<| " + " | ".join(piece_repr(piece) for piece in self.pieces) + " |>"

    def snapshot(self) -> "PieceTable":
        new = PieceTable(self.original_buffer)
        new.add_buffer = self.add_buffer
        new.pieces = list(self.pieces)
        return new

    def __len__(self) -> int:
        return self.pieces[-1].position + self.pieces[-1].length

    def insert(self, position: int, text: str):
        if position < 0:
            raise ValueError("position cannot be negative")
        if not text:
            return

        # find the insert position in the piece list
        idx: int = 0  # index of the piece in the piece list
        pos: int = position  # position within the piece
        piece: Piece = SENTINEL  # insertion piece
        for idx, piece in enumerate(self.pieces):
            if pos < piece.length:
                break
            pos -= piece.length

        # if `position` is in between pieces, insert a new piece
        if pos == 0:  # insert before piece
            new_piece = Piece(Buffer.ADD, len(self.add_buffer), len(text))
            self.add_buffer = self.add_buffer + text
            self.pieces.insert(idx, new_piece)
        # insert inside piece
        else:
            # TODO
            # split piece
            # REVIEW
            p1 = Piece(piece.buffer, piece.position, pos)
            p2 = Piece(piece.buffer, piece.position + pos, piece.length - pos)

            # create new piece
            new_piece = Piece(Buffer.ADD, len(self.add_buffer), len(text))
            self.add_buffer = self.add_buffer + text

            # update pieces
            self.pieces = (
                self.pieces[:idx] + [p1, new_piece, p2] + self.pieces[idx + 1 :]
            )

    def delete(self, position: int, length: int):
        pass
