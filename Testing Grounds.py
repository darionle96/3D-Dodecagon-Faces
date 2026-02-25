import pygame
from pygame.locals import *

from OpenGL.GL import *
from OpenGL.GLU import *

import math

#texture_coords = [(((20/1200),0), ((80/1200),0), ((100/1200),.62), ((49/1200),1), (0,.62) )]*12

texture_coords = [(((120/1200),95/100), ((180/1200),95/100), ((197/1200),38/100), ((150/1200),1/100), (103,38/100))]*12

'''texture_coords = [
     [((20/1200),1/100), ((80/1200),1/100), ((100/1200),.62), ((50/1200),1), (1/100,.62)],  # Face 1
     [((120/1200),1/100), ((180/1200),1/100), ((200/1200),.62), ((150/1200),1), (100,.62)],   # Face 2
     [((220/1200),1/100), ((280/1200),1/100), ((300/1200),.62), ((250/1200),1), (200,.62)],  # Face 3
     [((320/1200),1/100), ((380/1200),1/100), ((400/1200),.62), ((350/1200),1), (300,.62)], # Face 4
     [((420/1200),1/100), ((480/1200),1/100), ((500/1200),.62), ((450/1200),1), (400,.62)],  # Face 5
     [((520/1200),1/100), ((580/1200),1/100), ((600/1200),.62), ((550/1200),1), (500,.62)], # Face 6
     [((620/1200),1/100), ((680/1200),1/100), ((700/1200),.62), ((650/1200),1), (600,.62)],   # Face 7
     [((720/1200),1/100), ((780/1200),1/100), ((800/1200),.62), ((750/1200),1), (700,.62)],   # Face 8
     [((820/1200),1/100), ((880/1200),1/100), ((900/1200),.62), ((850/1200),1), (800,.62)],   # Face 9
     [((920/1200),1/100), ((980/1200),1/100), ((1000/1200),.62), ((950/1200),1), (900,.62)],   # Face 10
     [((1020/1200),1/100), ((1080/1200),1/100), ((1100/1200),.62), ((1050/1200),1), (1000,.62)],     # Face 11
     [((1120/1200),1/100), ((1180/1200),1/100), ((1199/1200),.62), ((1150/1200),1), (1100,.62)]     # Face 12
 ]'''


d = 1
gr = (1 + 5 ** 0.5) / 2
vertices = (
    (d, -d, -d), #0 orange
    (d, d, -d), #1
    (-d, d, -d), #2
    (-d, -d, -d), #3
    (d, -d, d), #4
    (d, d, d), #5
    (-d, -d, d), #6
    (-d, d, d), #7

    (0, d/gr, gr*d), #8 green
    (0, -d/gr, -gr*d), #9
    (0, -d/gr, gr*d), #10
    (0, d/gr, -gr*d), #11

    (d/gr, gr*d, 0), #12 blue
    (-d/gr, -gr*d, 0), #13
    (-d/gr, gr*d, 0), #14
    (d/gr, -gr*d, 0), #15

    (gr*d, 0, d/gr), #16 pink
    (-gr*d, 0, -d/gr), #17
    (-gr*d, 0, d/gr), #18
    (gr*d, 0, -d/gr) #19
    )

edges = (
    (0,15), (0,9), (0,19), 
    (1,11), (1,12),(1,19), 
    (2,14), (2,11), (2,17), 
    (3,9),(3,13), (3,17),
    (4,10), (4,15), (4,16),
    (5,8), (5,12), (5,16), 
    (6,10), (6,13), (6,18),
    (7,8), (7,14), (7,18),

    (12,14), (13,15), # blue edges
    (19,16), (17,18), # pink edges
    (11,9), (8,10) # green edges
    )

surfaces = ((0,9,11,1,19), (1,11,2,14,12), (1,12,5,16,19), (2,11,9,3,17), (0,15,13,3,9), (0,19,16,4,15),
            (3,13,6,18,17), (2,17,18,7,14), (14,7,8,5,12), (6,10,8,7,18), (4,10,6,13,15), (4,16,5,8,10))

forced = False

def Dodecahedron(vx,vy,vz,texture):
    
    glColor(1,1,1) # white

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
    textureSurface = pygame.image.load('dec_text_3.png')
    textureData = pygame.image.tostring(textureSurface, "RGBA", 0)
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
    tilt = 15 + 10 * math.cos(angle * math.pi/180) # Tilt as we rotate
    glRotate(tilt, 1, 0, 0) # Tilt a bit to be easier to see
    angle = (angle + 1) % 360
    glRotatef(angle, 0, 0, 1) # Rotate around the box's vertical axis
    Dodecahedron(0,0,0,texture_coords)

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