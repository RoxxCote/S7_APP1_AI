import pygame

class Node:
    def __init__(self, row, col, parent=None):
        self.row = row
        self.col = col
        self.parent = parent
        
    def get_pos(self):
        return (self.row, self.col)

def get_neighbors(node, maze, player):
    neighbors = []
    
    # 1. RÉCUPÉRATION DIRECTE DE LA TAILLE RÉELLE
    # On demande au joueur sa taille exacte (définie dans App)
    player_w, player_h = player.get_size()
    
    # Les 4 directions : Haut, Bas, Gauche, Droite
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)] 

    for dr, dc in directions:
        new_row = node.row + dr
        new_col = node.col + dc

        # Vérifier si on est dans les limites de la grille
        if 0 <= new_row < maze.N and 0 <= new_col < maze.M:
            
            # 2. SIMULATION PHYSIQUE (Le "Fantôme")
            # On calcule où serait le joueur en pixels s'il allait dans cette case.
            
            # Formule pour CENTRER le joueur dans la case cible :
            # Coin_Case + (Taille_Case - Taille_Joueur) / 2
            pixel_x = new_col * maze.tile_size_x + (maze.tile_size_x - player_w) / 2
            pixel_y = new_row * maze.tile_size_y + (maze.tile_size_y - player_h) / 2
            
            

            # Création du rectangle virtuel (hitbox) pour le test
            ghost_rect = pygame.Rect(pixel_x, pixel_y, player_w, player_h)
            
            # 3. DÉTECTION DE COLLISION (Avec les listes de Maze.py)
            # On utilise les listes qui existent DÉJÀ dans ton objet maze
            
            # Est-ce que le fantôme touche un mur ?
            if ghost_rect.collidelist(maze.wallList) != -1:
                continue # Mur détecté, on passe au suivant
                
            # Est-ce que le fantôme touche un obstacle ?
            if ghost_rect.collidelist(maze.obstacleList) != -1:
                continue # Obstacle détecté
                
            # Est-ce que le fantôme touche une porte fermée ?
            touche_porte = False
            for door in maze.doorList:
                if ghost_rect.colliderect(door.rect):
                    touche_porte = True
                    break
            if touche_porte:
                continue # Porte fermée détectée

            # SI ON ARRIVE ICI : Le chemin est libre !
            neighbors.append(Node(new_row, new_col, parent=node))

    return neighbors