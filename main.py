import pygame
import random
import sys
import asyncio
from pygame.locals import *

# Initialize pygame
pygame.init()

# Constants
BOARD_SIZE = 3
TILE_SIZE = 100
WINDOW_SIZE = BOARD_SIZE * TILE_SIZE
FPS = 30

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)

async def main():
    # Load and split the image
    try:
        tiles = await load_and_split_image("puzzle_image.jpg", BOARD_SIZE, BOARD_SIZE)
    except:
        print("Error loading image, using numbers instead.")
        tiles = [pygame.Surface((TILE_SIZE, TILE_SIZE)) for _ in range(BOARD_SIZE * BOARD_SIZE)]
        for i in range(BOARD_SIZE * BOARD_SIZE - 1):
            font = pygame.font.SysFont(None, 48)
            text = font.render(str(i + 1), True, BLACK)
            tiles[i].fill(WHITE)
            tiles[i].blit(text, (TILE_SIZE // 3, TILE_SIZE // 3))

    # Initialize the board and screen
    board = initialize_board()
    screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
    pygame.display.set_caption("Sliding Puzzle")
    clock = pygame.time.Clock()

    # Main game loop
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            elif event.type == MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                col, row = x // TILE_SIZE, y // TILE_SIZE
                index = row * BOARD_SIZE + col
                if index < len(board):
                    move_tile(board, index)

        screen.fill(BLACK)
        draw_board(screen, board, tiles)
        if is_solved(board):
            font = pygame.font.SysFont(None, 72)
            text = font.render("Solved!", True, WHITE)
            screen.blit(text, (WINDOW_SIZE // 4, WINDOW_SIZE // 2))
        pygame.display.flip()
        clock.tick(FPS)
        await asyncio.sleep(0)

    pygame.quit()
    sys.exit()

# Load an image and split it into tiles
async def load_and_split_image(image_path, rows, cols):
    img = pygame.image.load(image_path)
    img = pygame.transform.scale(img, (WINDOW_SIZE, WINDOW_SIZE))
    img = pygame.transform.rotate(img, -90)
    tiles = []
    for i in range(rows):
        for j in range(cols):
            rect = (j * TILE_SIZE, i * TILE_SIZE, TILE_SIZE, TILE_SIZE)
            tile = img.subsurface(rect)
            tiles.append(tile)
    return tiles

# Initialize the board
def initialize_board():
    board = list(range(BOARD_SIZE * BOARD_SIZE - 1)) + [None]
    random.shuffle(board)
    while not is_solvable(board):
        random.shuffle(board)
    return board

def is_solvable(board):
    inversions = 0
    for i in range(len(board)):
        for j in range(i + 1, len(board)):
            if board[i] is not None and board[j] is not None and board[i] > board[j]:
                inversions += 1
    return inversions % 2 == 0

def draw_board(screen, board, tiles):
    for i in range(BOARD_SIZE):
        for j in range(BOARD_SIZE):
            index = i * BOARD_SIZE + j
            rect = pygame.Rect(j * TILE_SIZE, i * TILE_SIZE, TILE_SIZE, TILE_SIZE)
            if board[index] is not None:
                screen.blit(tiles[board[index]], rect)
            else:
                pygame.draw.rect(screen, GRAY, rect)

def move_tile(board, index):
    empty_index = board.index(None)
    if (abs(index // BOARD_SIZE - empty_index // BOARD_SIZE) == 1 and index % BOARD_SIZE == empty_index % BOARD_SIZE) or \
       (abs(index % BOARD_SIZE - empty_index % BOARD_SIZE) == 1 and index // BOARD_SIZE == empty_index // BOARD_SIZE):
        board[index], board[empty_index] = board[empty_index], board[index]

def is_solved(board):
    return board == list(range(BOARD_SIZE * BOARD_SIZE - 1)) + [None]

if __name__ == "__main__":
    asyncio.run(main())
