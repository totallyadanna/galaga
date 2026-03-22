import pgzrun

TITLE = "GalaGa Shooter"
HEIGHT = 400
WIDTH = 500

shooter = Actor("jetshooter.png")
bullet = Actor("bullet.png")
shooter.x = 250
shooter.y = 440

# creating group of bugs
bugs = []

# giving the column and rows of them
for x in range(4):
    for y in range(3):
        bug = Actor("bug.png")
        # determines the layout of the bugs
        bug.x = 100 + x * 100
        bug.y = 0 + y * 100
        bugs.append(bug)


def draw():
    screen.fill("#022957")
    ship.draw()
    for i in bugs:
        i.draw()
    for x in bullets:
        x.draw()

def update():
    global bullets
    #movement of the ship
    if keyboard.left:
        shooter.x = shooter.x - 5

    if keyboard.right:
        shooter.x = shooter.x + 5    

    # make the bullet go up continuosly
    for i in bullets:
        i.y -=10

    for a in bugs:
        a.y += 0.5
        for b in bullets:
            if b.colliderect(a):
                bugs.remove(a)
                bullet.remove(b)

def on_keydown():
    global bullets
    if key == keys.SPACE:
        # create the bullet when space key is pressed
        bullet = Actor("bullet.png")
        bullets.append(bullet)
        # make positions of the bullet aand ship the same
        bullet.x = jetshooter.x
        bullet.y = jetshooter.y

pgzrun.go()

