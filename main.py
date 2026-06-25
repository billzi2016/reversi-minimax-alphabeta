import argparse
import math
import os
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import pygame


EMPTY = 0
BLACK = 1
WHITE = -1
BOARD_SIZE = 8
# 八个方向用于判断落子后能翻转哪些棋子。
DIRECTIONS = (
    (-1, -1),
    (-1, 0),
    (-1, 1),
    (0, -1),
    (0, 1),
    (1, -1),
    (1, 0),
    (1, 1),
)
CORNERS = {(0, 0), (0, 7), (7, 0), (7, 7)}
X_SQUARES = {(1, 1), (1, 6), (6, 1), (6, 6)}
C_SQUARES = {
    (0, 1),
    (1, 0),
    (0, 6),
    (1, 7),
    (6, 0),
    (7, 1),
    (6, 7),
    (7, 6),
}
EXACT = "exact"
LOWER_BOUND = "lower"
UPPER_BOUND = "upper"
POSITION_WEIGHTS = (
    (120, -20, 20, 5, 5, 20, -20, 120),
    (-20, -40, -5, -5, -5, -5, -40, -20),
    (20, -5, 15, 3, 3, 15, -5, 20),
    (5, -5, 3, 3, 3, 3, -5, 5),
    (5, -5, 3, 3, 3, 3, -5, 5),
    (20, -5, 15, 3, 3, 15, -5, 20),
    (-20, -40, -5, -5, -5, -5, -40, -20),
    (120, -20, 20, 5, 5, 20, -20, 120),
)


