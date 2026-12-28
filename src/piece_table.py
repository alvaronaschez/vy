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
            return buffer[p.position : p.position + p.length] if p is not SENTINEL else "\\0"

        return "<| " + " | ".join(piece_repr(piece) for piece in self.pieces) + " |>"
    # def __repr__(self) -> str:
    #     return "<| " + " | ".join(repr(piece) for piece in self.pieces) + " |>"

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
        if length == 0:
            return
        if length < 0:
            raise ValueError("length must be a positive integer")

        # find the starting deletion position in the piece list
        idx0: int = 0  # index of the piece in the piece list
        pos0: int = position  # position within the piece
        piece0: Piece = SENTINEL  # insertion piece
        for idx0, piece0 in enumerate(self.pieces):
            if pos0 < piece0.length:
                break
            pos0 -= piece0.length

        if piece0 == SENTINEL:
            raise ValueError("position out of bounds")

        # find the ending deletion position in the piece list
        idx1: int = idx0  # index of the piece in the piece list
        pos1: int = pos0 + length - 1  # position within the piece
        piece1: Piece = SENTINEL  # insertion piece
        for idx1, piece1 in enumerate(self.pieces):
            if pos1 < piece1.length:
                break
            pos1 -= piece1.length

        if piece1 == SENTINEL:
            raise ValueError("position out of bounds")

        # create new pieces
        # TODO
        # REVIEW
        p0: Piece | None = None
        if piece0.position < pos0:
            p0 = Piece(piece0.buffer, piece0.position, pos0 - piece0.position)
        p1: Piece | None = None
        if piece1.length-1 > pos1:
            p1 = Piece(piece1.buffer, pos1 + 1, piece1.length - pos1 -1)
        middle_pieces: list[Piece] = []
        if p0:
            middle_pieces.append(p0)
        if p1:
            middle_pieces.append(p1)

        # update pieces
        self.pieces = self.pieces[:idx0] + middle_pieces + self.pieces[idx1 + 1 :]
