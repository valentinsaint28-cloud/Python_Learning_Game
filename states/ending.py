import pygame

from states.base import State


class EndingState(State):
    transparent = False

    def __init__(self, game):
        super().__init__(game)
        title_font = pygame.font.Font(None, 48)
        hint_font = pygame.font.Font(None, 24)
        self.title = title_font.render(
            "Syntax Meadow complete!", True, (255, 220, 120)
        )
        self.hint = hint_font.render("Esc to quit", True, (210, 210, 220))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.game.running = False

    def draw(self, screen):
        screen.fill((20, 20, 35))
        x, y = screen.get_rect().center
        screen.blit(self.title, self.title.get_rect(center=(x, y - 20)))
        screen.blit(self.hint, self.hint.get_rect(center=(x, y + 30)))