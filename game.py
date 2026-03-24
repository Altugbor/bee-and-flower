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
    screen.draw.text("score:{}".format(score),topright=(550,30),color="black")
    if gameover:
        screen.clear()
        screen.fill((0,0,0))
        screen.draw.text("GAME OVER,final score:{}".format (score),center=(300,250),color="black",fontsize=50)
def moveflower():
    flower.x=random.randint(50,550)
    flower.y=random.randint(50,450)
def update():
    global score
    if keyboard.up:
        bee.y=bee.y-10
    if keyboard.down:
        bee.y=bee.y+10
    if keyboard.right:
        bee.x=bee.x+10
    if keyboard.left:
        bee.x=bee.x-10
    if bee.colliderect(flower):
        score=score+10
        moveflower()
def timeup():
    global gameover
    gameover=True
clock.schedule(timeup,30)
pgzrun.go()
