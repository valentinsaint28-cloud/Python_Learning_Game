# Python Learning Game

A small top-down adventure that teaches Python basics. Explore **Syntax Meadow**, talk to the villagers, and help them by solving short coding tasks in your in-game code editor, **PyPad**.

![Exploring Syntax Meadow](screenshots/exploring.png)

## How to Play

1. Install the requirements:
   ```
   pip install -r "requirements.txt"
   ```
2. Start the game by running the main file:
   ```
   python main.py
   ```
3. Walk around the village with the **arrow keys** and find a villager.
4. When you stand next to a villager, press **E** to talk to them.
5. After the story, press **Enter** to open PyPad and write your code.
6. Click **Run Code**. If your output matches the goal, the task is complete!

Tasks unlock in order, so help the villagers one after another.

## Controls

| Key / Action | What it does |
|---|---|
| **Arrow keys** | Walk around the map |
| **E** | Talk to a nearby villager |
| **J** (or Tab) | Open / close the task list |
| **Up / Down** | Select a task in the task list |
| **Enter / Space** | Skip the typewriter text, then continue the dialogue |
| **F1** | Show the next hint (in PyPad) |
| **Mouse click** | Press **Run Code** or **X** (close) in PyPad |
| **Esc** | Close the current window (dialogue, PyPad, task list) |

## The Game Screens

### PyPad: the code editor
Write your solution on the left, press **Run Code**, and see the result and hints on the right. The goal of the task is shown at the bottom.

![PyPad code editor](screenshots/pypad.png)

### Task list
Press **J** at any time to see which tasks are done, which are available, and which are still locked.

![Task list](screenshots/tasks.png)

## Project Structure

```
main.py            Entry point
game.py            Window, shared data and state stack
tasks.json         All tasks (story, lesson, goal, hints, solution)
code_checker.py    Safely runs and checks the player's code
code_editor.py     Text editor used inside PyPad
player.py          The player sprite
ui.py              Shared drawing helpers
states/            Game states: exploring, dialogue, pypad, task menu
```

## Assets & Credits

### Sprites & Graphics
- Map tiles : [https://craftpix.net/freebies/](https://stealthix.itch.io/rpg-nature-tileset)
- House tiles : https://bit.ly/3eYfpxl
- Characters sprites : https://kovcrewq41.itch.io/classic-rpg-walking-characters-vol1-free-sampler?download
- Main player sprite : https://www.mediafire.com/file/v7qwnrk2m1c9pxv/Pygamon.zip/file

### Music & Sound
- Music is made by Lou Lecam, a french friend of the team.

### Tutorials & Resources
- Tutorial for Pygame : https://www.youtube.com/watch?v=ooITOxbYVTo

### Libraries
- [pygame](https://www.pygame.org): game framework
- [pytmx](https://github.com/bitcraft/pytmx): loads maps created with the Tiled editor
- [pyscroll](https://github.com/bitcraft/pyscroll): smooth scrolling for tile maps
