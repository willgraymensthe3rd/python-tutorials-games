"""
Simple Terminal Chess vs AI
- Rules/legality by python-chess
- AI: minimax with alpha-beta pruning
- Input formats: UCI (e.g., e2e4) or SAN (e.g., Nf3, exd5, Qh5+)
"""

import chess  # pip install python-chess
import math
import sys
from typing import Optional, Tuple

# -----------------------------
# CONFIG
# -----------------------------
SEARCH_DEPTH = 3  # Increase to 4 for stronger AI (slower), 2 for faster/weaker

# -----------------------------
# EVALUATION (How the AI "scores" a position)
# -----------------------------
# Base material values (centipawns): positive = good for White, negative = good for Black
PIECE_VALUES = {
    chess.PAWN:   100,
    chess.KNIGHT: 320,
    chess.BISHOP: 330,
    chess.ROOK:   500,
    chess.QUEEN:  900,
    chess.KING:     0,  # King value is handled by checkmate detection
}

def evaluate_board(board: chess.Board) -> int:
    """
    Static evaluation from White's perspective.
    +ve score favors White; -ve favors Black.
    """
    # Terminal states first (big swing, no more searching)
    if board.is_checkmate():
        # Side to move has no legal moves and is IN check => side to move is mated.
        return -100_000 if board.turn == chess.WHITE else 100_000
    if board.is_stalemate() or board.is_insufficient_material() or board.can_claim_fifty_moves():
        return 0

    # Material count
    score = 0
    for piece_type, value in PIECE_VALUES.items():
        score += len(board.pieces(piece_type, chess.WHITE)) * value
        score -= len(board.pieces(piece_type, chess.BLACK)) * value

    # Light mobility nudge (cheap): more legal moves = slightly better
    # Note: mobility is from the current perspective; small weight to avoid noise.
    mobility = board.legal_moves.count()
    score += (5 if board.turn == chess.WHITE else -5) * mobility

    return score

# -----------------------------
# MINIMAX with Alpha–Beta
# -----------------------------
def minimax(board: chess.Board, depth: int, alpha: int, beta: int, maximizing: bool) -> Tuple[int, Optional[chess.Move]]:
    """
    Returns (score, best_move) from the current board state.
    - 'maximizing' True means the side to move is trying to maximize the evaluation (White POV).
    """
    # Stop condition: depth reached or game over
    if depth == 0 or board.is_game_over():
        return evaluate_board(board), None

    best_move = None

    # Move ordering: try captures first (usually improves pruning)
    legal_moves = list(board.legal_moves)
    legal_moves.sort(key=lambda m: board.is_capture(m), reverse=True)

    if maximizing:
        value = -math.inf
        for move in legal_moves:
            board.push(move)
            score, _ = minimax(board, depth - 1, alpha, beta, not maximizing)
            board.pop()

            if score > value:
                value = score
                best_move = move

            alpha = max(alpha, value)
            if alpha >= beta:
                break  # Beta cut-off
        return int(value), best_move
    else:
        value = math.inf
        for move in legal_moves:
            board.push(move)
            score, _ = minimax(board, depth - 1, alpha, beta, not maximizing)
            board.pop()

            if score < value:
                value = score
                best_move = move

            beta = min(beta, value)
            if alpha >= beta:
                break  # Alpha cut-off
        return int(value), best_move

def ai_move(board: chess.Board, depth: int) -> chess.Move:
    """
    Chooses the AI's move using minimax from the current board.
    The 'maximizing' flag is set based on whose turn it is (White maximizes, Black minimizes).
    """
    maximizing = (board.turn == chess.WHITE)
    _, move = minimax(board, depth, -math.inf, math.inf, maximizing)
    # Fallback: if for some reason minimax returns None (shouldn't happen), pick any legal move
    return move if move is not None else next(iter(board.legal_moves))

# -----------------------------
# INPUT HELPERS
# -----------------------------
def try_parse_move(board: chess.Board, text: str) -> Optional[chess.Move]:
    """
    Try to parse user input as SAN (e.g. 'Nf3') first, then UCI (e.g. 'e2e4').
    Returns a legal Move or None if invalid.
    """
    text = text.strip()
    if not text:
        return None
    # Try SAN
    try:
        move = board.parse_san(text)
        if move in board.legal_moves:
            return move
    except Exception:
        pass
    # Try UCI
    try:
        move = chess.Move.from_uci(text)
        if move in board.legal_moves:
            return move
    except Exception:
        pass
    return None

def print_board(board: chess.Board) -> None:
    """
    Nicely prints the board. Use board.unicode() if your terminal supports Unicode pieces.
    """
    try:
        print(board.unicode(borders=True))
    except Exception:
        print(board)  # ASCII fallback

# -----------------------------
# GAME LOOP
# -----------------------------
def main() -> None:
    print("\n=== Chess: You vs AI ===")
    # Choose your color
    while True:
        choice = input("Play as (w)hite or (b)lack? ").strip().lower()
        if choice in {"w", "b", "white", "black"}:
            human_is_white = choice.startswith("w")
            break
        print("Type 'w' or 'b'.")

    # Depth: tweak difficulty
    depth_text = input(f"AI depth (default {SEARCH_DEPTH}, higher = stronger & slower): ").strip()
    depth = SEARCH_DEPTH
    if depth_text.isdigit():
        depth = max(1, min(5, int(depth_text)))  # keep within a sensible range

    board = chess.Board()

    # Main loop
    while not board.is_game_over():
        print_board(board)
        print(f"{'White' if board.turn == chess.WHITE else 'Black'} to move.")

        # Human's turn?
        if (board.turn == chess.WHITE) == human_is_white:
            user = input("Your move (e.g., e2e4 or Nf3), or 'quit': ").strip()
            if user.lower() in {"q", "quit", "exit"}:
                print("Goodbye!")
                sys.exit(0)

            move = try_parse_move(board, user)
            if move is None:
                print("❌ Invalid move. Try SAN like 'Nf3' or UCI like 'e2e4'.")
                continue

            board.push(move)
        else:
            
            print("AI is thinking...")
            move = ai_move(board, depth)

            san = board.san(move)   # ✅ get SAN in the current position
            board.push(move)        # then update the board
            print(f"AI plays: {san}\n")


   # Game over summary
    print_board(board)
    result = board.result(claim_draw=True)  # e.g., "1-0", "0-1", "1/2-1/2"
    if board.is_checkmate():
        print("Checkmate!")
    elif board.is_stalemate():
        print("Stalemate.")
    elif board.can_claim_fifty_moves() or board.is_insufficient_material():
        print("Draw by rule.")
    print(f"Result: {result}")

if __name__ == "__main__":
    main()