from typing import TypeAlias

Buffer: TypeAlias = bytes | bytearray | memoryview
ReadableBuffer: TypeAlias = Buffer
WriteableBuffer: TypeAlias = Buffer
