def count_occurrences(lst, element):
    return lst.count(element)

# Пример использования
if __name__ == "__main__":
    my_list = [1, 2, 2, 3, 4, 2, 5]
    target = 2
    result = count_occurrences(my_list, target)
    print(f"Элемент {target} встречается {result} раз(а)")