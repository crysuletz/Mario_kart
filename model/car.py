import pygame
import pygame.time
import math
from constants import (
    CAR_ACCELERATION, CAR_ORIENTATION, CAR_WIDTH, CAR_HEIGHT, TILE_SIZE,
    FROTTEMENT_AIR, TRACTION_BETON, TRACTION_HERBE, TRACTION_TERRE, TRACTION_GLACE, TRACTION_NEIGE
)


class Car:
    """Definition des comportements de la voiture"""

    def __init__(self, start_col: int, start_row: int):

        """Construction des caractéristiques qui definissent 
        la voiture à un temps donné t"""

        self.x = start_col * TILE_SIZE + TILE_SIZE // 2 #position en x (colonnes)
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2 #position en y (lignes)

        self.vx: float = 0.0 # vitesse en x (colonnes)
        self.vy: float = 0.0 # vitesse en y (lignes)

        self.speed: float = 0.0 # vitesse initiale
        self.angle: float = 90 # angle initiale
        self.dernier_checkpoint = (start_col, start_row)   #  position de la voiture au dernier checkpoint, initialement la ligne de départ
        self.terrain: str = "road" 
        self.theme: str = "Campagne"
        self.traction: float = 1.0 # traction initiale
        
        self.boost_actif = False
        self.debut_boost = 0
        self.duree_boost = 5000

        self.sprite1 = self.build_sprite1()
        self.sprite2 = self.build_sprite2()

    def accelerate(self) -> None:
        
        """Définition de l'accélération de la voiture"""

        angle_rad = math.radians(self.angle)
        
        if self.terrain == "road" : 
        
            self.vx += CAR_ACCELERATION * math.sin(angle_rad) * FROTTEMENT_AIR * TRACTION_BETON
            self.vy -= CAR_ACCELERATION * math.cos(angle_rad) * FROTTEMENT_AIR * TRACTION_BETON

        elif self.terrain == "grass" or  self.terrain == "dirt" : 

            if self.theme == "Campagne" : 
                
                self.vx += CAR_ACCELERATION * math.sin(angle_rad) * FROTTEMENT_AIR * TRACTION_HERBE
                self.vy -= CAR_ACCELERATION * math.cos(angle_rad) * FROTTEMENT_AIR * TRACTION_HERBE

            if self.theme == "Canyon" : 
                            
                self.vx += CAR_ACCELERATION * math.sin(angle_rad) * FROTTEMENT_AIR * TRACTION_TERRE
                self.vy -= CAR_ACCELERATION * math.cos(angle_rad) * FROTTEMENT_AIR * TRACTION_TERRE

            if self.theme == "Glace" : 
                            
                self.vx += CAR_ACCELERATION * math.sin(angle_rad) * FROTTEMENT_AIR * TRACTION_NEIGE
                self.vy -= CAR_ACCELERATION * math.cos(angle_rad) * FROTTEMENT_AIR * TRACTION_NEIGE
        

        elif self.terrain == "ice" : 
                
            self.vx += CAR_ACCELERATION * math.sin(angle_rad) * FROTTEMENT_AIR * TRACTION_GLACE
            self.vy -= CAR_ACCELERATION * math.cos(angle_rad) * FROTTEMENT_AIR * TRACTION_GLACE
        

        self.speed = math.hypot(self.vx, self.vy) # norme du vecteur vitesse

    def freinage(self) -> None:

        """Définition de la déccélération de la voiture"""

        angle_rad = math.radians(self.angle)
                
        if self.terrain == "road" : 
                
            self.vx -= CAR_ACCELERATION * math.sin(angle_rad) * FROTTEMENT_AIR * TRACTION_BETON
            self.vy += CAR_ACCELERATION * math.cos(angle_rad) * FROTTEMENT_AIR * TRACTION_BETON
        
        elif self.terrain == "grass" or  self.terrain == "dirt" : 
        
            if self.theme == "Campagne" : 
                        
                self.vx -= CAR_ACCELERATION * math.sin(angle_rad) * FROTTEMENT_AIR * TRACTION_HERBE
                self.vy += CAR_ACCELERATION * math.cos(angle_rad) * FROTTEMENT_AIR * TRACTION_HERBE
        
            if self.theme == "Canyon" : 
                                    
                self.vx -= CAR_ACCELERATION * math.sin(angle_rad) * FROTTEMENT_AIR * TRACTION_TERRE
                self.vy += CAR_ACCELERATION * math.cos(angle_rad) * FROTTEMENT_AIR * TRACTION_TERRE
        
            if self.theme == "Glace" : 
                                    
                self.vx -= CAR_ACCELERATION * math.sin(angle_rad) * FROTTEMENT_AIR * TRACTION_NEIGE
                self.vy += CAR_ACCELERATION * math.cos(angle_rad) * FROTTEMENT_AIR * TRACTION_NEIGE
                
        
        elif self.terrain == "ice" : 
                        
            self.vx -= CAR_ACCELERATION * math.sin(angle_rad) * FROTTEMENT_AIR * TRACTION_GLACE
            self.vy += CAR_ACCELERATION * math.cos(angle_rad) * FROTTEMENT_AIR * TRACTION_GLACE
                
        
        self.speed = math.hypot(self.vx, self.vy) # norme du vecteur vitesse

    def tourner_gauche(self) -> None:

        """ Permet de mettre à jour l'orientation de la voiture à gauche"""

        self.angle -= CAR_ORIENTATION

    def tourner_droite(self) -> None:
    
        """ Permet de mettre à jour l'orientation de la voiture à droite"""
            
        self.angle += CAR_ORIENTATION

    def frottement_transversal(self, frottement) -> None:

        """ Frottement transversale pour gerer le dérapage de la voiture """
        angle_rad = math.radians(self.angle)

        # Vecteur unitaire transversal
        ex = math.cos(angle_rad)
        ey = math.sin(angle_rad)

        # Projection de la vitesse sur l'axe transversal
        vitesse_perpendiculaire = self.vx * ex + self.vy * ey

        
        self.vx -= frottement * vitesse_perpendiculaire * ex
        self.vy -= frottement * vitesse_perpendiculaire * ey

    def update_position(self, frottement) -> None:

        """Definition de la position de la voiture"""

        angle_rad = math.radians(self.angle)

        # Application du frottement transversal
        self.frottement_transversal(frottement)

        # Actualisation de la vitesse
        self.speed = math.hypot(self.vx, self.vy)

        # Actualisation de la position
        self.x += self.vx
        self.y += self.vy

    def boost_voiture(self) -> None :
        
        """Fais accélérer les voitures quand elle passe sur une case Boost"""

        self.boost_actif = True 
        self.debut_boost = pygame.time.get_ticks() # fonction de Pygame qui renvoie le temps écoulé en millisecondes

        if self.boost_actif:
            if pygame.time.get_ticks() - self.debut_boost >= self.duree_boost:
                self.boost_actif = False

        if self.boost_actif:
            self.x += self.vx * 2.5
            self.y += self.vy * 2.5

        else:
            self.x += self.vx
            self.y += self.vy

    def build_sprite1(self) -> pygame.Surface:

        """Construit les éléments qui apparaissent à l'écran, 
        lorsque la voiture du joueur 1 se déplace"""

        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA) # representation de la voiture par un rectangle
        pygame.draw.rect(surf, (181, 13, 74), (0, 0, CAR_WIDTH,
                         CAR_HEIGHT), border_radius=5)  # couleur et forme de la voiture
        pygame.draw.rect(surf, (231, 63, 124), (4, 4, CAR_WIDTH/1.35,
                                         CAR_HEIGHT/3.5), border_radius=3, border_top_left_radius=3, border_top_right_radius = 3, 
                                         border_bottom_left_radius=3, border_bottom_right_radius = 3)  # representation de la fenetre avant pour distinguer lavant de larrière
        pygame.draw.rect(surf, (0, 0, 0), (-2, 5, CAR_WIDTH/7,CAR_HEIGHT/4) )
        pygame.draw.rect(surf, (0, 0, 0), (-2, 35, CAR_WIDTH/7,CAR_HEIGHT/4) )
        pygame.draw.rect(surf, (0, 0, 0), (28, 5, CAR_WIDTH/5,CAR_HEIGHT/4) )
        pygame.draw.rect(surf, (0, 0, 0), (28, 35, CAR_WIDTH/5,CAR_HEIGHT/4) ) # representaion des roues de la voiture
        
        return surf
        
    def build_sprite2(self) -> pygame.Surface:
    
        """Construit les éléments qui apparaissent à l'écran, 
        lorsque la voiture du joueur 2 se déplace"""
    
        surf2 = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(surf2, (7, 2, 250), (0, 0, CAR_WIDTH,
                         CAR_HEIGHT), border_radius=5)
        pygame.draw.rect(surf2, (57, 52, 255), (4, 4, CAR_WIDTH/1.35,
                                         CAR_HEIGHT/3.5), border_radius=3, border_top_left_radius=3, border_top_right_radius = 3, 
                                         border_bottom_left_radius=3, border_bottom_right_radius = 3)

        pygame.draw.rect(surf2, (0, 0, 0), (-2, 5, CAR_WIDTH/7,CAR_HEIGHT/4) )
        pygame.draw.rect(surf2, (0, 0, 0), (-2, 35, CAR_WIDTH/7,CAR_HEIGHT/4) )
        pygame.draw.rect(surf2, (0, 0, 0), (28, 5, CAR_WIDTH/5,CAR_HEIGHT/4))
        pygame.draw.rect(surf2, (0, 0, 0), (28, 35, CAR_WIDTH/5,CAR_HEIGHT/4))
    
            
        return surf2

    
    def get_rotated_sprite1(self) -> tuple[pygame.Surface, pygame.Rect]:

        """Affiche correctement la voiture du joueur 1 lorsqu'elle tourne
        à gauche ou à droite."""
        
        rotated = pygame.transform.rotate(self.sprite1, -self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect

    def get_rotated_sprite2(self) -> tuple[pygame.Surface, pygame.Rect]:
        
        """Affiche correctement la voiture du joueur 2 lorsqu'elle tourne
        à gauche ou à droite."""
        
        rotated2 = pygame.transform.rotate(self.sprite2, -self.angle)
        rect2 = rotated2.get_rect(center=(int(self.x), int(self.y)))
        return rotated2, rect2

