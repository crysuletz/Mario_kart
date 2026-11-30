import math
from constants import GameState, TILE_SIZE, FROTTEMENT_BETON, FROTTEMENT_TERRE, FROTTEMENT_HERBE, FROTTEMENT_NEIGE, FROTTEMENT_GLACE
from model.car import Car
from model.circuit import Circuit
from model.road_tile import RoadTile
from model.race_manager import RaceManager


class GameModel:

    def __init__(self):

        """ Définit l'état initial du jeu comme étant le menu principal,
        et permet de savoir quel est le circuit et la voiture choisit """
        
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.car: Car | None = None
        self.car2: Car | None = None
        self.race: RaceManager | None = None
        # noms des circuits et numéro du circuit choisi
        self.circuit_names = ["Campagne", "Canyon", "Glace"]
        self.selected_circuit = 0
            
    def change_circuit(self, direction: int) -> None:
        """passe au circuit suivant ou précédent"""
        self.selected_circuit = self.selected_circuit + direction
        # si on dépasse le dernier circuit, on revient au premier
        if self.selected_circuit >= len(self.circuit_names):
            self.selected_circuit = 0
        # si on passe avant le premier, on va au dernier
        if self.selected_circuit < 0:
            self.selected_circuit = len(self.circuit_names) - 1

    def load_circuit(self) -> None:
        """charge le circuit choisi parmi Campagne, Canyon et Glace et fait apparaître les voitures"""
        nom = self.circuit_names[self.selected_circuit]
        self.circuit = Circuit.creer(nom)
        # le nombre de checkpoints et de tours vient du circuit choisi
        self.race = RaceManager(len(self.circuit.checkpoint_bands), self.circuit.nombre_tours)
        # bande où était chaque voiture à l'image d'avant
        self.previous_band = {1: None, 2: None}
        self.spawn_car()

    def spawn_car(self) -> None:
        
        """ Initialisation de la position des voitures au début de la course"""
        
        theme = self.circuit_names[self.selected_circuit]

        if theme == "Glace" : 
            self.car = Car(7, 10)
            self.car2 = Car(7, 11)

        else :
            self.car = Car(7, 9)
            self.car2 = Car(7, 10)

    def good_side(self, tile_pos: tuple[int, int], band: list, direction: str) -> bool:
        """vrai si la case est du bon côté de la bande, dans le sens du circuit"""
        col, row = tile_pos
        # une bande est sur une seule colonne (verticale) ou une seule ligne (horizontale)
        band_col, band_row = band[0]
        if direction == "right":
            return col > band_col
        if direction == "left":
            return col < band_col
        if direction == "up":
            return row < band_row
        return row > band_row

    def check_car(self, player: int, car: Car) -> None:
        """compte un checkpoint ou l'arrivée quand la voiture sort de la bande dans le sens du circuit"""
        tile = self.circuit.get_tile_at_pixel(car.x, car.y)
        # la voiture est sortie de l'écran
        if tile is None:
            return
        tile_pos = (tile.col, tile.row)

        # sur quelle bande est la voiture maintenant : numéro du checkpoint, "finish" ou None
        band = None
        for i in range(len(self.circuit.checkpoint_bands)):
            if tile_pos in self.circuit.checkpoint_bands[i]:
                band = i + 1
        if tile_pos in self.circuit.finish_band:
            band = "finish"

        # bande où était la voiture à l'image d'avant
        old_band = self.previous_band[player]

        # la voiture vient de sortir de la ligne d'arrivée
        if old_band == "finish" and band != "finish":
            if self.good_side(tile_pos, self.circuit.finish_band, self.circuit.finish_direction):
                self.race.pass_finish_line(player)

        # la voiture vient de sortir d'un checkpoint
        elif old_band is not None and old_band != band:
            checkpoint_band = self.circuit.checkpoint_bands[old_band - 1]
            direction = self.circuit.checkpoint_directions[old_band - 1]
            if self.good_side(tile_pos, checkpoint_band, direction):
                self.race.pass_checkpoint(player, old_band)
                car.dernier_checkpoint = tile_pos  # position du dernier checkpoint

        self.previous_band[player] = band

    def check_blocks(self) -> None:
        """regarde les checkpoints et l'arrivée pour les deux voitures"""
        self.check_car(1, self.car)
        self.check_car(2, self.car2)

    def update_car(self,car) -> None :

        """ Mise à jour de la position des voitures en fontion du terrain où elle se trouve
        et prend en compte les frottements lié aux différents terrains"""
        
        theme = self.circuit_names[self.selected_circuit]
        tile = self.circuit.get_tile_at_pixel(car.x, car.y)

        if tile is None:
            return
        car.terrain = tile.terrain

        if car.terrain == "road" :
            car.update_position(FROTTEMENT_BETON)

        elif car.terrain in ("grass", "dirt") :

            if theme == "Campagne":
                car.update_position(FROTTEMENT_HERBE)

            elif theme == "Canyon":
                car.update_position(FROTTEMENT_TERRE)

            elif theme == "Glace":
                car.update_position(FROTTEMENT_NEIGE)

        elif car.terrain == "ice":
             car.update_position(FROTTEMENT_GLACE) 

    def check_obstacle(self, car) -> None:
        
        """Vérifie qu"une fois sur un obstacle, la voiture retourne au point de départ"""

        dans_lac_campagne = False
        dans_lac_glace = False
        theme = self.circuit_names[self.selected_circuit]

        if theme == "Campagne":

            dx1 = (car.x - 606.5) / 67.5
            dy1 = (car.y - 498.5) / 38.5

            dans_lac_campagne = dx1 * dx1 + dy1 * dy1 <= 1

        if theme == "Glace" :

            dx2 = (car.x - 512) / 59
            dy2 = (car.y - 512) / 50

            dans_lac_glace = dx2 * dx2 + dy2 * dy2 <= 1
        
        """Vérifie si la voiture est sortie des limites du circuit"""
        hors_circuit = self.circuit.get_tile_at_pixel(car.x, car.y) is None

        """Retour au dernier checkpoint en cas de sortie ou d'obstacle"""
        if hors_circuit or car.terrain == "void" or dans_lac_campagne or dans_lac_glace :

            col, row = car.dernier_checkpoint

            car.x = col * TILE_SIZE + TILE_SIZE / 2
            car.y = row * TILE_SIZE + TILE_SIZE / 2

            car.vx = 0
            car.vy = 0
            car.speed = 0

            car.boost_actif = False
            car.terrain = "road"
            car.ancienne_case = (col, row)

    def check_boost(self, car) -> None:

        """Vérifie qu"une fois sur la case BOOST, la voiture accélère"""

        col = int(car.x // TILE_SIZE)
        row = int(car.y // TILE_SIZE)

        case = (col, row)

        if case in self.circuit.boosts:
            car.boost_voiture()                            
            
    def update(self) -> None:

        """ Mis à jour de la position des voitures pendant la course """

        if self.state != GameState.RACING or self.circuit is None:
            return
        #position des voitures
        self.update_car(self.car)
        self.update_car(self.car2)
        
        #position des voitures sur les boosts
        self.check_boost(self.car)
        self.check_boost(self.car2)

        #postion des voitures sur les obstacles
        self.check_obstacle(self.car)
        self.check_obstacle(self.car2)
        
        # on regarde si les voitures passent sur des checkpoints ou sur l'arrivée
        self.check_blocks()
        # si un joueur a gagne on passe à l'écran de victoire
        if self.race.winner is not None:
            self.state = GameState.VICTORY
