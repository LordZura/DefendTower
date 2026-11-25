import pygame
import random
import math
import settings


particleList = []


def createParticle(x, y):

    for i in range(random.randint(10, 15)):
        particleAngle = random.uniform(0, 2 * math.pi)
        particleSpeed = 3

        particleList.append({
            'x': x,
            'y': y,
            'velocityX': math.cos(particleAngle) * particleSpeed,
            'velocityY': math.sin(particleAngle) * particleSpeed,
            'age': 0,
            'lifetime': 40
        })


def updateParticles():

    for particle in particleList[:]:

        particle['x'] += particle['velocityX']
        particle['y'] += particle['velocityY']

        particle['age'] += 1

        pygame.draw.rect(
            settings.screen,
            (255, 255, 255),
            (int(particle['x']), int(particle['y']), 5, 5)
        )

        if particle['age'] >= particle['lifetime']:
            particleList.remove(particle)