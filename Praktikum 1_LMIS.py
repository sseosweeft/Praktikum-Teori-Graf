
class Node:
    def __init__(self, value):
        self.value = value
        self.children = []


def build_tree(numbers):
    root = Node(None)

    def expand(node, start_index):
        for i in range(start_index, len(numbers)):
            if node.value is None or numbers[i] > node.value:
                child = Node(numbers[i])
                node.children.append(child)
                expand(child, i + 1)

    expand(root, 0)
    return root


def find_longest(node, path=None, results=None):
    if path is None:
        path = []

    if results is None:
        results = {"length": 0, "sequences": []}

    if node.value is not None:
        path = path + [node.value]

        if len(path) > results["length"]:
            results["length"] = len(path)
            results["sequences"] = [path]

        elif len(path) == results["length"]:
            results["sequences"].append(path)

    for child in node.children:
        find_longest(child, path, results)

    return results


def solve_lmis(numbers):
    if not numbers:
        return 0, []

    tree = build_tree(numbers)
    results = find_longest(tree)

    return results["length"], results["sequences"]


def run_program():
    print("=== Largest Monotonically Increasing Subsequence ===")
    print("Implementasi Tree dan Recursive Backtracking")

    while True:
        try:
            user_input = input(
                "\nMasukkan deret bilangan (pisahkan dengan spasi): "
            )

            numbers = list(map(int, user_input.split()))

            if not numbers:
                print("Input tidak boleh kosong!")
                continue

            break

        except ValueError:
            print("Input harus berupa bilangan bulat!")

    length, sequences = solve_lmis(numbers)

    print("\nDeret bilangan:", numbers)
    print("Panjang LMIS:", length)
    print("Jumlah LMIS:", len(sequences))
    print("\nSemua subsequence terpanjang:")

    for i, sequence in enumerate(sequences, 1):
        print(f"{i}. {' -> '.join(map(str, sequence))}")


if __name__ == "__main__":
    run_program()
