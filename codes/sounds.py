import soundService


shootSound = soundService.createTone(900, 0.07, 0.18, "square", 350)
hitSound = soundService.createTone(180, 0.06, 0.25, "noise")
killSound = soundService.createTone(650, 0.18, 0.22, "triangle", 120)

purchaseSound = soundService.createSequence([
    (440, 0.07),
    (660, 0.11)
], 0.18, "square")

loseSound = soundService.createSequence([
    (330, 0.18, 260),
    (247, 0.18, 190),
    (165, 0.45, 70)
], 0.22, "triangle")

purchaseFailed = soundService.createSequence([
    (420, 0.09, 300),
    (260, 0.16, 150)
], 0.22, "square")


def playSound(which):
    which.play()