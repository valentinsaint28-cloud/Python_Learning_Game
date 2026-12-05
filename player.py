import pygame
import animation


class Player(animation.AnimateSprite):

    def __init__(self, x, y):
        super().__init__("Player")
        self.image = self.get_image(0, 0)
        self.rect = self.image.get_rect()
        self.position = [x, y]

        # 3 frames par direction : [pas gauche, debout, pas droit]
        rows = {'down': 0, 'left': 32, 'right': 64, 'up': 96}
        self.animations = {
            name: [self.get_image(col, row) for col in (0, 32, 64)]
            for name, row in rows.items()
        }

        self.direction = 'down'
        self.walk_cycle = [1, 0, 1, 2]   # debout -> pas -> debout -> autre pas
        self.anim_delay = 8              # nb de updates par frame (plus grand = plus lent)
        self.anim_counter = 0

        self.feet = pygame.Rect(0, 0, self.rect.width * 0.5, 12)
        self.old_position = self.position.copy()
        self.speed = 2

    def save_location(self):
        self.old_position = self.position.copy()

    def change_animation(self, name):
        # on change juste la direction, l'image est choisie dans update()
        self.direction = name

    def move_right(self):
        self.position[0] += self.speed

    def move_left(self):
        self.position[0] -= self.speed

    def move_up(self):
        self.position[1] -= self.speed

    def move_down(self):
        self.position[1] += self.speed

    def animate(self):
        frames = self.animations[self.direction]
        if self.position != self.old_position:      # le joueur bouge
            self.anim_counter += 1
            step = (self.anim_counter // self.anim_delay) % len(self.walk_cycle)
            self.image = frames[self.walk_cycle[step]]
        else:                                       # à l'arrêt : pose debout
            self.anim_counter = 0
            self.image = frames[1]

    def update(self):
        self.rect.topleft = self.position
        self.feet.midbottom = self.rect.midbottom
        self.animate()

    def move_back(self):
        self.position = self.old_position.copy()
        self.rect.topleft = self.position
        self.feet.midbottom = self.rect.midbottom

    # get_image est maintenant hérité de AnimateSprite