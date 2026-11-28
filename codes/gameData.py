import settings

# player
playerX = settings.screenX // 2
playerY = settings.screenY // 2

# bullets
bullets = []
bulletDamage = 5
penetration = 0

# enemies
enemies = []

currentWave = 1
currentWaveProgressing = False

firerate = 1000
lastShot = 0

points = 0

upgradeCosts = {
    "damage": settings.button1Cost,
    "firerate": settings.button2Cost,
    "regeneration": settings.button3Cost,
    "penetration": settings.button4Cost
}

enemyStats = settings.enemyStartingStats.copy()

enemyDifficulty = 1

playerMaxHealth = 1000
playerHealth = playerMaxHealth
regen = 0

lost = False


def reset():
    global bulletDamage, penetration, currentWave, currentWaveProgressing
    global firerate, lastShot, points, enemyDifficulty
    global playerHealth, regen, lost

    bullets.clear()
    enemies.clear()

    bulletDamage = 5
    penetration = 0

    currentWave = 1
    currentWaveProgressing = False

    firerate = 1000
    lastShot = 0

    points = 0

    upgradeCosts["damage"] = settings.button1Cost
    upgradeCosts["firerate"] = settings.button2Cost
    upgradeCosts["regeneration"] = settings.button3Cost
    upgradeCosts["penetration"] = settings.button4Cost

    enemyDifficulty = 1

    playerHealth = playerMaxHealth
    regen = 0

    lost = False