import pygame

import settings
import gameData
import player
import enemy
import menu
import coolCursor
import particles


def render():
    # renders everything
   
    player.drawBullets()
    enemy.drawEnemy()  
    
    particles.updateParticles()
    

    waveText = settings.font.render(f"Wave: {gameData.currentWave}", True, (255, 255, 255))
    pointsText = settings.font.render(f"Points: {gameData.points}", True, (255, 255, 255))

    displayText(waveText, pointsText)

    enemiesText = settings.buttonFont.render(f"Enemies: {len(gameData.enemies)}", True, (180, 180, 190))
    settings.screen.blit(enemiesText, (20, 50))

    drawHealthBar()
    menu.drawMenu()
    coolCursor.update()
    pygame.draw.circle(settings.screen, (255, 255, 255), (gameData.playerX, gameData.playerY), 20)


def displayText(waveText, pointsText):
    settings.screen.blit(waveText, (20, 20))

    pointsX = settings.screenX - pointsText.get_width() - 20
    settings.screen.blit(pointsText, (pointsX, 20))


def drawHealthBar():
    health = max(0, gameData.playerHealth)
    healthPercent = health / gameData.playerMaxHealth

    barX = (settings.screenX - settings.healthBarWidth) // 2
    barY = 22

    pygame.draw.rect(
        settings.screen,
        (90, 30, 35),
        (barX, barY, settings.healthBarWidth, settings.healthBarHeight)
    )

    pygame.draw.rect(
        settings.screen,
        (60, 170, 80),
        (barX, barY, int(settings.healthBarWidth * healthPercent), settings.healthBarHeight)
    )

    pygame.draw.rect(
        settings.screen,
        settings.buttonBorder,
        (barX, barY, settings.healthBarWidth, settings.healthBarHeight),
        2
    )

    healthText = settings.buttonFont.render(f"{int(health)} / {gameData.playerMaxHealth}", True, (255, 255, 255))
    healthRect = healthText.get_rect(center=(settings.screenX // 2, barY + settings.healthBarHeight // 2))

    settings.screen.blit(healthText, healthRect)


def drawOverlay(title, lines):
    overlay = pygame.Surface((settings.screenX, settings.screenY), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 170))
    settings.screen.blit(overlay, (0, 0))

    titleText = settings.titleFont.render(title, True, (255, 255, 255))
    titleRect = titleText.get_rect(center=(settings.screenX // 2, settings.screenY // 2 - 140))
    settings.screen.blit(titleText, titleRect)

    for i, line in enumerate(lines):
        lineText = settings.font.render(line, True, (200, 200, 210))
        lineRect = lineText.get_rect(center=(settings.screenX // 2, settings.screenY // 2 - 85 + i * 35))
        settings.screen.blit(lineText, lineRect)