import pygame

import gameData
import upgrades
import settings
import sounds



buttonWidth = 170
buttonHeight = 55

buttonRect1 = pygame.Rect(settings.screenX + settings.buttonOffset, 100, buttonWidth, buttonHeight)
buttonRect2 = pygame.Rect(settings.screenX + settings.buttonOffset, 100 + settings.buttonGap, buttonWidth, buttonHeight)
buttonRect3 = pygame.Rect(settings.screenX + settings.buttonOffset, 100 + settings.buttonGap*2, buttonWidth, buttonHeight)
buttonRect4 = pygame.Rect(settings.screenX + settings.buttonOffset, 100 + settings.buttonGap*3, buttonWidth, buttonHeight)


def drawMenu():
    # menu background
    pygame.draw.rect(settings.screen, settings.menuBackground, (settings.screenX, 0, settings.menuX, settings.screenY))

    # menu separator
    pygame.draw.line(settings.screen, (100, 100, 110),
                     (settings.screenX, 0), (settings.screenX, settings.screenY), 2)

    # menu title
    menuTitle = settings.menuFont.render("UPGRADES", True, settings.menuTextColor)
    settings.screen.blit(menuTitle, (settings.screenX + 35, 30))

    # upgrade buttons
    drawButton("Increase Damage", "damage", buttonRect1)
    drawButton("Increase Fire Rate", "firerate", buttonRect2)
    drawButton("Regeneration", "regeneration", buttonRect3)
    drawButton("Penetration", "penetration", buttonRect4)


def drawButton(buttonText, upgradeType, buttonRect):

    buttonColor = settings.buttonColor

    if buttonRect.collidepoint(pygame.mouse.get_pos()):
        buttonColor = settings.buttonHoverColor

    # button background
    pygame.draw.rect(
        settings.screen,
        buttonColor,
        buttonRect,
        border_radius = 5
    )

    # button border
    pygame.draw.rect(
        settings.screen,
        settings.buttonBorder,
        buttonRect,
        3,
        border_radius = 5
    )

    # button text
    text = settings.buttonFont.render(buttonText, True, settings.menuTextColor)

    textX = buttonRect.x + (buttonWidth - text.get_width()) // 2
    textY = buttonRect.y + 10

    settings.screen.blit(text, (textX, textY))

    cost = gameData.upgradeCosts[upgradeType]

    costColor = settings.unaffordableColor

    if cost <= gameData.points:
        costColor = settings.affordableColor

    costText = settings.buttonFont.render(f"Cost: {cost}", True, costColor)

    costX = buttonRect.x + (buttonWidth - costText.get_width()) // 2
    costY = buttonRect.y + 31

    settings.screen.blit(costText, (costX, costY))


def buttonClickCheck():
    mouseXY = pygame.mouse.get_pos()
    
    if buttonRect1.collidepoint(mouseXY):
        buyUpgrade("damage")
    elif buttonRect2.collidepoint(mouseXY):
        buyUpgrade("firerate")
    elif buttonRect3.collidepoint(mouseXY):
        buyUpgrade("regeneration")
    elif buttonRect4.collidepoint(mouseXY):
        buyUpgrade("penetration")


def buyUpgrade(upgradeType):
    cost = gameData.upgradeCosts[upgradeType]

    if cost <= gameData.points:
        upgrades.upgrade(upgradeType)
        gameData.points -= cost
        gameData.upgradeCosts[upgradeType] = int(cost * settings.buttonCostMultiplier)
        sounds.playSound(sounds.purchaseSound)
    else:
        purchaseFailed()


def purchaseFailed():
    sounds.playSound(sounds.purchaseFailed)