'''Модуль для реализации ООП в процедурном виде.'''

def human_class(name, phone_number):
    '''Класс human.'''
    def constructor(name, phone_number):
        '''Конструктор.'''
        # Protected атрибут(инкапсуляция)
        _name = name
        # Private атрибут(инкапсуляция)
        __phone_number = phone_number
        return _name, __phone_number

    _name, __phone_number = constructor(name, phone_number)

    # Метод public(инкапсуляция)
    def speak():
        '''Выводим текст с атрибутами класса.'''
        return (f"Меня зовут {_name}, мой номер {__phone_number}, я объект класса human_class!")

    # Метод public(инкапсуляция)
    def get_phone_number():
        '''Возвращаем номер.'''
        return __phone_number

    return {'_name' : _name,
            'def_get_phone_number' : __phone_number,
            'def_speak' : speak()}


def proger_class_extends_human_class(name, phone_number):
    '''Класс программист. Унаследован от класса human_class'''
    # Унаследуем родительские атрибуты и методы и положим их в словарь(наследование)
    dict_proger_class = human_class(name, phone_number)

    # Сначала переопределим родительский метод speak(полиморфизм)
    def speak():
        '''Выводим текст с атрибутами класса.'''
        return (f"Меня зовут {dict_proger_class.get('_name')}, мой номер {dict_proger_class.get('def_get_phone_number')}, я объект класса proger_class!")

    return {'_name' : dict_proger_class.get('_name'),
            '__phone_number' : dict_proger_class.get('def_get_phone_number'),
            'def_speak' : speak()}


# Объявим словарь(будем считать proger объектом класса proger_class)
proger_object = {}
proger_object = proger_class_extends_human_class('Proger', '+79254512216')
print(proger_object.get('def_speak'))