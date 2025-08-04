import pygame
import random
import time

# Initialize pygame
pygame.init()

# Set up the screen
width = 600
height = 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Memory Game (Concentration)")

# Colors
blue = (50, 153, 213)
white = (255, 255, 255)
black = (0, 0, 0)
red = (213, 50, 80)

# Card settings
card_width = 100
card_height = 100
margin = 10
grid_size = (4, 4)  # 4x4 grid
num_pairs = (grid_size[0] * grid_size[1]) // 2

# Load images (or use numbers as placeholders)
card_images = [pygame.image.load(f"card{i}.png") for i in range(1, num_pairs + 1)]
card_images *= 2  # Create pairs of images
random.shuffle(card_images)

# Fonts
font = pygame.font.SysFont('Arial', 25)

def draw_card(x, y, image=None):
    pygame.draw.rect(screen, blue, (x, y, card_width, card_height))
    if image:
        screen.blit(image, (x, y))
    else:
        pygame.draw.line(screen, black, (x, y), (x + card_width, y + card_height), 2)
        pygame.draw.line(screen, black, (x + card_width, y), (x, y + card_height), 2)

def display_message(msg, color, y_offset=0):
    mesg = font.render(msg, True, color)
    screen.blit(mesg, [width // 6, height // 3 + y_offset])

def main():
    clock = pygame.time.Clock()
    first_card = None
    second_card = None
    flipped_cards = []
    game_over = False

    # Create card grid with positions
    card_positions = [(i * (card_width + margin), j * (card_height + margin)) for j in range(grid_size[1]) for i in range(grid_size[0])]
    
    while not game_over:
        screen.fill(white)
        
        # Draw the cards
        for idx, (x, y) in enumerate(card_positions):
            if idx in flipped_cards:
                draw_card(x, y, card_images[idx])
            else:
                draw_card(x, y)

        # Check for matching pairs
        if len(flipped_cards) == num_pairs * 2:
            display_message("You Win!", black)
            pygame.display.update()
            time.sleep(2)
            game_over = True

        # Check events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            elif event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                card_index = None
                for idx, (x, y) in enumerate(card_positions):
                    if x <= pos[0] <= x + card_width and y <= pos[1] <= y + card_height:
                        card_index = idx
                        break
                
                if card_index is not None and card_index not in flipped_cards:
                    flipped_cards.append(card_index)
                    if first_card is None:
                        first_card = card_index
                    elif second_card is None:
                        second_card = card_index

                    # Check if both cards match
                    if first_card is not None and second_card is not None:
                        if card_images[first_card] != card_images[second_card]:
                            time.sleep(1)
                            flipped_cards.remove(first_card)
                            flipped_cards.remove(second_card)
                        first_card = second_card = None

        pygame.display.update()
        clock.tick(30)

    pygame.quit()
    quit()

if __name__ == "__main__":
    main()
