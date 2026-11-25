import pygame
import random
import math
import settings

def createParticle(x, y):
    particleX,particleY = x,y

    for i in range(random.randint(10, 15)):
        drawParticle(particleX, particleY)


def drawParticle(x,y):
    particleSize = random.uniform(5, 15)
    particleAngle = random.uniform(0, 2 * math.pi)
    particleDistance = random.uniform(0, 10)

    particleX = int(x + math.cos(particleAngle) * particleDistance)
    particleY = int(y + math.sin(particleAngle) * particleDistance)

    pygame.draw.rect(settings.screen, (255, 255, 255), (particleX, particleY, int(particleSize), int(particleSize)))