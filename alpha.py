import pygame
import sys
import time
import os

# Initialize pygame
pygame.init()

# Screen dimensions for 480x272 display
WIDTH, HEIGHT = 480, 272
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Alpha Blending Demo")

# Colors
LARGE_ALPHA = (30, 30, 60, 180)  # RGBA for the larger rectangle
SMALL_ALPHA = (80, 120, 200, 160)  # RGBA for the smaller rectangle
TEXT_COLOR = (240, 240, 240)

# Fonts - using smaller fonts for the smaller screen


font =  pygame.font.Font("RobotoCondensed-Light.ttf", 20)
small_font =  pygame.font.Font("RobotoCondensed-Light.ttf", 16)

def draw_rect_alpha(surface, color, rect, border_radius=0):
    """Draw a rectangle with alpha transparency that blends with existing content"""
    shape_surf = pygame.Surface(pygame.Rect(rect).size, pygame.SRCALPHA)
    pygame.draw.rect(shape_surf, color, shape_surf.get_rect(), border_radius=border_radius)
    surface.blit(shape_surf, rect)

def main():
    clock = pygame.time.Clock()
    background = pygame.image.load("background.png").convert()
    if background.get_size() != (WIDTH, HEIGHT):
    	background = pygame.transform.scale(background, (WIDTH, HEIGHT))

    
    # Main message areas - adjusted for smaller screen
    large_rect = pygame.Rect(40, 40, 400, 180)
    small_rect = pygame.Rect(60, 70, 360, 70)
    
    # For demonstration - show what happens with the incorrect approach
    show_incorrect_approach = False
    last_toggle_time = time.time()
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
        
        # Toggle every 5 seconds
        current_time = time.time()
        if current_time - last_toggle_time >= 5:
            show_incorrect_approach = not show_incorrect_approach
            last_toggle_time = current_time
        
        # Draw background
        screen.blit(background, (0, 0))
        
        if show_incorrect_approach:
            # Draw the rectangles directly (incorrect approach)
            draw_rect_alpha(screen, LARGE_ALPHA, large_rect, 10)
            draw_rect_alpha(screen, SMALL_ALPHA, small_rect, 5)
            
            # Draw text - split into multiple lines for smaller screen
            text = font.render("Incorrect: Overwrites alpha", True, TEXT_COLOR)
            screen.blit(text, (large_rect.x + 10, large_rect.y + 10))
            
            text2 = small_font.render("Small rectangle replaces alpha below", True, TEXT_COLOR)
            screen.blit(text2, (WIDTH//2 - text2.get_width()//2, large_rect.y + 35))
        else:
            # Correct approach: Draw to a temporary surface first
            temp_surface = screen.copy()
            
            # Draw the larger rectangle first
            draw_rect_alpha(temp_surface, LARGE_ALPHA, large_rect, 10)
            
            # Then draw the smaller rectangle (will blend correctly)
            draw_rect_alpha(temp_surface, SMALL_ALPHA, small_rect, 5)
            
            # Now draw the temporary surface to the screen
            screen.blit(temp_surface, (0, 0))
            
            # Draw text - split into multiple lines for smaller screen
            text = font.render("Correct: Preserves alpha", True, TEXT_COLOR)
            screen.blit(text, (large_rect.x + 10, large_rect.y + 10))
            
            text2 = small_font.render("Small rectangle blends with larger one", True, TEXT_COLOR)
            screen.blit(text2, (WIDTH//2 - text2.get_width()//2, large_rect.y + 35))
        
        # Draw instructions
        instructions = font.render("Alpha Blending Demo", True, (220, 220, 220))
        screen.blit(instructions, (WIDTH//2 - instructions.get_width()//2, 10))
        
        # Draw countdown timer
        time_left = 5 - (current_time - last_toggle_time)
        countdown_text = small_font.render(f"Toggle in: {time_left:.1f}s", True, (220, 220, 220))
        screen.blit(countdown_text, (WIDTH//2 - countdown_text.get_width()//2, HEIGHT - 20))
        
        # Draw the rectangles outlines for clarity
        pygame.draw.rect(screen, (255, 255, 255), large_rect, 1, 10)
        pygame.draw.rect(screen, (255, 255, 255), small_rect, 1, 5)
        
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
