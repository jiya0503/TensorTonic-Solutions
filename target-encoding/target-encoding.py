def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    dict = {}
    for cat, target in zip(categories, targets):
        if  cat not in dict:
            dict[cat] = []

        dict[cat].append(target)
    for cat in dict:
        dict[cat] = sum(dict[cat]) / len(dict[cat])

    return [dict[cat] for cat in categories]