import types


#                   Проверка № 1
def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]


#                   Проверка № 2
def test_2():
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

    assert isinstance(flat_generator(list_of_lists_1), types.GeneratorType)


#                   Проверка № 3
def test_3():
    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']


#                   Проверка № 4
def test_4():

    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):

        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']

    assert isinstance(flat_generator(list_of_lists_2), types.GeneratorType)


#                   Выполнение заданий
def dreary_unpacker(list_of_lists):
    """
    Распакует вам всё по форме как надобно
    """
    full_list = []

    def for_nested(box_with_values):
        for value in box_with_values:
            if isinstance(value, (list, tuple, set)):
                for_nested(value)
            elif isinstance(value, dict):
                for_dict(value)
            else:
                full_list.append(value)

    def for_dict(book):
        for value in book.values():
            if isinstance(value, (list, tuple, set)):
                for_nested(value)
            elif isinstance(value, dict):
                for_dict(value)
            else:
                full_list.append(value)

    for list_ in list_of_lists:
        if isinstance(list_, (list, tuple, set)):
            for_nested(list_)
        elif isinstance(list_, dict):
            for_dict(list_)
        else:
            full_list.append(list_)

    return full_list


class FlatIterator:
    """
    Объект этого класса можно итерировать по каждому элементу, того
    аргумента, который был передан классу при объявлении - независимо
    от его уровня вложенности
    """

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list

    def __iter__(self):
        self.counter = -1
        self.common_list = dreary_unpacker(self.list_of_list)
        return self

    def __next__(self):
        self.counter += 1
        if self.counter >= len(self.common_list):
            raise StopIteration
        return self.common_list[self.counter]


def flat_generator(list_of_lists):
    """
    Функция генератор
    """
    yield from dreary_unpacker(list_of_lists)


if __name__ == '__main__':
    test_1()
    test_2()
    test_3()
    test_4()