import pygame
import random
import math
import settings


particleList = []


def createParticle(x, y):

    for i in range(random.randint(10, 15)):
        particleAngle = random.uniform(0, 2 * math.pi)
        particleSpeed = random.uniform(1.5, 5)

        particleList.append({
            'x': x,
            'y': y,
            'velocityX': math.cos(particleAngle) * particleSpeed,
            'velocityY': math.sin(particleAngle) * particleSpeed,
            'width': random.randint(3, 8),
            'height': random.randint(2, 5),
            'rotation': random.uniform(0, 360),
            'rotationSpeed': random.uniform(-8, 8),
            'gravity': random.uniform(0.05, 0.15),
            'friction': random.uniform(0.98, 0.995),
            'age': 0,
            'lifetime': random.randint(25, 60)
        })


def updateParticles():

    for particle in particleList[:]:

        particle['x'] += particle['velocityX']
        particle['y'] += particle['velocityY']

        particle['velocityY'] += particle['gravity']

        particle['velocityX'] *= particle['friction']
        particle['velocityY'] *= particle['friction']

        particle['rotation'] += particle['rotationSpeed']

        particle['age'] += 1

        if particle['age'] >= particle['lifetime']:
            particleList.remove(particle)
            continue

        progress = particle['age'] / particle['lifetime']

        currentWidth = max(1, int(particle['width'] * (1 - progress)))
        currentHeight = max(1, int(particle['height'] * (1 - progress)))
        alpha = int(255 * (1 - progress))

        particleSurface = pygame.Surface((currentWidth, currentHeight), pygame.SRCALPHA)
        particleSurface.fill((255, 255, 255, alpha))

        rotatedSurface = pygame.transform.rotate(particleSurface, particle['rotation'])
        particleRect = rotatedSurface.get_rect(center=(int(particle['x']), int(particle['y'])))

        settings.screen.blit(rotatedSurface, particleRect)