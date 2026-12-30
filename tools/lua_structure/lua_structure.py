"""Bounded, non-executing Lua 5.1 chunk structure and aggregate operand triage.

Format references: https://www.lua.org/source/5.1/lundump.c.html and
https://www.lua.org/source/5.1/lopcodes.h.html. No VM, decompiler, or identifier output.
"""
from collections import Counter

MAX_BYTES = 16 * 1024 * 1024
MAX_COUNT = 200_000
MAX_PROTOS = 4096
MAX_DEPTH = 64
class ChunkError(ValueError):
    pass


class Reader:
    def __init__(self, data):
        if len(data) < 12 or len(data) > MAX_BYTES or data[:4] != b'\x1bLua':
            raise ChunkError('not_bounded_lua_chunk')
        version, fmt, endian, int_size, size_t, instruction, number, integral = data[4:12]
        self.header = {'version_hex': f'0x{version:02x}', 'format': fmt,
                       'endianness': {0: 'big', 1: 'little'}.get(endian, 'unknown'),
                       'int_bytes': int_size, 'size_t_bytes': size_t,
                       'instruction_bytes': instruction, 'number_bytes': number,
                       'number_integral': integral}
        self.supported = (version == 0x51 and fmt == 0 and endian in (0, 1)
                          and int_size == instruction == 4 and size_t in (4, 8)
                          and number in (4, 8) and integral in (0, 1))
        self.data = data
        self.at = 12
        self.stats = Counter()

    def take(self, n):
        if n < 0 or self.at+n > len(self.data):
            raise ChunkError('truncated')
        part = self.data[self.at:self.at+n]
        self.at += n
        return part

    def uint(self, n):
        return int.from_bytes(self.take(n), self.header['endianness'])

    def count(self):
        n = self.uint(4)
        if n > MAX_COUNT:
            raise ChunkError('count_limit')
        return n

    def string(self):
        n = self.uint(self.header['size_t_bytes'])
        if n == 0:
            return None
        s = self.take(n)
        if not s.endswith(b'\0'):
            raise ChunkError('unterminated_string')
        return s[:-1]

    def reference(self, constants, index, kind, strict_string=False):
        if index >= len(constants):
            raise ChunkError('constant_index_out_of_range')
        if strict_string and not isinstance(constants[index], bytes):
            raise ChunkError('expected_string_constant')
        if isinstance(constants[index], bytes):
            self.stats[kind] += 1

    def proto(self, depth):
        if depth > MAX_DEPTH or self.stats['prototypes'] >= MAX_PROTOS:
            raise ChunkError('prototype_limit')
        self.stats['prototypes'] += 1
        self.string()  # source path deliberately discarded
        self.take(8)  # line ranges
        self.take(4)  # upvalues, args, vararg, stack size
        n = self.count()
        self.stats['instruction_words'] += n
        code = self.take(n*4)
        constants = []
        for _ in range(self.count()):
            kind = self.uint(1)
            self.stats['constants'] += 1
            value = None
            if kind == 1:
                self.take(1)
            elif kind == 3:
                self.take(self.header['number_bytes'])
            elif kind == 4:
                value = self.string()
                if value is None:
                    raise ChunkError('null_string_constant')
                self.stats['string_constants'] += 1
            elif kind != 0:
                raise ChunkError('unsupported_constant_type')
            constants.append(value)
        # Decode only a few standard constant-key operand forms, not control
        # flow, register definitions, computed keys, execution or call targets.
        skip = False
        for off in range(0, len(code), 4):
            if skip:
                skip = False
                continue
            word = int.from_bytes(code[off:off+4], self.header['endianness'])
            op = word & 63
            c = (word >> 14) & 511
            b = (word >> 23) & 511
            bx = word >> 14
            if op > 37:
                raise ChunkError('unknown_opcode')
            if op == 1:
                self.reference(constants, bx, 'loaded_constant')
            elif op == 5:
                self.reference(constants, bx, 'global_read', True)
            elif op == 7:
                self.reference(constants, bx, 'global_assignment', True)
            elif op in (6, 11) and c >= 256:
                self.reference(constants, c-256, 'table_key_read' if op == 6 else 'method_key_reference')
            elif op == 9 and b >= 256:
                self.reference(constants, b-256, 'table_key_assignment')
            elif op == 34 and c == 0:
                skip = True  # SETLIST has an extra raw word
        if skip:
            raise ChunkError('missing_setlist_word')
        for _ in range(self.count()):
            self.proto(depth+1)
        self.take(self.count()*4)  # debug lines, not exported
        for _ in range(self.count()):
            self.string()  # local variable names, not exported
            self.take(8)
        for _ in range(self.count()):
            self.string()  # upvalue debug names, not exported


def analyze(data):
    try:
        r = Reader(data)
    except ChunkError as exc:
        return {'status': str(exc)}
    if not r.supported:
        return {'status': 'unsupported_header', 'header': r.header}
    try:
        r.proto(0)
        if r.at != len(data):
            raise ChunkError('trailing_bytes')
    except ChunkError as exc:
        return {'status': 'structure_unconfirmed', 'header': r.header, 'reason': str(exc)}
    return {'status': 'parsed_standard_lua51_structure', 'header': r.header,
            'counts': dict(r.stats),
            'limitations': 'Partial structural and constant-operand inspection only; no source names, string values or full VM validation.'}
