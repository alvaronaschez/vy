from dataclasses import dataclass
from enum import Enum, auto


class BufferType(Enum):
    ORIGINAL = auto()
    ADD = auto()


@dataclass(frozen=True, slots=True)
class Piece:
    """
    immutable piece descriptor

    immutability is required to allow snapshots to share Piece instances safely without copying them
    """

    buffer: BufferType
    start: int
    length: int


SENTINEL = Piece(BufferType.ADD, 0, 0)


class PieceTable:
    """
    piece table with persistent snapshots implemented through structural sharing
    """

    __slots__ = ("original_buffer", "add_buffer", "pieces")

    def __init__(self, original_buffer: str):
        self.original_buffer: str = original_buffer
        self.add_buffer: str = ""
        self.pieces: list[Piece] = [SENTINEL]
        if original_buffer:
            self.pieces.insert(0, Piece(BufferType.ORIGINAL, 0, len(self.original_buffer)))

    def __str__(self) -> str:
        def piece_to_str(p: Piece) -> str:
            buffer = (
                self.original_buffer if p.buffer == BufferType.ORIGINAL else self.add_buffer
            )
            return buffer[p.start : p.start + p.length]

        return "".join((piece_to_str(piece) for piece in self.pieces))

    def __repr__(self) -> str:
        def piece_repr(p: Piece) -> str:
            buffer = (
                self.original_buffer if p.buffer == BufferType.ORIGINAL else self.add_buffer
            )
            return buffer[p.start : p.start + p.length] if p is not SENTINEL else "\\0"

        return "<| " + " | ".join(piece_repr(piece) for piece in self.pieces) + " |>"

    # def __repr__(self) -> str:
    #     return "<| " + " | ".join(repr(piece) for piece in self.pieces) + " |>"

    def snapshot(self) -> "PieceTable":
        new = PieceTable(self.original_buffer)
        new.add_buffer = self.add_buffer
        new.pieces = list(self.pieces)
        return new

    def __len__(self) -> int:
        return self.pieces[-1].start + self.pieces[-1].length

    def _find_position(self, position: int) -> tuple[int, int]:
        idx: int = 0  # index of the piece in the piece list
        pos: int = position  # position within the piece
        for idx, piece in enumerate(self.pieces):
            if pos < piece.length:
                break
            pos -= piece.length
        return idx, pos

    def insert(self, position: int, text: str):
        if position < 0:
            raise ValueError("position cannot be negative")
        if not text:
            return

        # find the insert position in the piece list
        idx, pos = self._find_position(position)
        piece = self.pieces[idx]

        # This is a optimization.
        # If you remove this branch of the if-then-else, the piece table still works.
        # Append to the add buffer without creating a new piece when possible.
        if (
            pos == 0
            and idx > 0
            and self.pieces[idx - 1].buffer == BufferType.ADD
            and len(self.add_buffer)
            == self.pieces[idx - 1].start + self.pieces[idx - 1].length
        ):
            self.add_buffer = self.add_buffer + text
            p = self.pieces[idx - 1]
            self.pieces[idx - 1] = Piece(p.buffer, p.start, p.length + len(text))
        # if `position` is in between pieces, insert a new piece
        elif pos == 0:  # insert before piece
            new_piece = Piece(BufferType.ADD, len(self.add_buffer), len(text))
            self.add_buffer = self.add_buffer + text
            self.pieces.insert(idx, new_piece)
        # insert inside piece
        else:
            p1 = Piece(piece.buffer, piece.start, pos)
            p2 = Piece(piece.buffer, piece.start + pos, piece.length - pos)

            # create new piece
            new_piece = Piece(BufferType.ADD, len(self.add_buffer), len(text))
            self.add_buffer = self.add_buffer + text

            # update pieces
            self.pieces = (
                self.pieces[:idx] + [p1, new_piece, p2] + self.pieces[idx + 1 :]
            )

    def delete(self, start: int, length: int):
        if length == 0:
            return
        if length < 0:
            raise ValueError("length must be a positive integer")

        # find the starting deletion position in the piece list
        idx0, pos0 = self._find_position(start)
        piece0 = self.pieces[idx0]

        if piece0 == SENTINEL:
            raise ValueError("start position out of bounds")

        # find the ending deletion position in the piece list
        idx1, pos1 = self._find_position(start + length - 1)
        piece1 = self.pieces[idx1]

        if piece1 == SENTINEL:
            raise ValueError("end position out of bounds")

        # create new pieces
        p0: Piece | None = None
        if pos0 > 0:
            p0 = Piece(piece0.buffer, piece0.start, pos0)
        p1: Piece | None = None
        if pos1 < piece1.length - 1:
            p1 = Piece(piece1.buffer, piece1.start + pos1 + 1, piece1.length - pos1 - 1)
        middle_pieces: list[Piece] = []
        if p0:
            middle_pieces.append(p0)
        if p1:
            middle_pieces.append(p1)

        # update pieces
        self.pieces = self.pieces[:idx0] + middle_pieces + self.pieces[idx1 + 1 :]
