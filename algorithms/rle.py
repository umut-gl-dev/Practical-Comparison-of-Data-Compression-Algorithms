# farklı karakter görünce indeksi kaydet
def compress(buffer: str) -> str:
    compressed_parts = []
    if not buffer:
        return ''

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
        compressed_parts.append(f"{len(run)},{run[0]}")

    return ';'.join(compressed_parts)

#
def decompress(buffer):
    decompressed = ''
    length = ''
    continue_counter = 0
    for index, char in enumerate(buffer):
        if continue_counter > 0:
            continue_counter -= 1
            continue

        if char.isdigit():
            length += char
        else:
            decompressed += int(length) * buffer[index + 1]
            length = ''
            continue_counter += 2

    return decompressed