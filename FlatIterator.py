class FlatIterator:

    def __init__(self, list_of_list):
        # Преобразование списка списков в плоский список
        self.flat_list = []
        for sublist in list_of_list:
            self.flat_list.extend(sublist)

        # Индекс текущего элемента
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.flat_list):
            raise StopIteration
        else:
            result = self.flat_list[self.index]
            self.index += 1
            return result

