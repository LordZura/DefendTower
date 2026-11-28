import math
import random
import pygame

import settings
import gameData
import sounds


def waves():
    if not gameData.currentWaveProgressing:
        gameData.currentWaveProgressing = True

        enemyAmount = int(settings.firstWaveMinimum * (settings.progressingMultiplier ** (gameData.currentWave - 1)))

        if gameData.currentWave > 1:
            gameData.enemyDifficulty = settings.enemyDifficultyMultiplier * gameData.currentWave 

        for i in range(enemyAmount):
            createEnemy()


def createEnemy():
    enemySpeed = gameData.enemyStats['speed'] * (gameData.enemyDifficulty * 0.75)
    enemyHealth = gameData.enemyStats['health'] * gameData.enemyDifficulty
    enemyDamage = gameData.enemyStats['damage'] * gameData.enemyDifficulty
    enemyRadius = 20
    enemyPoints = 5

    angle = random.uniform(0, 2 * math.pi)
    enemyDistance = random.uniform(settings.enemySpawnDistance, settings.enemySpawnDistance * 2.2)


    enemyX = gameData.playerX + math.cos(angle) * enemyDistance
    enemyY = gameData.playerY + math.sin(angle) * enemyDistance

    distanceX = gameData.playerX - enemyX
    distanceY = gameData.playerY - enemyY

    moveAngle = math.atan2(distanceY, distanceX)

    gameData.enemies.append({
        'x': enemyX,
        'y': enemyY,
        'speed': enemySpeed,
        'health': enemyHealth,
        'maxHealth': enemyHealth,
        'radius': enemyRadius,
        'angle': moveAngle,
        'points': enemyPoints,
        'damage': enemyDamage
    })


def drawEnemy():
    for enemy in gameData.enemies:

        angle = enemy['angle']
        speed = enemy['speed']

        movementX = math.cos(angle) * speed
        movementY = math.sin(angle) * speed

        enemyX = enemy['x']
        enemyY = enemy['y']

        enemyX += movementX
        enemyY += movementY

        enemyRadius = enemy['radius']

        healthPercent = max(0, enemy['health']) / enemy['maxHealth']
        enemyColor = (int(110 + 145 * healthPercent), 0, 0)

        pygame.draw.circle(
            settings.screen,
            enemyColor,
            (int(enemyX), int(enemyY)),
            enemyRadius
        )

        enemy['x'] = enemyX
        enemy['y'] = enemyY
