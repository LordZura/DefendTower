
import pygame
import random
import math
import settings


particleList = []

particleEffects = {
    "hit": {
        'count': (10, 15),
        'speed': (1.5, 5),
        'width': (3, 8),
        'height': (2, 5),
        'gravity': (0.05, 0.15),
        'friction': (0.98, 0.995),
        'lifetime': (25, 60),
        'colors': [
            (255, 255, 255),
            (255, 240, 180),
            (255, 200, 80)
        ]
    },

    "kill": {
        'count': (25, 35),
        'speed': (2.5, 7),
        'width': (4, 10),
        'height': (2, 6),
        'gravity': (0.03, 0.12),
        'friction': (0.985, 0.997),
        'lifetime': (35, 75),
        'colors': [
            (255, 255, 255),
            (255, 220, 100),
            (255, 140, 50),
            (230, 75, 40)
        ]
    }
}


def createParticle(x, y, effect="hit"):

    particleSettings = particleEffects[effect]

    for i in range(random.randint(*particleSettings['count'])):
        particleAngle = random.uniform(0, 2 * math.pi)
        particleSpeed = random.uniform(*particleSettings['speed'])

        particleList.append({
            'x': x,
            'y': y,
            'velocityX': math.cos(particleAngle) * particleSpeed,
            'velocityY': math.sin(particleAngle) * particleSpeed,
            'width': random.randint(*particleSettings['width']),
            'height': random.randint(*particleSettings['height']),
            'rotation': random.uniform(0, 360),
            'rotationSpeed': random.uniform(-8, 8),
            'gravity': random.uniform(*particleSettings['gravity']),
            'friction': random.uniform(*particleSettings['friction']),
            'age': 0,
            'lifetime': random.randint(*particleSettings['lifetime']),
            'color': random.choice(particleSettings['colors'])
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
        particleSurface.fill((*particle['color'], alpha))

        rotatedSurface = pygame.transform.rotate(particleSurface, particle['rotation'])
        particleRect = rotatedSurface.get_rect(center=(int(particle['x']), int(particle['y'])))

        settings.screen.blit(rotatedSurface, particleRect)
