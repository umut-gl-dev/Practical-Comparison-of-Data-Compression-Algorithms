import algorithms.rle as rle

def main():
    test_values = [
        'ABBCCCDDDDEEEEEEEEEE,,,;;;;;,,,,;;AAAA;122333444455555',
        'AAAAAAAAAABBBBBBBBBBCCCCCCCCCCDDDDDDDDDD'
    ]
    for text in test_values:
        compressed = rle.compress(text)
        decompressed = rle.decompress(compressed)
        print(f'Sıkıştırma Öncesi Boyut : {len(text)}')
        print(f'Sıkıştırma sonrası Boyut: {len(compressed)}')
        if decompressed == text:
            print('OK')


if __name__ == '__main__':
    main()