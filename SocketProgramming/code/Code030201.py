# network/protocol.py
def _read_until_delimiter(sock: socket.socket, delimiter: bytes = b"|") -> str:
    buffer = bytearray()
    while True:
        chunk = sock.recv(1)  # Read byte by byte for short headers to avoid over-reading into the payload.
        if not chunk:
            raise ConnectionError("Peer closed the connection." if not buffer else "Connection interrupted mid-header.")
        if chunk == delimiter:
            return buffer.decode(ENCODING)
        buffer.extend(chunk)
        if len(buffer) > MAX_HEADER_FIELD_BYTES:  # 4096 bytes to prevent RAM exhaustion from garbage data.
            raise ValueError("Header field exceeds maximum allowed size.")

def recv_exact(sock: socket.socket, num_bytes: int) -> bytes:
    chunks, remaining = bytearray(), num_bytes
    while remaining > 0:
        chunk = sock.recv(min(remaining, 65536))
        if not chunk:
            raise ConnectionError(f"TCP connection closed unexpectedly (missing {remaining}/{num_bytes} bytes).")
        chunks.extend(chunk)
        remaining -= len(chunk)
    return bytes(chunks)