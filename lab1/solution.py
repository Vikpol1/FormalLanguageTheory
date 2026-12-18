RULES = (
    ("030103231313101032313131", "032"),
    (
        "0301313120313131310120313131310120313131310131312031313131012031313131012031313131",
        "010301022203131313131022203131313131022203131313131022203131313131"
        "0102220313131313102220313131313102220313131313102220313131313"
        "101022203131313131022203131313131022203131313131022203131313131"
        "030102220313131313102220313131313102220313131313102220313131313"
        "101022203131313131022203131313131022203131313131022203131313131"
        "01022203131313131022203131313131022203131313131022203131313131",
    ),
    ("0220323131", "032"),
    ("0220103231313101032313131", "032"),
    (
        "02201313120313131310120313131310120313131310131312031313131012031313131012031313131",
        "010222031313102220313131",
    ),
)

# f — log2, g — successor, h — half, a — 0, x — переменная.
CODES = {"f": "03", "g": "01", "h": "022", "a": "032", "x": "20", "#": "31"}
UNARY = "fgh"
LEAVES = "ax"


def tree_to_string(term, d=1):
    """Терм — цепочка унарных символов с листом в конце."""
    if len(term) == 1:
        return term + ("#" * d if d > 1 else "")
    u = term[0]
    child = tree_to_string(term[1:], d + 1)
    if len(term) == 2:
        return u + child
    first = "#" * d + child[1:] if term[1] == u else child
    return u + first + child * d


def morphism(word):
    return "".join(CODES[c] for c in word)


def decode_morphism(word):
    """Однозначное разбиение на кодовые слова справа налево."""
    result = ""
    while word:
        for symbol, code in CODES.items():
            if word.endswith(code):
                result = symbol + result
                word = word[:-len(code)]
                break
        else:
            raise ValueError("Некорректная цифровая строка")
    return result


def decode_tree(word):
    """Восстановление терма по первой цепочке до листа."""
    term, i = word[0], 1
    while term[-1] in UNARY and i < len(word):
        if word[i] == "#":
            i += len(term)  # Пропускаем маркеры глубины родителя.
            term += term[-1]
        else:
            term += word[i]
            i += 1
    if term[-1] not in LEAVES or tree_to_string(term) != word:
        raise ValueError("Некорректная запись терма")
    return term


def show(term):
    return term[0] if len(term) == 1 else f"{term[0]}({show(term[1:])})"


# Лексикографический порядок путей: f > g > h > a.
PRIORITY = {"a": 0, "h": 1, "g": 2, "f": 3}


def lpo(left, right):
    if left == right or left == "x":
        return False
    if len(left) > 1 and (left[1:] == right or lpo(left[1:], right)):
        return True
    if right == "x":
        return False
    if len(right) > 1 and not lpo(left, right[1:]):
        return False
    if left[0] != right[0]:
        return PRIORITY[left[0]] > PRIORITY[right[0]]
    return len(left) > 1 and len(right) > 1 and lpo(left[1:], right[1:])


def main():
    for i, (lhs, rhs) in enumerate(RULES, 1):
        left = decode_tree(decode_morphism(lhs))
        right = decode_tree(decode_morphism(rhs))
        assert left != "x" and ("x" not in right or "x" in left)
        assert morphism(tree_to_string(left)) == lhs
        assert morphism(tree_to_string(right)) == rhs
        assert lpo(left, right)
        print(f"R{i}: {show(left)} -> {show(right)}")
        print("  Кодировка: OK; LPO: убывает")
    print("Все 10 частей совпали. Завершимость доказана.")


if __name__ == "__main__":
    main()
