# 🧑‍🏫 Teacher Guide

Everything you need to run **Game Makers** with a mixed-age class (10-16), no experience required from the children, and only light Python experience from you.

## 1. The five rules of this course

1. **Max three new ideas per session.** If a lesson runs long, delete a *third* idea, never the hands-on time.
2. **See it, feel it, then name it.** Every session starts with something physical or visual (the *unplugged hook*) before any code.
3. **Small steps, instant feedback.** Never more than 3-5 new lines before running the program. Something should change on screen each time.
4. **Errors are normal.** Teach "read the last line of the red text" in Session 1 and keep saying it. A child who can do this is a programmer.
5. **Everyone leaves with a file that runs.** Each session has an answer file in `code/`. Hand it to anybody who falls behind (after they've tried).

## 2. One class, ages 10-16

Everyone follows the same course, the same timetable and the same sessions, starting at Session 0. Plan for **1 adult per 10 students**.

A 10-year-old and a 16-year-old will move at different speeds. Handle that *inside* each session:

| Student | What they do in the build blocks |
|---|---|
| Keeping up | Types every line in small steps (3-5 lines, then run) and does the ⭐ and ⭐⭐ challenges |
| Falling behind | Opens the session's `_starter` file (Sessions 6-14) and fills in the blanks, or runs the previous answer file and rejoins at the next step |
| Finishing early | Takes the ⭐⭐⭐ challenge, then the **Stretch** idea in the session's teacher notes |

**Pair work:** pair a faster student with a slower one as "driver and navigator": the slower one types, the faster one explains. Rotate every 10 minutes. Make sure the faster one doesn't take the keyboard.

### Handling the age spread

- **Unplugged hooks:** do them with everyone. Older students may find acting out a game loop childish, so frame the hook as "how a game engine thinks" and ask a teenager to *run* it for the room.
- **Typing:** younger students type slowly and make typos. Budget the time; the typos are reading-errors practice. Faster typists risk copying without reading, so ask them "which line does that?" often.
- **Abstract ideas** (`%`, `int()`, velocity): show a concrete demo first, then the code, then ask the older students "why does this work?".
- **Vocabulary:** use the real words from the start (variable, list, loop, frame), with a picture or analogy next to each.
- **Ownership:** everyone is more motivated when it's *their* game: their art, their rules, their difficulty. Make room for that in every "Make it yours".
- **Celebrate small wins** out loud: first window, first laser, first jump. A classmate playing your game is the best reward at any age.

## 3. The two-hour template

| Min | Block | Notes |
|---|---|---|
| 0-10 | Warm-up | Re-run last session's file. One "Show me" question to a few children. |
| 10-25 | **Unplugged hook** | Movement, paper, cards, tape. No screens. |
| 25-45 | Guided build 1 | Teacher live-codes **one** idea; everybody types it; run it. |
| 45-55 | Break | Water and stretch. Computers lid-down. |
| 55-85 | Guided build 2 | Second idea. A third only if the room is ready. |
| 85-105 | Make it yours | Tiered challenges ⭐ ⭐⭐ ⭐⭐⭐. Circulate. |
| 105-115 | Break it on purpose | One deliberate bug, found and fixed. |
| 115-120 | Show me | Two volunteers demo. Quick "Show me" checks around the room. |

**Rule: no more than 7 minutes of teacher talking in a row.**

### Live-coding rhythm (the "I do / we do / you do")
1. **I do:** type the 3-5 lines on the projector while narrating *why*.
2. **We do:** everyone types the same lines; walk around.
3. **Predict:** before pressing ▶, ask "what will happen?" and take 3 guesses.
4. **Run.** Celebrate or debug together.
5. **You do:** change one number or colour, run again.

## 4. Pacing and catch-up

| Situation | Do this |
|---|---|
| Half the room is stuck at minute 70 | Stop. Re-teach in a new way (hook again, or a drawing). Skip the third idea and the ⭐⭐ challenge. |
| A child is far behind | Give them the answer file for the *previous* session, ask them to run it and change two numbers, then join the group at the next step. From Session 6, the `_starter` file for *this* session is a gentler way back in: it has the lesson's code with a few blanks to fill. |
| A child is far ahead | Give the ⭐⭐⭐ challenge. Ask them to help a neighbour *without typing for them*. |
| A child is absent | They start from the previous `code/sXX_*.py` file. Nothing is missed since every session ends with a file that runs. |
| A session overruns | Cut "Make it yours" length, never the hook or "Show me". |
| S13 (platforms) overruns | Fine, expected. Use the 5 spare minutes of S14's warm-up. Give them `solids` code as a copy-paste block. |

## 5. The 20-hour version (experienced groups only)

If you only have 10 × 2 hours, **and** the group is mostly 13+ or has coded before:

| # | Sessions combined | Cut / shorten |
|---|---|---|
| 1 | S0 + S1 + S2 | Skip the Robot hook; do input + if in 10 minutes |
| 2 | S3 + S4 | Skip the number game's ⭐⭐⭐; go straight to the window |
| 3 | S5 + S6 | Skip graph-paper treasure maps |
| 4 | S7 + S8 | Skip the "Make it yours" for S7 |
| 5 | S9 | Full |
| 6 | S10 + S11 | Parallax OR explosions as a bonus |
| 7 | S12 | Full: give it room |
| 8 | S13 | Full |
| 9 | S14 (without arcade) | Camera + win only |
| 10 | Catch-up + arcade day | Showcase both games |

This is still tighter than the original's pace was meant to be. Prefer 14 sessions.

## 6. Assessment: light, frequent, kind

### Every session: Show me
Each session file ends with a 3-point checklist. Ask the child to run their game and explain one line out loud. 60 seconds per child. Keep your own class list with a tick per session so you can see who needs a catch-up, but there is no chart or reward to hand out: the working game is the reward.

### Block 1 mini-quiz (end of S3; 5 minutes; pass = 4/5)

| # | Question | Answer |
|---|---|---|
| 1 | In `age = 12`, what is `age`? | A variable (a labelled box); it holds 12 |
| 2 | What does `int("7") + 3` give? | `10` |
| 3 | `height = 150`. What prints? `if height >= 140: print("Big")` `else: print("Small")` | `Big` |
| 4 | How many times does `for i in range(4): print("hi")` print? | 4 |
| 5 | A `while` loop never changes the thing it checks. What happens? | It runs forever (an infinite loop) |

For a 10-year-old who reads slowly, ask the questions out loud and accept spoken answers.

### End of Space Defender (S11): the change-request test
Give each child a copy of their game and a card: *"Make the enemies faster, the ship a different colour/picture, and give the player 5 lives."* Pass = done unaided in 10 minutes. This shows they can **read their own code**, the true skill.

### Final (S14): level + explain
They play through their own level and explain: *"What makes the hero fall? What makes the camera follow?"*

### What to look for (rubric, 3 levels)

| Skill | Beginning | Developing | Secure |
|---|---|---|---|
| Read an error | Panics | Reads the last line | Finds the line, fixes it alone |
| Predict output | Can't | Right for simple code | Right for loops and conditions |
| Change values | Needs help | Changes safely | Changes, predicts and explains |
| Write new lines | Copies | Adapts examples | Writes small features alone |
| Explain | Names things | Explains what it does | Explains why it works |

## 7. Classroom management

- **"Hands off keyboard" signal.** A raised hand/bell = everyone's hands in laps while you explain. Say it once at the start.
- **Three before me.** Ask 3 neighbours, then read the error, *then* ask the teacher.
- **Pair work:** driver (types) and navigator (reads and thinks). Swap every 10 minutes.
- **Typing is the curriculum.** Don't let anyone copy-paste the answer files. Typos create the reading-errors skill. The answer files are for *comparing*, not copying.
- **Celebrate small wins:** first window, first laser, first jump. Stop and cheer.
- **Never say "that's wrong".** Say "what did you expect?" and "what happened?".
- **Quiet and fast kids:** hand out a ⭐⭐⭐ card. Keep a "bonus corner" of stretch challenges.
- **Frustration protocol:** stand up, stretch, drink water, look at the error out loud, then come back.
- **Screen time:** the hook, the break and the "Show me" are away from the screen on purpose.

## 8. Equipment & prep checklist

| Item | Per |
|---|---|
| Computer with Python 3.10+, Thonny, PyGame | child (or pair) |
| `code/` folder copied to each desktop | machine |
| Projector with big font | room |
| Index cards, sticky notes, masking tape, graph paper | class |
| Tennis ball, cardboard boxes, cardboard frame | class |
| Headphones (for S11) | optional |
| Printed `TROUBLESHOOTING.md`, cheat cards | child |
| A spare machine that can run the finished games | teacher |

### Per-session prep (5-10 minutes)
1. Run the answer file on the projector computer.
2. Re-read the "Teacher notes" box.
3. Prepare the unplugged hook materials.
4. Check `assets/` is next to the code.

## 9. Answer key for the catch-up starters

The `_starter` files (Sessions 6-14) are for anyone who has fallen behind or missed a session: they hold the session's full code with a few words replaced by `____`. The answer is whatever the matching `sXX_*.py` file has on that line (the starter is generated from it).

| Starter | Blanks → answers |
|---|---|
| `s06_..._starter.py` | `LEFT`, `-` · `RIGHT`, `+` |
| `s07_..._starter.py` | `append` · `-` |
| `s08_..._starter.py` | any number (the model uses `40`) · `colliderect` · `+` |
| `s09_..._starter.py` | `-` · `0` · `True` |
| `s10_..._starter.py` | `path` · any number (model: `6`) · `ship_frames` |
| `s11_..._starter.py` | small number (model: `1`) · bigger number (model: `3`) · decimal (model: `0.25`) |
| `s12_..._starter.py` | `1` (model) · `-16` (model) · `+` · `+` |
| `s13_..._starter.py` | `left` (twice, the comment too) · `True` · `top` and `True` |
| `s14_..._starter.py` | `WIDTH // 2` · `-` · `0` |

*Several blanks accept a range of values. If the game runs and the child can say what they changed, it's a pass.*

## 10. Common misconceptions to listen for

| Child says | What they likely believe | What to do |
|---|---|---|
| "The computer knows what I mean" | It interprets intent | Replay Robot Instructions |
| "`=` means equal" | maths `=` | "In Python, `=` *puts* into the box; `==` asks" |
| "A variable is a name" / "a number" | Names, not boxes | Use the cup demo |
| "The loop runs once" | A loop is one pass | Slow the human game loop; add `print` inside it |
| "Up is positive y" | Maths graph | The floor grid; "y grows DOWN" |
| "The lasers are *in* the screen" | Screen holds objects | The screen is only a picture of the list |
| "Gravity is a curve" | The arc is coded | Staircase of speeds |
| "The camera moves" | Camera is a thing | Cardboard window demo |

## 11. Extending beyond the course

- **Home practice:** repaint any PNG in `assets/`; design a Coin Quest level on graph paper; add a feature from "What next?".
- **Next steps:** classes and objects, a third game, a level editor, a title screen and menu, sharing the game (PyInstaller).
- **Parents' note** to send home after S4: "Your child is learning to build real games in Python. They can show you each finished game. Encourage them to explain how it works, not just play it."
- **For the fastest students:** point them at the official PyGame docs and at `pygame-ce`'s examples; many are ready for classes and a third game straight after S14.

## 12. Verification notes (for the curious)

- All 14 checkpoint programs were run: the three console programs with scripted answers, and the eleven PyGame programs headless (no window) for 1,500 frames with scripted key presses. No crashes. The 9 starters are generated directly from the checkpoints (one text substitution per blank), so filling in the right answers reproduces the checkpoint exactly.
- Standing still, the platformer's `on_ground` flag stays `True` every frame, and a jump always works.
- The Coin Quest level was verified by an exhaustive search over every possible sequence of moves and jumps: all 12 coins are reachable.
- The same search on the original course's Coin Quest map found 4 of its 8 coins unreachable.
