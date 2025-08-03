import pygame
import sys
import copy

pygame.init()
clock = pygame.time.Clock()

ROW_LENGTH = 50
COLUMN_LENGTH = 35


running = False
Generation = 0
Alive = 0

def change_cell_colour():
    global Alive
    if pygame.mouse.get_pressed()[0]:  #Checking which cell clicked
        for row in range(ROW_LENGTH):
            for column in range(COLUMN_LENGTH):
                if Cells[row][column][0].collidepoint(pygame.mouse.get_pos()) and Cells[row][column][1]=='Dead': #Changing dead cell-> alive
                    Cells[row][column][1] = 'Alive'
                    pygame.draw.rect(screen, 'White', Cells[row][column][0])
                    Alive+=1

def check_alive_num():
    global Alive
    alive = 0
    for row in range(ROW_LENGTH):
        for column in range(COLUMN_LENGTH):
            if Cells[row][column][1]=='Alive':
                alive+=1
                
    Alive = alive
    
                    
def new_gen():
    global Generation
    Generation+=1
    for row in range(ROW_LENGTH):
        for column in range(COLUMN_LENGTH):
            if Cells[row][column][1]=='Alive':
                pygame.draw.rect(screen, 'White', Cells[row][column][0])
            else:
                pygame.draw.rect(screen, 'Black', Cells[row][column][0])
                
    check_alive_num()

def refresh():
    global Cells
    global running
    global Generation
    global Alive
    if pygame.mouse.get_pressed()[0] and refresh_button.collidepoint(pygame.mouse.get_pos()):
        Generation = 0
        Alive = 0
        pygame.draw.rect(screen, 'dark gray', Generation_rect)
        pygame.draw.rect(screen, 'dark gray', Alive_rect)
        
        running = False
        Cells = []

        for row in range(ROW_LENGTH):
            Row = []
            for column in range(COLUMN_LENGTH):
                cell = [pygame.Rect(row*14 , column*14, 13, 13), 'Dead']
                Row.append(cell)
            Cells.append(Row)

        for row in range(ROW_LENGTH):
            for column in range(COLUMN_LENGTH):
                cell = Cells[row][column][0]
                pygame.draw.rect(screen, 'Black', cell)


def check_alive_cell(ROW, COLUMN, New_Cells):
    alive_neighbours = 0
    for row in range(ROW-1, ROW+2):
        for column in range(COLUMN-1, COLUMN+2):
            if row==ROW and column==COLUMN:
                pass
            elif Cells[row][column][1]=='Alive':
                alive_neighbours+=1
    
    if alive_neighbours<2:
        New_Cells[ROW][COLUMN][1] = 'Dead'
    elif 2<=alive_neighbours<=3:
        pass
    elif alive_neighbours>3:
        New_Cells[ROW][COLUMN][1] = 'Dead'
        
        
def check_dead_cell(ROW, COLUMN, New_Cells):
    alive_neighbours = 0
    for row in range(ROW-1, ROW+2):
        for column in range(COLUMN-1, COLUMN+2):
            if row==ROW and column==COLUMN:
                pass
            elif Cells[row][column][1]=='Alive':
                alive_neighbours+=1
                
    if alive_neighbours==3:
        New_Cells[ROW][COLUMN][1] = 'Alive'
        
def play():
    global Cells
    New_Cells = copy.deepcopy(Cells)
    for row in range(1, ROW_LENGTH-1):
        for column in range(1, COLUMN_LENGTH-1):
            if Cells[row][column][1]=='Alive':
                check_alive_cell(row, column, New_Cells)
            else:
                check_dead_cell(row, column, New_Cells)
                
    Cells = New_Cells
    new_gen()
                    
def start():
    global running
    if pygame.mouse.get_pressed()[0] and start_button.collidepoint(pygame.mouse.get_pos()):
        running = True
        return True
        
def stop():
    global running
    if pygame.mouse.get_pressed()[0] and stop_button.collidepoint(pygame.mouse.get_pos()):
        running = False

# Buttons
screen = pygame.display.set_mode((700,505+50))
screen.fill('dark gray')
pygame.display.set_caption('Game of Life')

stop_button = pygame.Rect(345, 500, 100, 40)
pygame.draw.rect(screen, 'dimgrey', stop_button)

font = pygame.font.SysFont('Comic Sans MS', 30)
stop_text = font.render('Stop', True, 'Black')
stop_rect = stop_text.get_rect(center = (395, 517))

start_button = pygame.Rect(580 ,500, 100, 40)
pygame.draw.rect(screen, 'dimgrey', start_button)

font = pygame.font.SysFont('Comic Sans MS', 30)
start_text = font.render('Start', True, 'Black')
start_rect = start_text.get_rect(center = (630, 517))

refresh_button = pygame.Rect(450 ,500, 125, 40)
pygame.draw.rect(screen, 'dimgrey', refresh_button)

font = pygame.font.SysFont('Comic Sans MS', 30)
refresh_text = font.render('Refresh', True, 'Black')
refresh_rect = refresh_text.get_rect(center = (513, 517))

font = pygame.font.SysFont('Comic Sans MS', 20)
Generation_text = font.render(f'Generation: {Generation}', True, 'Black')
Generation_rect = Generation_text.get_rect(center = (70, 510))
Generation_bg_rect = Generation_rect.inflate(10, 6)
pygame.draw.rect(screen, 'dark gray', Generation_rect)

font = pygame.font.SysFont('Comic Sans MS', 20)
Alive_text = font.render(f'Alive: {Alive}', True, 'Black')
Alive_rect = Alive_text.get_rect(center = (39, 530))
Alive_bg_rect = Alive_rect.inflate(10, 6)
pygame.draw.rect(screen, 'dark gray', Alive_rect)

# Cells setup
Cells = []

for row in range(ROW_LENGTH):
    Row = []
    for column in range(COLUMN_LENGTH):
        cell = [pygame.Rect(row*14 , column*14, 13, 13), 'Dead']
        Row.append(cell)
    Cells.append(Row)

for row in range(ROW_LENGTH):
    for column in range(COLUMN_LENGTH):
        cell = Cells[row][column][0]
        pygame.draw.rect(screen, 'Black', cell)
            



# Making code
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            
    font = pygame.font.SysFont('Comic Sans MS', 20)
    Generation_text = font.render(f'Generation: {Generation}', True, 'Black')
    Generation_rect = Generation_text.get_rect(center = (70, 510))
    Generation_bg_rect = Generation_rect.inflate(10, 6)
    pygame.draw.rect(screen, 'dark gray', Generation_rect)
    
    
    font = pygame.font.SysFont('Comic Sans MS', 20)
    Alive_text = font.render(f'Alive: {Alive}', True, 'Black')
    Alive_rect = Alive_text.get_rect(center = (39, 530))
    Alive_bg_rect = Alive_rect.inflate(10, 6)
    pygame.draw.rect(screen, 'dark gray', Alive_rect)
    
    #Putting text on screen
    screen.blit(start_text, start_rect)
    screen.blit(refresh_text, refresh_rect)
    screen.blit(stop_text, stop_rect)
    screen.blit(Generation_text, Generation_rect)
    screen.blit(Alive_text, Alive_rect)
    
    change_cell_colour()
    refresh()
    start()
    stop()
    
    if running:
        play()
    
    pygame.display.update()
    clock.tick(60)