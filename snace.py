import pygame
import random

pygame.init()

cell =30
cols,rows =20 ,30
width =cols * cell
height = rows * cell
size = cell - 2
bg = (20 ,40 ,30)
green = (80, 200 ,120)
red = (230 ,70 ,70 )
white = ( 240 ,240 ,240)
 
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("snake")
clock = pygame.time.Clock()
font =pygame.font.SysFont("arial", 28)

def random_food(snake):
    while True:
        x= random.randrange(cols)
        y= random.randrange(rows)
        if (x,y) not in snake:
            return (x,y)


snake = [(10,10),(9,10),(8,10)]
dx,dy =1,0
food =random_food(snake)
score =0
running = True

while running:
    clock.tick(10)
    for event in pygame.event.get():
        if event.type ==pygame.quit:
            running= False
        elif event.type== pygame.KEYDOWN:
            key =event.key
            if key== pygame.K_UP and dy == 0:
                dx ,dy = 0 ,-1
            elif key ==pygame.K_DOWN and dy == 0:
                dx,dy = 0,1
            elif key ==pygame.K_LEFT and dy == 0:
                dx,dy = -1 ,0
            elif key ==pygame.K_RIGHT and dy == 0:
                dx,dy = 1, 0

    head = (snake[0][0]+dx ,snake[0][1]+dy)
    x,y =head
    out = x<0 or x>= cols or y <0 or y  >= rows
    if out or head in snake:
        running= False
    snake.insert(0,head)
    if head == food:
        score+=1
        food = random_food(snake)
    else:
        snake.pop()
    screen.fill(bg)
    fx,fy =food
    rect =(fx *cell ,fy *cell ,cell,cell)
    pygame.draw.rect(screen,red,rect)
    for x ,y in snake:
        rect = (x*cell ,y *cell ,size,size)
        pygame.draw.rect(screen,green,rect)
    text =font.render(f"score {score}", True,white)
    screen.blit(text,(10,8))
    pygame.display.flip()

pygame.quit()
print ("Game Over! score:",score)


