# The four perspectives

Pick one with the user (see SKILL.md) and write it in the bible, together with what each view is *for*. A view change must give the player something: a secret, a new path, a better sense of place.

| Choice | Base | What the other view does |
|---|---|---|
| **2D** | Side-on, top-down or isometric | None. Depth comes from layers, light and scale. |
| **3D** | Follow, orbit, first-person or fixed cameras | None. |
| **3D game that shifts into 2D** | A full 3D world | It flattens at set places or on command: gaps close, far ledges line up, a wall becomes a path. |
| **2D game that opens into 3D** | A flat, readable plane | It swings open to reveal depth: the backdrop is a place, a door has a side, a boss walks out of the painting. |

## Building the two that change
- **One world, one simulation.** Keep a single set of positions, collisions and rules. Only the camera and the movement constraint change. Two separate levels drift apart and double the work.
- **Flattening rule.** Decide exactly what the flat view does to depth, and use it everywhere: for example "in the flat view, things that line up on screen touch". Compute it from the camera direction, and move the player to a legal spot when returning to 3D.
- **The move.** Swap perspective for orthographic without a jump: over 0.6 to 1.0 s, narrow the lens while pulling the camera back so the hero stays the same size on screen, then switch to true orthographic when the lens is under about 3 degrees. Ease in and out. In reverse, start from the narrow lens.
- **Time.** Slow or pause danger during the move. Buffer input and remap it at the midpoint, so that "right" stays right on screen.
- **Trigger.** Either the player's own button, or places that announce it: a change in light, a frame on the ground, a sound. Never by surprise in mid-jump.
- **Art.** Every asset must hold up in both views. Check silhouettes from the flat side and from the 3D camera. Lines, hatching, pixel size and grain keep the same size on screen through the move.
- **Pixel art and ASCII.** The canvas or cell grid stays still while the world turns behind it. Sprite figures need 8 directions, or a 3D model rendered to pixels.
- **Comfort.** Offer an instant cut or cross-fade for players with Reduce Motion on.

## Renders to prepare
For the changing modes, show the same place in both views plus two in-between frames, side by side, and one picture that explains what the change reveals.

## Extra checks for critics
- Nothing pops, stretches or changes brightness during the move.
- A player can say what the change did and why it helped.
- A bot that switches view at random 1,000 times never ends up inside a wall, stuck or out of bounds.
