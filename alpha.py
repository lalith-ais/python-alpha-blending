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
	
	while (1):

		# Draw background
		screen.blit(background, (0, 0))
		
		
		# Correct approach: Draw to a temporary surface first
		temp_surface = screen.copy()
		
		# Draw the larger rectangle first
		draw_rect_alpha(temp_surface, LARGE_ALPHA, large_rect, 10)
		
		# Then draw the smaller rectangle (will blend correctly)
		draw_rect_alpha(temp_surface, SMALL_ALPHA, small_rect, 5)
		
		# Now draw the temporary surface to the screen
		screen.blit(temp_surface, (0, 0))
		
		# Draw text - split into multiple lines for smaller screen
		text = font.render("Preserves alpha", True, TEXT_COLOR)
		screen.blit(text, (large_rect.x + 10, large_rect.y ))
		
		text2 = small_font.render("Small rectangle blends with larger one", True, TEXT_COLOR)
		screen.blit(text2, (WIDTH//2 - text2.get_width()//2, large_rect.y + 35))
		
		# Draw instructions
		instructions = font.render("Alpha Blending Demo", True, (220, 220, 220))
		screen.blit(instructions, (WIDTH//2 - instructions.get_width()//2, 10))
		
		
		
		# Draw the rectangles outlines for clarity
		pygame.draw.rect(screen, (255, 255, 255), large_rect, 1, 10)
		pygame.draw.rect(screen, (255, 255, 255), small_rect, 1, 5)
		
		pygame.display.flip()
		clock.tick(60)
    
	pygame.quit()
	sys.exit()

if __name__ == "__main__":
    main()
