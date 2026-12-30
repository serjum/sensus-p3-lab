import unittest
import lua_structure as lua


def fixture(endian='little', size_t=4, strings=None, words=None, child=False):
    if strings is None:
        strings = [b'vehicleSpeed', b'location', b'password_vehicle', b'https://private.invalid', b'vehicleSecret', b'ordinary']
    if words is None:
        words = [5, 6 | ((256+1)<<14), 1 | (1<<14), 9 | (256<<23), 30]
    def integer(n, size=4):
        return n.to_bytes(size, endian)
    def string(s):
        return integer(len(s)+1, size_t)+s+b'\0'
    def proto(include_child):
        return (string(b'@/private/source.lua') + bytes(8) + bytes([0, 0, 2, 8])
                + integer(len(words)) + b''.join(integer(w) for w in words)
                + integer(len(strings)) + b''.join(b'\4'+string(s) for s in strings)
                + integer(int(include_child)) + (proto(False) if include_child else b'')
                + integer(0) + integer(0) + integer(0))
    return b'\x1bLua' + bytes([0x51, 0, int(endian=='little'), 4, size_t, 4, 8, 0])+proto(child)


class LuaChunkTests(unittest.TestCase):
    def test_structure_and_identifiers(self):
        result = lua.analyze(fixture())
        self.assertEqual(result['status'], 'parsed_standard_lua51_structure')
        self.assertEqual(result['header']['size_t_bytes'], 4)
        counts = result['counts']
        self.assertEqual(counts['global_read'], 1)
        self.assertEqual(counts['table_key_read'], 1)
        self.assertEqual(counts['table_key_assignment'], 1)
        self.assertEqual(counts['loaded_constant'], 1)
        for private in ('password', 'private.invalid', 'source.lua', 'vehicleSecret', 'ordinary', 'vehicleSpeed', 'location'):
            self.assertNotIn(private, str(result))

    def test_big_endian_64bit_size_nested(self):
        r = lua.analyze(fixture('big', 8, child=True))
        self.assertEqual(r['status'], 'parsed_standard_lua51_structure')
        self.assertEqual(r['counts']['prototypes'], 2)
        self.assertEqual(r['counts']['table_key_read'], 2)

    def test_invalid_header_and_trailing(self):
        data = bytearray(fixture())
        data[4] = 0x52
        self.assertEqual(lua.analyze(data)['status'], 'unsupported_header')
        self.assertEqual(lua.analyze(fixture()+b'junk')['reason'], 'trailing_bytes')
        self.assertEqual(lua.analyze(fixture()[:-1])['status'], 'structure_unconfirmed')

    def test_non_chunk_and_const_index(self):
        self.assertEqual(lua.analyze(b'text')['status'], 'not_bounded_lua_chunk')
        result = lua.analyze(fixture(words=[5 | (500<<14)]))
        self.assertEqual(result['reason'], 'constant_index_out_of_range')
        self.assertNotIn('counts', result)

    def test_setlist_extra_word(self):
        r = lua.analyze(fixture(words=[34, 0xffffffff, 5, 30]))
        self.assertEqual(r['status'], 'parsed_standard_lua51_structure')
        self.assertEqual(lua.analyze(fixture(words=[34]))['reason'], 'missing_setlist_word')


    def test_invalid_count(self):
        data = bytearray(fixture())
        # Locate first instruction count in the synthetic little-endian prototype.
        offset = 12 + 4 + len(b'@/private/source.lua') + 1 + 8 + 4
        data[offset:offset+4] = (lua.MAX_COUNT+1).to_bytes(4, 'little')
        self.assertEqual(lua.analyze(data)['reason'], 'count_limit')


if __name__ == '__main__':
    unittest.main()
