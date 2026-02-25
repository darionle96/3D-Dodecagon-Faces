import pygame
from pygame.locals import *

from OpenGL.GL import *
from OpenGL.GLU import *

import math

'''
vertices = ((1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, -1),
            (1, -1, 1), (1, 1, 1), (-1, -1, 1), (-1, 1, 1))


edges = ((0,1), (0,3), (0,4), (2,1), (2,3), (2,7), (6,3), (6,4),
         (6,7), (5,1), (5,4), (5,7))
'''

cA = math.cos((2*math.pi)/5)
cB = math.cos((math.pi)/5)
sA = math.sin((2*math.pi)/5)
sB = math.sin((4*math.pi)/5)

phi = (1 + math.sqrt(5))/2
k = 1/math.sqrt(3)

vertices = (
    
    (k, k, k),#12, 0
    (-k, k, k),#13, 1
    (k, -k, k),#2, 2
    (-k, -k, k),#5, 3

    (k, k, -k),#16, 4
    (-k, k, -k),#19, 5
    (k, -k, -k),#8, 6
    (-k,-k,-k),#9, 7

    (0, k/phi, k*phi),#6, 8
    (0, k/phi, -k*phi),#20, 9
    (0, -k/phi, k*phi),#1, 10
    (0, -k/phi, -k*phi),#15, 11

    (k/phi, k*phi, 0),#17, 12
    (k/phi, -k*phi, 0),#3, 13
    (-k/phi, k*phi, 0),#18, 14
    (-k/phi, -k*phi, 0),#4, 15

    (k*phi, 0, k/phi),#7, 16
    (k*phi, 0, -k/phi),#11, 17
    (-k*phi, 0, k/phi),#10, 18
    (-k*phi, 0, -k/phi)#14, 19
    )

edges = (
    (0, 8), (0, 12), (0, 16), (1, 8), (1, 14), (1, 18), 
    (2, 10), (2, 13), (2, 16), (3, 10), (3, 15), (3, 18), 
    (4, 9), (4, 12), (4, 17), (5, 9), (5, 14), (5, 19), 
    (6, 11), (6, 13), (6, 17), (7, 11), (7, 15), (7, 19), 
    (8, 10), (9, 11), (12, 14), (13, 15), (16, 17), (18, 19)
    )

#U, U/f, D/f, D/b, U/b
texture_coords = [((0, 1), (sA, cA), (sB,-cB), (-sB, -cB), (-sA,cA))]*12


surfaces = ((10,2,13,15,3),
            (10,3,18,1,8), (), (2,16,17,6,13), (), (),
            (), (0,12,4,17,16), (), (7,11,9,5,19), (),
            ()
        )


forced = False
def Dodec(vx,vy,vz,texture):
    

    for surface_index,surface in enumerate(surfaces):
        glBegin(GL_POLYGON)
        for vertex_index,vertex in enumerate(surface):
            glTexCoord2fv(texture[surface_index][vertex_index])
            glVertex3fv(vertices[vertex])
        glEnd()
    
    
    glBegin(GL_LINES)
    for edge in edges:
        for vertex in edge:
            glVertex3fv(vertices[vertex])
    glEnd()


def loadTexture():
    textureSurface = pygame.image.load('OneToTwelve.png')
    textureData = pygame.image.tostring(textureSurface, "RGBA", 1)
    width = textureSurface.get_width()
    height = textureSurface.get_height()

    glEnable(GL_TEXTURE_2D)
    texid = glGenTextures(1)

    glBindTexture(GL_TEXTURE_2D, texid)
    glTexImage2D(GL_TEXTURE_2D, 0, GL_RGB, width, height,
                 0, GL_RGBA, GL_UNSIGNED_BYTE, textureData)

    glTexParameterf(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT)
    glTexParameterf(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT)
    glTexParameterf(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST)
    glTexParameterf(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST)

    return texid


pygame.init()
display = (800, 800)
scree = pygame.display.set_mode(display, DOUBLEBUF | OPENGL)


glEnable(GL_DEPTH_TEST)
glEnable(GL_LIGHTING)
glShadeModel(GL_SMOOTH)
glEnable(GL_COLOR_MATERIAL)
glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)

glEnable(GL_LIGHT0)
glLightfv(GL_LIGHT0, GL_AMBIENT, [0.5, 0.5, 0.5, 1])
glLightfv(GL_LIGHT0, GL_DIFFUSE, [1.0, 1.0, 1.0, 1])


glMatrixMode(GL_PROJECTION)
gluPerspective(45, (display[0]/display[1]), 0.1, 50.0)

glMatrixMode(GL_MODELVIEW)
gluLookAt(0, -8, 0, 0, 0, 0, 0, 0, 1)
viewMatrix = glGetFloatv(GL_MODELVIEW_MATRIX)
glLoadIdentity()

loadTexture()

run = True
angle = 0 # Rotation angle about the vertical axis
glColor(1,1,1,1)

while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN: # Capture an escape key press to exit
            if event.key == pygame.K_ESCAPE or event.key == pygame.K_RETURN:
                run = False

    # init model view matrix
    glLoadIdentity()

    # apply view matrix
    glMultMatrixf(viewMatrix)

    glClear(GL_COLOR_BUFFER_BIT|GL_DEPTH_BUFFER_BIT)

    glPushMatrix()
    glColor(1,1,1,1)
    tilt =  + 10 * math.cos(angle * math.pi/180) # Tilt as we rotate
    glRotate(tilt, 1, 0, 0) # Tilt a bit to be easier to see
    angle = (angle + 1) % 360
    glRotatef(angle, 0, 0, 1) # Rotate around the box's vertical axis
    Dodec(0,0,0,texture_coords)

    glColor4f(0.5, 0.5, 0.5, 1)
    glBegin(GL_QUADS)
    glVertex3f(-10, -10, -2)
    glVertex3f(10, -10, -2)
    glVertex3f(10, 10, -2)
    glVertex3f(-10, 10, -2)
    glEnd()

    glPopMatrix()

    pygame.display.flip()
    pygame.time.wait(30)

pygame.quit()