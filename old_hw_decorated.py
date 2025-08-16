import datetime
import os
import time
from functools import wraps


def logger(path):
    if os.path.exists(path):
        os.remove(path)
    def __logger(old_function):
        @wraps(old_function)
        def new_function(*args, **kwargs):
            log = open(f'{path}', 'a', encoding='UTF-8')
            function_call_time = datetime.datetime.now()
            result = old_function(*args, **kwargs)
            log.write(f"Дата и время вызова функции: {function_call_time}\n"
                      f"Имя функции: {old_function.__name__}\n"
                      f"Аргументы, с которыми вызывалась функция: {args} и {kwargs}\n"
                      f"Возвращаемое значение: {result}\n")
            log.close()
            return result
        return new_function

    return __logger

@logger('old_hw.log')
def flat_generator(list_of_list):
    for item in list_of_list:
        if isinstance(item, list):
            yield from flat_generator(item)
        else:
            yield item


flat_generator([1,2,3,[4,5,[[[6,[7]]]]]])

flat_generator([1,3])


