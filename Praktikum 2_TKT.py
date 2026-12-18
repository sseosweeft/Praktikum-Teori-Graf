"""
THE KNIGHT'S TOUR (Warnsdorff + backtracking)
Open tour  : kuda boleh berhenti di kotak mana saja
Closed tour: kotak terakhir harus bisa "menyerang" kotak awal

Ide algoritma:
 1. Dari posisi sekarang, lihat semua kotak tujuan yang boleh.
 2. Urutkan: pilih dulu kotak yang PALING SEDIKIT pilihan lanjutannya
    (supaya kotak "sudut/susah" dikunjungi lebih awal).
 3. Coba kotak itu. Kalau buntu -> mundur (backtrack), coba kotak lain.
"""

N = 8
DX = [1, 2, 2, 1, -1, -2, -2, -1]
DY = [2, 1, -1, -2, -2, -1, 1, 2]


def can_move(board, x, y):
    return 0 <= x < N and 0 <= y < N and board[y][x] == 0


def count_options(board, x, y):
    return sum(1 for k in range(8) if can_move(board, x + DX[k], y + DY[k]))


def is_knight_move(x1, y1, x2, y2):
    a, b = abs(x1 - x2), abs(y1 - y2)
    return (a == 1 and b == 2) or (a == 2 and b == 1)


def solve(board, x, y, step, start, closed_tour):
    board[y][x] = step

    if step == N * N:
        if not closed_tour:
            return True
        if is_knight_move(x, y, start[0], start[1]):
            return True
        board[y][x] = 0
        return False

    # kumpulkan kotak tujuan + jumlah pilihan lanjutannya
    candidates = []
    for k in range(8):
        nx, ny = x + DX[k], y + DY[k]
        if can_move(board, nx, ny):
            candidates.append((count_options(board, nx, ny), nx, ny))

    # Warnsdorff: pilihan paling sedikit duluan
    candidates.sort(key=lambda c: c[0])

    for _, nx, ny in candidates:
        if solve(board, nx, ny, step + 1, start, closed_tour):
            return True

    board[y][x] = 0  # backtrack
    return False


def print_board(board):
    print("\nKnight's path:\n")
    for row in board:
        print("".join(f"{v:4d}" for v in row))


def save_image(board, closed_tour, file_name="route.svg"):
    S = 60
    px = [0] * (N * N)
    py = [0] * (N * N)
    for y in range(N):
        for x in range(N):
            idx = board[y][x] - 1
            px[idx] = x * S + S // 2
            py[idx] = y * S + S // 2

    lines = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{N * S}' height='{N * S}'>"]

    for y in range(N):
        for x in range(N):
            color = "#c8844a" if (x + y) % 2 else "#fbd9b0"
            lines.append(
                f"<rect x='{x * S}' y='{y * S}' width='{S}' height='{S}' fill='{color}'/>"
            )

    points = [f"{px[i]},{py[i]}" for i in range(N * N)]
    if closed_tour:
        points.append(f"{px[0]},{py[0]}")
    lines.append(
        f"<polyline fill='none' stroke='black' stroke-width='3' points='{' '.join(points)}'/>"
    )

    lines.append(f"<circle cx='{px[0]}' cy='{py[0]}' r='9' fill='green'/>")
    lines.append(f"<circle cx='{px[-1]}' cy='{py[-1]}' r='9' fill='red'/>")
    lines.append("</svg>")

    with open(file_name, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main():
    mode = input("1 = Open tour, 2 = Closed tour: ").strip()
    closed_tour = mode == "2"

    try:
        col, row = input("Start square (example: a 8): ").split()
        user_x = ord(col.lower()) - ord("a")
        user_y = N - int(row)
    except ValueError:
        print("Invalid square!")
        return

    if not (0 <= user_x < N and 0 <= user_y < N):
        print("Invalid square!")
        return

    # closed tour: titik awal dikunci, nanti penomoran digeser ke start user
    start = (3, 4) if closed_tour else (user_x, user_y)

    board = [[0] * N for _ in range(N)]
    if not solve(board, start[0], start[1], 1, start, closed_tour):
        print("No solution found.")
        return

    if closed_tour:
        shift = board[user_y][user_x] - 1
        for y in range(N):
            for x in range(N):
                board[y][x] = (board[y][x] - 1 - shift) % (N * N) + 1

    print_board(board)
    save_image(board, closed_tour, "route.svg")
    print("\nRoute image saved to route.svg")


if __name__ == "__main__":
    main()