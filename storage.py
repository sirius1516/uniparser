import json


def save_to_json(data, filename):
    """Save data to a json file.

    Args:
        data: the dictionary or list to save.
        filename: the path of the output file, ex. 'product.json'.
    """
    with open(filename, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


if __name__ == '__main__':
    product = {'title': 'наушники', 'price': 1200}
    save_to_json(product, 'product.json')
