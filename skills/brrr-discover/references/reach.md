# Open one item on a fresh machine

A photographer makes a contact sheet while the negatives are in hand. A stranger can choose a frame before developing the roll. When every new reader pays to rediscover boundaries, let the producer leave a small, directly usable route to the first result. Compare this with improving the reader and with an existing standard index.

A trusted directory gives a byte range and a digest for each independent item. Damage the last item. Opening the first can still succeed, but it says nothing about the complete recording.

    >>> from hashlib import sha256
    >>> tape = b"birdrain"
    >>> directory = [(0, 4, sha256(tape[:4]).digest()), (4, 4, sha256(tape[4:]).digest())]
    >>> def read(data, slot):
    ...     start, size, digest = directory[slot]
    ...     part = data[start:start + size]
    ...     return part if len(part) == size and sha256(part).digest() == digest else None
    >>> torn = b"birdrai?"
    >>> read(torn, 0), read(torn, 1)
    (b'bird', None)
    >>> read(b"?irdrain", 0) is None
    True

**Reverse the choice.** A restore may require checking the whole bundle before replacing the current session. A sender you cannot change may require an import step. Never let a self-asserted directory grant trust.

**Project test.** Start cold. Grow the catalog. Count the bytes and requests to locate, verify and show one item, including the directory itself. Corrupt the directory, selected item and unrelated item separately. Include producer cost, legacy files and recovery. The model assumes a trusted in-memory directory and fixed valid offsets.
