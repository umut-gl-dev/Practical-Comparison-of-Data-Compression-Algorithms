# farklı karakter görünce indeksi kaydet
def compress(buffer: str) -> str:
    compressed = ''
    if not buffer:
        return compressed

    pre_char = buffer[0]
    indices = []

    for index, char in enumerate(buffer):
        if not char == pre_char:
            indices.append(index)
            pre_char = char
        else:
            continue

    indices.append(len(buffer))

    start_index = 0
    for finish_index in indices:
        run = buffer[start_index:finish_index]
        start_index = finish_index
        compressed += str(len(run)) + ',' + run[0] + ';'

    return compressed[:-1]

def decompress(buffer):
    pass

text = 'ABBCCCDDDDEEEEE'
print(compress(text))