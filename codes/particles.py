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
            'size': random.randint(3, 8),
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

        particle['age'] += 1

        pygame.draw.rect(
            settings.screen,
            (255, 255, 255),
            (int(particle['x']), int(particle['y']), particle['size'], particle['size'])
        )

        if particle['age'] >= particle['lifetime']:
            particleList.remove(particle)