def new_board():
    board = [[EMPTY for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
    board[3][3] = WHITE
    board[3][4] = BLACK
    board[4][3] = BLACK
    board[4][4] = WHITE
    return board


def board_key(board):
    return tuple(tuple(row) for row in board)


def board_from_key(key):
    return [list(row) for row in key]


def opponent(player):
    return -player


def in_bounds(row, col):
    return 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE


def captures_for_move(board, player, row, col):
    if board[row][col] != EMPTY:
        return []

    captures = []
    enemy = opponent(player)
    for dr, dc in DIRECTIONS:
        line = []
        r, c = row + dr, col + dc
        while in_bounds(r, c) and board[r][c] == enemy:
            line.append((r, c))
            r += dr
            c += dc
        if line and in_bounds(r, c) and board[r][c] == player:
            captures.extend(line)
    return captures


def legal_moves(board, player):
    moves = []
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            captured = captures_for_move(board, player, row, col)
            if captured:
                moves.append((row, col, captured))
    return moves


def apply_move(board, player, move):
    row, col, captured = move
    next_board = [line[:] for line in board]
    next_board[row][col] = player
    for r, c in captured:
        next_board[r][c] = player
    return next_board


def game_over(board):
    return not legal_moves(board, BLACK) and not legal_moves(board, WHITE)


def count_discs(board):
    black = sum(cell == BLACK for row in board for cell in row)
    white = sum(cell == WHITE for row in board for cell in row)
    return black, white


def evaluate(board, player):
    black, white = count_discs(board)
    if game_over(board):
        own = black if player == BLACK else white
        opp = white if player == BLACK else black
        if own > opp:
            return 100_000 + (own - opp)
        if own < opp:
            return -100_000 - (opp - own)
        return 0

    # 评估函数综合位置权重、行动力、角点、危险格和当前棋子数。
    positional = 0
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            cell = board[row][col]
            if cell == player:
                positional += POSITION_WEIGHTS[row][col]
            elif cell == opponent(player):
                positional -= POSITION_WEIGHTS[row][col]

    own_moves = len(legal_moves(board, player))
    opp_moves = len(legal_moves(board, opponent(player)))
    mobility = 12 * (own_moves - opp_moves)

    own_corners = sum(board[r][c] == player for r, c in CORNERS)
    opp_corners = sum(board[r][c] == opponent(player) for r, c in CORNERS)
    corner_score = 80 * (own_corners - opp_corners)

    own_bad = sum(board[r][c] == player for r, c in X_SQUARES | C_SQUARES)
    opp_bad = sum(board[r][c] == opponent(player) for r, c in X_SQUARES | C_SQUARES)
    risky_square_score = -10 * (own_bad - opp_bad)

    disc_score = 2 * ((black - white) if player == BLACK else (white - black))
    return positional + mobility + corner_score + risky_square_score + disc_score


def ordered_moves(board, player, moves):
    def move_score(move):
        row, col, captured = move
        score = len(captured)
        if (row, col) in CORNERS:
            score += 100
        if (row, col) in X_SQUARES:
            score -= 45
        if (row, col) in C_SQUARES:
            score -= 25
        score += POSITION_WEIGHTS[row][col]
        return score

    return sorted(moves, key=move_score, reverse=True)


def minimax(board, current_player, depth, alpha, beta, maximizing_player):
    key = (board_key(board), current_player, depth, maximizing_player)
    alpha_original = alpha
    beta_original = beta
    cached = TRANSPOSITION_TABLE.get(key)
    if cached:
        cached_score, cached_move, cached_flag = cached
        if cached_flag == EXACT:
            return cached_score, cached_move
        if cached_flag == LOWER_BOUND:
            alpha = max(alpha, cached_score)
        elif cached_flag == UPPER_BOUND:
            beta = min(beta, cached_score)
        if alpha >= beta:
            return cached_score, cached_move

    moves = legal_moves(board, current_player)
    if depth == 0 or game_over(board):
        return evaluate(board, maximizing_player), None

    if not moves:
        score, _ = minimax(
            board,
            opponent(current_player),
            depth - 1,
            alpha,
            beta,
            maximizing_player,
        )
        TRANSPOSITION_TABLE[key] = (score, None, EXACT)
        return score, None

    best_move = None
    if current_player == maximizing_player:
        best_score = -math.inf
        for move in ordered_moves(board, current_player, moves):
            child = apply_move(board, current_player, move)
            score, _ = minimax(
                child,
                opponent(current_player),
                depth - 1,
                alpha,
                beta,
                maximizing_player,
            )
            if score > best_score:
                best_score = score
                best_move = move
            alpha = max(alpha, best_score)
            # alpha-beta 剪枝：当前分支已经不可能影响上层选择，直接停止搜索。
            if beta <= alpha:
                break
        if best_score <= alpha_original:
            flag = UPPER_BOUND
        elif best_score >= beta_original:
            flag = LOWER_BOUND
        else:
            flag = EXACT
        TRANSPOSITION_TABLE[key] = (best_score, best_move, flag)
        return best_score, best_move

    best_score = math.inf
    for move in ordered_moves(board, current_player, moves):
        child = apply_move(board, current_player, move)
        score, _ = minimax(
            child,
            opponent(current_player),
            depth - 1,
            alpha,
            beta,
            maximizing_player,
        )
        if score < best_score:
            best_score = score
            best_move = move
        beta = min(beta, best_score)
        # alpha-beta 剪枝：当前分支已经不可能影响上层选择，直接停止搜索。
        if beta <= alpha:
            break
    if best_score <= alpha_original:
        flag = UPPER_BOUND
    elif best_score >= beta_original:
        flag = LOWER_BOUND
    else:
        flag = EXACT
    TRANSPOSITION_TABLE[key] = (best_score, best_move, flag)
    return best_score, best_move


def choose_move(board, player, depth):
    _, move = minimax(board, player, depth, -math.inf, math.inf, player)
    return move


def next_game_dir(root):
    # 自动选择下一个三位数对局目录，例如 games/001、games/002。
    root.mkdir(exist_ok=True)
    used = []
    for path in root.iterdir():
        if path.is_dir() and path.name.isdigit():
            used.append(int(path.name))
    game_number = (max(used) + 1) if used else 1
    game_dir = root / f"{game_number:03d}"
    game_dir.mkdir()
    return game_dir


def draw_board(surface, board, current_player=None, last_move=None):
    # 离屏绘制棋盘，不打开 pygame 窗口，最终直接保存成 jpg。
    width, height = surface.get_size()
    margin = 48
    board_pixels = min(width, height) - margin * 2
    cell = board_pixels // BOARD_SIZE
    board_pixels = cell * BOARD_SIZE
    left = (width - board_pixels) // 2
    top = (height - board_pixels) // 2

    surface.fill((28, 33, 31))
    pygame.draw.rect(surface, (20, 96, 61), (left, top, board_pixels, board_pixels))
    pygame.draw.rect(surface, (234, 220, 174), (left - 5, top - 5, board_pixels + 10, board_pixels + 10), 5)

    for i in range(BOARD_SIZE + 1):
        x = left + i * cell
        y = top + i * cell
        line_width = 3 if i in (0, BOARD_SIZE) else 1
        pygame.draw.line(surface, (10, 55, 38), (x, top), (x, top + board_pixels), line_width)
        pygame.draw.line(surface, (10, 55, 38), (left, y), (left + board_pixels, y), line_width)

    star_radius = max(3, cell // 14)
    for r, c in ((2, 2), (2, 5), (5, 2), (5, 5)):
        cx = left + c * cell + cell // 2
        cy = top + r * cell + cell // 2
        pygame.draw.circle(surface, (7, 45, 31), (cx, cy), star_radius)

    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            piece = board[row][col]
            if piece == EMPTY:
                continue
            cx = left + col * cell + cell // 2
            cy = top + row * cell + cell // 2
            radius = int(cell * 0.39)
            shadow = pygame.Surface((radius * 2 + 10, radius * 2 + 10), pygame.SRCALPHA)
            pygame.draw.circle(shadow, (0, 0, 0, 80), (radius + 6, radius + 7), radius)
            surface.blit(shadow, (cx - radius - 5, cy - radius - 5))

            if piece == BLACK:
                color = (18, 19, 21)
                highlight = (72, 73, 76)
            else:
                color = (239, 235, 224)
                highlight = (255, 255, 250)
            pygame.draw.circle(surface, color, (cx, cy), radius)
            pygame.draw.circle(surface, highlight, (cx - radius // 3, cy - radius // 3), radius // 3)
            pygame.draw.circle(surface, (0, 0, 0), (cx, cy), radius, 1)

    if last_move:
        row, col = last_move
        rect = pygame.Rect(left + col * cell + 5, top + row * cell + 5, cell - 10, cell - 10)
        pygame.draw.rect(surface, (246, 198, 73), rect, 4, border_radius=6)

    font = pygame.font.SysFont("arial", 24, bold=True)
    black, white = count_discs(board)
    label = f"BLACK {black:02d}   WHITE {white:02d}"
    if current_player:
        label += f"   TURN {'BLACK' if current_player == BLACK else 'WHITE'}"
    text = font.render(label, True, (236, 235, 218))
    surface.blit(text, ((width - text.get_width()) // 2, 15))


def save_frame(surface, game_dir, frame_number):
    path = game_dir / f"{frame_number:03d}.jpg"
    pygame.image.save(surface, path)


def play_game(depth, image_size, games_root):
    # 每盘棋使用独立置换表，缓存相同局面在同一搜索深度下的结果。
    global TRANSPOSITION_TABLE
    TRANSPOSITION_TABLE = {}

    pygame.init()
    pygame.font.init()
    surface = pygame.Surface((image_size, image_size))
    game_dir = next_game_dir(games_root)

    board = new_board()
    current_player = BLACK
    frame_number = 1
    last_move = None

    draw_board(surface, board, current_player, last_move)
    save_frame(surface, game_dir, frame_number)

    # 双方连续无棋可下时，对局结束。
    passes = 0
    while passes < 2:
        moves = legal_moves(board, current_player)
        if not moves:
            passes += 1
            current_player = opponent(current_player)
            continue

        passes = 0
        move = choose_move(board, current_player, depth)
        if move is None:
            current_player = opponent(current_player)
            continue

        board = apply_move(board, current_player, move)
        last_move = (move[0], move[1])
        current_player = opponent(current_player)
        frame_number += 1
        draw_board(surface, board, current_player, last_move)
        save_frame(surface, game_dir, frame_number)

    pygame.quit()
    black, white = count_discs(board)
    return game_dir, frame_number, black, white


def parse_args():
    parser = argparse.ArgumentParser(description="Generate one Reversi game with minimax and alpha-beta pruning.")
    parser.add_argument("--depth", type=int, default=6, help="Minimax search depth. Default: 6")
    parser.add_argument("--size", type=int, default=900, help="Output image size in pixels. Default: 900")
    parser.add_argument("--games-dir", type=Path, default=Path("games"), help="Directory used to save generated games.")
    parser.add_argument("--games", type=int, default=1, help="Number of games to generate. Default: 1")
    return parser.parse_args()


def main():
    args = parse_args()
    for index in range(1, args.games + 1):
        game_dir, frames, black, white = play_game(args.depth, args.size, args.games_dir)
        winner = "Black" if black > white else "White" if white > black else "Draw"
        print(f"Game {index}/{args.games}: saved {frames} frames to {game_dir}")
        print(f"Final score: Black {black}, White {white}, Winner: {winner}")


if __name__ == "__main__":
    main()
