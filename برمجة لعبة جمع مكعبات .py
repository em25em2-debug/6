import pygame
import random

# تهيئة pygame
pygame.init()

# إعدادات الشاشة كاملة للهاتف
width, height = 400, 600
screen = pygame.display.set_mode((width, height), pygame.FULLSCREEN)
pygame.display.set_caption("لعبة مطاردة النقاط باللمس")

# ألوان
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# اللاعب
player_size = 50
player_x = width // 2 - player_size // 2
player_y = height // 2 - player_size // 2

# النقاط
point_size = 30
point_x = random.randint(0, width - point_size)
point_y = random.randint(0, height - point_size)

# النقاط المكتسبة
score = 0
font = pygame.font.SysFont(None, 36)

# اللعبة تعمل
running = True
clock = pygame.time.Clock()

while running:
    screen.fill(WHITE)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        # تحريك اللاعب باللمس
        if event.type == pygame.FINGERDOWN or event.type == pygame.FINGERMOTION:
            touch_x = int(event.x * width)
            touch_y = int(event.y * height)
            player_x = touch_x - player_size // 2
            player_y = touch_y - player_size // 2

            # ضبط اللاعب داخل الشاشة
            player_x = max(0, min(width - player_size, player_x))
            player_y = max(0, min(height - player_size, player_y))
    
    # التحقق من جمع النقطة
    if (player_x < point_x + point_size and player_x + player_size > point_x and
        player_y < point_y + point_size and player_y + player_size > point_y):
        score += 1
        point_x = random.randint(0, width - point_size)
        point_y = random.randint(0, height - point_size)
    
    # رسم اللاعب والنقطة
    pygame.draw.rect(screen, BLUE, (player_x, player_y, player_size, player_size))
    pygame.draw.rect(screen, RED, (point_x, point_y, point_size, point_size))
    
    # رسم النقاط المكتسبة
    score_text = font.render(f"النقاط: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()