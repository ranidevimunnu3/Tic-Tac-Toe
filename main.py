"""Visual two-player Tic-Tac-Toe. Click a square to play. Press R or Restart for a new game.

Run: python main.py
"""

import pygame

WIDTH, HEIGHT = 640, 760
BOARD_ORIGIN = 40
CELL = 186
BOARD_SIZE = CELL * 3
GRID_WIDTH = 8

BG = (24, 28, 36)
PANEL = (34, 40, 52)
GRID = (78, 90, 112)
HOVER = (48, 58, 76)
X_COLOR = (88, 196, 242)
O_COLOR = (255, 176, 92)
WIN_COLOR = (126, 224, 150)
TEXT = (236, 240, 246)
MUTED = (168, 178, 196)
BUTTON = (46, 92, 148)
BUTTON_HOVER = (62, 118, 184)

LINES = (
    [(0, 0), (0, 1), (0, 2)],
    [(1, 0), (1, 1), (1, 2)],
    [(2, 0), (2, 1), (2, 2)],
    [(0, 0), (1, 0), (2, 0)],
    [(0, 1), (1, 1), (2, 1)],
    [(0, 2), (1, 2), (2, 2)],
    [(0, 0), (1, 1), (2, 2)],
    [(0, 2), (1, 1), (2, 0)],
)


def new_board():
    return [[None for _ in range(3)] for _ in range(3)]


def winner_of(board):
    """Return ('X'|'O'|'draw'|None, winning cells or None)."""
    for line in LINES:
        marks = [board[row][col] for row, col in line]
        if marks[0] and marks[0] == marks[1] == marks[2]:
            return marks[0], line
    if all(board[row][col] for row in range(3) for col in range(3)):
        return "draw", None
    return None, None


def cell_from_pos(pos):
    x, y = pos
    if not (
        BOARD_ORIGIN <= x < BOARD_ORIGIN + BOARD_SIZE
        and BOARD_ORIGIN <= y < BOARD_ORIGIN + BOARD_SIZE
    ):
        return None
    row = (y - BOARD_ORIGIN) // CELL
    col = (x - BOARD_ORIGIN) // CELL
    if row > 2 or col > 2:
        return None
    return row, col


def cell_rect(row, col):
    return pygame.Rect(
        BOARD_ORIGIN + col * CELL,
        BOARD_ORIGIN + row * CELL,
        CELL,
        CELL,
    )


def draw_mark(surface, mark, rect, color, width=14):
    pad = 42
    if mark == "X":
        start = (rect.left + pad, rect.top + pad)
        end = (rect.right - pad, rect.bottom - pad)
        pygame.draw.line(surface, color, start, end, width)
        pygame.draw.line(
            surface,
            color,
            (rect.right - pad, rect.top + pad),
            (rect.left + pad, rect.bottom - pad),
            width,
        )
    else:
        pygame.draw.circle(surface, color, rect.center, CELL // 2 - pad, width)


def status_text(turn, result):
    if result == "draw":
        return "Draw"
    if result in ("X", "O"):
        return f"{result} wins"
    return f"{turn} to move"


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Tic Tac Toe")
    clock = pygame.time.Clock()
    title_font = pygame.font.SysFont("segoeui,arial", 40, bold=True)
    status_font = pygame.font.SysFont("segoeui,arial", 28, bold=True)
    button_font = pygame.font.SysFont("segoeui,arial", 22, bold=True)

    board = new_board()
    turn = "X"
    result = None
    winning_cells = None
    restart = pygame.Rect(WIDTH // 2 - 90, HEIGHT - 78, 180, 46)

    running = True
    while running:
        mouse = pygame.mouse.get_pos()
        hover = cell_from_pos(mouse)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                board, turn, result, winning_cells = new_board(), "X", None, None
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if restart.collidepoint(event.pos):
                    board, turn, result, winning_cells = new_board(), "X", None, None
                elif result is None:
                    cell = cell_from_pos(event.pos)
                    if cell is None:
                        continue
                    row, col = cell
                    if board[row][col] is not None:
                        continue
                    board[row][col] = turn
                    result, winning_cells = winner_of(board)
                    if result is None:
                        turn = "O" if turn == "X" else "X"

        screen.fill(BG)
        title = title_font.render("Tic Tac Toe", True, TEXT)
        screen.blit(title, title.get_rect(midtop=(WIDTH // 2, 18)))

        panel = pygame.Rect(BOARD_ORIGIN - 12, BOARD_ORIGIN - 12, BOARD_SIZE + 24, BOARD_SIZE + 24)
        pygame.draw.rect(screen, PANEL, panel, border_radius=18)

        if hover and result is None:
            row, col = hover
            if board[row][col] is None:
                pygame.draw.rect(screen, HOVER, cell_rect(row, col), border_radius=10)
                ghost = pygame.Surface((CELL, CELL), pygame.SRCALPHA)
                color = (*((X_COLOR if turn == "X" else O_COLOR)), 90)
                draw_mark(ghost, turn, ghost.get_rect(), color, width=12)
                screen.blit(ghost, cell_rect(row, col).topleft)

        for index in range(1, 3):
            offset = BOARD_ORIGIN + index * CELL
            pygame.draw.line(
                screen,
                GRID,
                (offset, BOARD_ORIGIN + 18),
                (offset, BOARD_ORIGIN + BOARD_SIZE - 18),
                GRID_WIDTH,
            )
            pygame.draw.line(
                screen,
                GRID,
                (BOARD_ORIGIN + 18, offset),
                (BOARD_ORIGIN + BOARD_SIZE - 18, offset),
                GRID_WIDTH,
            )

        for row in range(3):
            for col in range(3):
                mark = board[row][col]
                if mark:
                    color = X_COLOR if mark == "X" else O_COLOR
                    draw_mark(screen, mark, cell_rect(row, col), color)

        if winning_cells:
            start = cell_rect(*winning_cells[0]).center
            end = cell_rect(*winning_cells[2]).center
            pygame.draw.line(screen, WIN_COLOR, start, end, 10)

        message = status_font.render(status_text(turn, result), True, TEXT if result != "draw" else MUTED)
        screen.blit(message, message.get_rect(midtop=(WIDTH // 2, BOARD_ORIGIN + BOARD_SIZE + 22)))

        hovered_button = restart.collidepoint(mouse)
        pygame.draw.rect(screen, BUTTON_HOVER if hovered_button else BUTTON, restart, border_radius=12)
        label = button_font.render("Restart", True, TEXT)
        screen.blit(label, label.get_rect(center=restart.center))

        hint = button_font.render("R restarts", True, MUTED)
        screen.blit(hint, hint.get_rect(midbottom=(WIDTH // 2, HEIGHT - 10)))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
