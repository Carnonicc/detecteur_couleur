'''
Ce petit programme détecte un objet de couleur (bleu par défaut)
et indique s'il est à gauche, à droite ou au centre de l'image,
avec une zone morte autour du centre.
Pour quitter, appuyez sur la touche q.
'''

import cv2
import numpy as np

ZONE_MORTE=40

def ne_fait_rien(x):
    pass

camera=cv2.VideoCapture(0)
noyau=np.ones((5,5), np.uint8)

cv2.namedWindow("reglage")

# Curseurs pour ajuster en temps réel les bornes min et max
# de la teinte (H), de la saturation (S) et de la luminosité (V) du masque
cv2.createTrackbar("Hmin","reglage",110,179,ne_fait_rien)
cv2.createTrackbar("Hmax","reglage",130,179,ne_fait_rien)
cv2.createTrackbar("Smin","reglage",24,255,ne_fait_rien)
cv2.createTrackbar("Smax","reglage",250,255,ne_fait_rien)
cv2.createTrackbar("Vmin","reglage",97,255,ne_fait_rien)
cv2.createTrackbar("Vmax","reglage",213,255,ne_fait_rien)


while True:
    basse=np.array([cv2.getTrackbarPos('Hmin', 'reglage'),
                    cv2.getTrackbarPos('Smin', 'reglage'),cv2.getTrackbarPos('Vmin', 'reglage')])
    haute=np.array([cv2.getTrackbarPos('Hmax', 'reglage'),
                    cv2.getTrackbarPos('Smax', 'reglage'),cv2.getTrackbarPos('Vmax', 'reglage')])

    reussi,image=camera.read()

    if not reussi:
        break

    image_hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Masque : la couleur choisie apparaît en blanc, tout le reste en noir
    masque=cv2.inRange(image_hsv, basse, haute)             

    # Ouverture : enlève les petits points blancs autour de l'objet
    masque_sans_bruit=cv2.morphologyEx(masque, cv2.MORPH_OPEN, noyau)

    # Fermeture : bouche les petits trous noirs à l'intérieur de l'objet
    masque_propre=cv2.morphologyEx(masque_sans_bruit, cv2.MORPH_CLOSE, noyau)

    # RETR_EXTERNAL : garde seulement les contours extérieurs, ignore ceux à l'intérieur de l'objet
    contours,_=cv2.findContours(masque_propre,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)

    if contours:
        contour = max(contours, key=cv2.contourArea)
        x, y, w, h=cv2.boundingRect(contour)
        cx,cy=x+w//2,y+h//2
        cv2.rectangle(image, (x,y),(x+w, y+h) , (0, 255, 0), 3)
        h_image,l_image,_=image.shape
        cx_image,cy_image=l_image//2,h_image//2

        # abs() : la zone morte s'applique des deux côtés du centre (gauche et droite).
        # Sans elle, le texte clignoterait entre GAUCHE et DROITE à cause des petits mouvements.
        if abs(cx_image-cx)<ZONE_MORTE:
            texte="CENTRÉ"
        elif(cx_image-cx)<0:
            texte="DROITE"
        else : texte="GAUCHE"

        cv2.circle(image, (cx_image,cy_image), 5, (100,100,100), -1)
        cv2.circle(image, (cx,cy), 5, (100,100,100), -1)

        # OpenCV utilise le format BGR (et non RGB) : (0, 0, 255) = rouge
        cv2.arrowedLine(image, (cx_image,cy_image),(cx,cy), (0,0,255), 3) 
        cv2.putText(image, texte, (cx+10,cy+10), cv2.FONT_HERSHEY_SIMPLEX,1, (0,0,250), 1)
    cv2.imshow('Contours', image )

    # waitKey laisse le temps aux fenêtres de s'afficher (sans lui, elles restent figées)
    # Appuyez sur la touche q pour arrêter
    if cv2.waitKey(1)==ord("q"): 
        break

camera.release()
cv2.destroyAllWindows()
