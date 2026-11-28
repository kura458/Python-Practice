
def get_keys(dictionary):
    return list(dictionary.keys())


def get_values(dictionary):
    return list(dictionary.values())


def get_items(dictionary):
    return list(dictionary.items())


def clear_dictionary(dictionary):
    dictionary.clear()
    return dictionary


def copy_dictionary(dictionary):
    return dictionary.copy()


def set_default(dictionary, key, default_value):
    return dictionary.setdefault(key, default_value)


def dictionary_size(dictionary):
    return len(dictionary)
