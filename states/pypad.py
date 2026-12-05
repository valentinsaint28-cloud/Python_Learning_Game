
import pygame

from code_editor import CodeEditor
from states.base import State
from code_checker import CodeChecker
from ui import wrap_text,draw_panel

class PypadState(State):
    """The PyPad coding window, opened over the frozen map."""

    transparent = True  # the map stays visible behind the overlay

    def __init__(self, game, task):
        super().__init__(game)
        self.task = task
        self.checker = CodeChecker()
        screen = game.screen
        assets = game.base_dir / "assets" / "pypad"  # not Path(__file__): this file is in states/

        self.panel = pygame.Rect(0, 0, 775, 400)
        self.panel.center = screen.get_rect().center

        def load(name):
            image = pygame.image.load(str(assets / name)).convert_alpha()
            return pygame.transform.scale(image, self.panel.size)

        self.bg = load("bg.webp")
        self.code_bg = load("code_screen.webp")
        self.output_bg = load("output_screen.webp")
        self.close_bg = load("close_btn.webp")
        self.run_bg = load("run_btn.webp")

        self.close_button = self.close_bg.get_bounding_rect(min_alpha=128).move(self.panel.topleft)
        self.run_button = self.run_bg.get_bounding_rect(min_alpha=128).move(self.panel.topleft)

        scale_x = self.panel.width / 550
        text_width = round(200 * scale_x)

        self.code_rect = pygame.Rect(0, 0, text_width, 275)
        self.code_rect.midbottom = (
            self.panel.left + round(134 * scale_x),
            self.panel.top + 357,
        )

        self.output_rect = pygame.Rect(0, 0, text_width, 275)
        self.output_rect.midbottom = (
            self.panel.left + round(416 * scale_x),
            self.panel.top + 357,
        )

        font_path = str("assets/PixelFont.ttf")
        font = pygame.font.Font(font_path, 24)
        font.set_bold(True)
        self.code_font = pygame.font.Font(font_path, 16)
        self.title = font.render("PyPad", True, (255, 255, 255))
        self.close_text = font.render("X", True, (255, 255, 255))
        self.run_text = font.render("Run Code", True, (255, 255, 255))
        self.title_rect = self.title.get_rect(center=(self.panel.left + round(85 * scale_x), self.panel.top + 25))

        self.editor = CodeEditor(self.code_rect, self.code_font)
        self.editor.text = task["starter_code"]
        self.editor.cursor = len(self.editor.text)

        self.output = ""
        self.hints_shown = 0
        self.show_lesson = False
        self.task_rect = pygame.Rect(self.panel.x, self.panel.bottom + 8, self.panel.width, 80)
        self.lesson_rect = pygame.Rect(self.panel.x + 20, self.panel.y + 50, self.panel.width - 40, 330)

        self.overlay = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, 150))

    # ---------- running the player's code ----------
    def run_code(self):
        result = self.checker.check(self.editor.text, self.task)

        if result.ok:
            self.game.completed.add(self.task["id"])

            next_task = next(
                (
                    self.game.tasks[task_id]
                    for task_id in sorted(self.game.tasks)
                    if task_id not in self.game.completed
                ),
                None,
            )

            lines = [result.output.rstrip(), "\nCorrect!\n"]

            if next_task is None:
                lines.append("All tasks complete! Go through the north gate.")
            else:
                lines.append(f"Next: Talk to {next_task['npc']}.")
                lines.append(next_task.get("location", ""))

            self.output = "\n".join(line for line in lines if line)
            return

        # Build a friendly error message
        lines = []
        if result.output:
            lines.append(result.output.rstrip())
        if result.line:
            lines.append(f"Line {result.line}: {result.message}")
        else:
            lines.append(result.message)
        self.output = "\n".join(lines)

    def show_next_hint(self):
        hints = self.task["hints"]
        if self.hints_shown < len(hints):
            self.output = f"Hint {self.hints_shown + 1}: {hints[self.hints_shown]}"
            self.hints_shown += 1

    # ---------- state interface ----------
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.game.pop_state()
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_F2:
            self.show_lesson = not self.show_lesson
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_F1:
            self.show_next_hint()
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.close_button.collidepoint(event.pos):
                self.game.pop_state()
            elif self.run_button.collidepoint(event.pos):
                self.run_code()
        elif (not self.show_lesson
            and event.type == pygame.KEYDOWN
            and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER)
            and event.mod & pygame.KMOD_CTRL
            ):
            self.run_code()
        elif not self.show_lesson:
            self.editor.handle_event(event)

    def update(self, dt):
        if not self.show_lesson:
            self.editor.update()

    def draw(self, screen):
        screen.blit(self.overlay, (0, 0))
        for img in (self.bg, self.code_bg, self.output_bg, self.close_bg, self.run_bg):
            screen.blit(img, self.panel.topleft)

        screen.blit(self.title, self.title_rect)
        screen.blit(self.close_text, self.close_text.get_rect(center=self.close_button.center))
        screen.blit(self.run_text, self.run_text.get_rect(center=self.run_button.center))
        self.editor.draw(screen)

        # output text
        y = self.output_rect.top + 6
        for line in wrap_text(self.output, self.code_font, self.output_rect.width - 14):
            if y > self.output_rect.bottom - 16:
                break
            screen.blit(self.code_font.render(line, True, (255, 255, 255)),
                        (self.output_rect.left + 6, y))
            y += self.code_font.get_linesize()
        self.draw_task_bar(screen)
        if self.show_lesson:
            self.draw_lesson(screen)

    def draw_task_bar(self, screen):
        draw_panel(screen, self.task_rect)
        x = self.task_rect.x + 12
        y = self.task_rect.y + 8

        name = self.code_font.render(self.task["name"], True, (255, 220, 120))
        screen.blit(name, (x, y))
        y += self.code_font.get_linesize() + 2

        goal = "Goal: " + self.task["objective"]
        for line in wrap_text(goal, self.code_font, self.task_rect.width - 24):
            if y > self.task_rect.bottom - 24:
                break
            screen.blit(self.code_font.render(line, True, (240, 240, 240)), (x, y))
            y += self.code_font.get_linesize()

        keys = self.code_font.render("F1 Hint    F2 Lesson", True, (160, 160, 180))
        screen.blit(keys, keys.get_rect(bottomright=(self.task_rect.right - 12,
                                                     self.task_rect.bottom - 6)))

    def draw_lesson(self, screen):
        draw_panel(screen, self.lesson_rect)
        x = self.lesson_rect.x + 14
        y = self.lesson_rect.y + 12
        width = self.lesson_rect.width - 28
        step = self.code_font.get_linesize()

        for label, key in (("Story", "story"), ("Lesson", "lesson")):
            screen.blit(self.code_font.render(label, True, (120, 200, 255)), (x, y))
            y += step
            for line in wrap_text(self.task[key], self.code_font, width):
                screen.blit(self.code_font.render(line, True, (230, 230, 230)), (x, y))
                y += step
            y += 8

        # The example is drawn line by line: wrap_text would destroy the indentation
        screen.blit(self.code_font.render("Example", True, (120, 200, 255)), (x, y))
        y += step
        for line in self.task["example"].split("\n"):
            screen.blit(self.code_font.render(line, True, (200, 255, 200)), (x, y))
            y += step

        close = self.code_font.render("F2 - close", True, (160, 160, 180))
        screen.blit(close, close.get_rect(bottomright=(self.lesson_rect.right - 12,
                                                       self.lesson_rect.bottom - 8)))