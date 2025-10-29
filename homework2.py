import pgzrun
import random
TITLE='ninja game'
WIDTH=400
HEIGHT=400
ninja=Actor('ninja')
ninja.pos=200,300
hero=Actor('hero')
hero.pos=200,340
message=''
score=0
def draw():
    screen.fill('blue')
    ninja.draw()
    hero.draw()
    screen.draw.text(message, center=(70,20),color='white',fontsize=32)
    screen.draw.text('Score:'+str(score), center=(330,20),color='white',fontsize=32)
def on_mouse_down(pos):
    global message
    global score
    if ninja.collidepoint(pos):
        ninja.x=random.randint(50,250)
        ninja.y=random.randint(50,250)
        message='hit ninja +1!'
        score+=1
    else:
        message='missed ninja -1'
        score-=1
pgzrun.go()
