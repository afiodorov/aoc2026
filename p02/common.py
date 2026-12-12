from itertools import islice


class IndexedIterator:
    def __init__(self, iterable):
        self.it = iter(iterable)
        self.pos = 0
        self.mem = {}

    def __getitem__(self, i):
        if i < self.pos:
            return self.mem[i]

        value = next(islice(self.it, i - self.pos, None))
        self.mem[i] = value
        self.pos = i + 1
        return value
