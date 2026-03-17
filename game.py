import pgzrun
import random
WIDTH=600
HEIGHT=500
score=0
gameover=False
bee=Actor("bee")
bee.pos=200,200
flower=Actor("flower")
flower.pos=100,100
def draw():
    screen.clear()
    screen.fill((0,255,255))
    bee.draw()
    flower.draw()
def moveflower():
    flower.x=random.randint(50,550)
    flower.y=random.randint(50,450)
def update():
    global score
    if keyboard.up:
        bee.y=bee.y-2
    if keyboard.down:
        bee.y=bee.y+2
    if keyboard.right:
        bee.x=bee.x+2
    if keyboard.left:
        bee.x=bee.x-2
    if bee.colliderect(flower):
        score=score+10
        moveflower() 
pgzrun.go()