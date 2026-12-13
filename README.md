# Signal After Hours

A Python console adventure set during your first shift at a software company.
Choose whose lead to follow as you investigate a rehearsal alert that reached a live queue.
Your route determines which parts of the incident you discover.

## Play locally

Keep main.py and engineer_story.json together. Run:

    python3 main.py

Enter a numbered choice and press Enter. Type Q to finish. The main story and a
built-in epilogue work with Python 3 and no additional packages.

## Code in Place

In an Infinite Story project that provides ai.call_gpt, add main.py and
engineer_story.json at the same project level. The last choice can use that AI
service to write an epilogue based on the player's route. If the helper is
missing or the call fails, the game shows the built-in epilogue.

## Showcase description

On your first shift at a software company, a rehearsal evacuation alert reaches
a live floor. Follow clues from three coworkers, investigate the incident, and
choose how to restore the alert system. An optional AI epilogue follows the route you took.
