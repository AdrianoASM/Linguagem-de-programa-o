import pygame
print('Setup start')
pygame.init()


window = pygame.display.set_mode(size=(800, 600))

print ('Setup done')

print ('Loop Start')

while True:
    # Check for all events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            print('Quitting...')
            pygame.quit()
            quit() #end pygame
