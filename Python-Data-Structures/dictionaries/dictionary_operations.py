
def create_dictionary():
    return {"name": "Kura", "age": 22, "department": "Software Engineering"}


def access_value(dictionary, key):
    return dictionary.get(key)


def add_item(dictionary, key, value):
    dictionary[key] = value
    return dictionary


def update_item(dictionary, key, value):
    if key in dictionary:
        dictionary[key] = value
        return True
    return False


def delete_item(dictionary, key):
    if key in dictionary:
        del dictionary[key]
        return True
    return False


def find_key(dictionary, key):
    return key in dictionary


def merge_dictionaries(first, second):
    return {**first, **second}


def invert_dictionary(dictionary):
    return {value: key for key, value in dictionary.items()}


def filter_dictionary(dictionary, minimum):
    return {
        key: value
        for key, value in dictionary.items()
        if isinstance(value, (int, float)) and value >= minimum
    }


def nested_value(dictionary, outer_key, inner_key):
    return dictionary.get(outer_key, {}).get(inner_key)
