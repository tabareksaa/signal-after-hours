"""Console adventure with a complete offline route and optional AI epilogue."""

import json
from pathlib import Path
import textwrap

try:
    from ai import call_gpt
except ImportError:
    call_gpt = None

STORY_FILE = Path(__file__).with_name("engineer_story.json")
AI_EPILOGUE = "ai_epilogue"
OFFLINE_EPILOGUE = (
    "A week later, you join a rehearsal on the same floor. The display and the "
    "screen reader both announce a drill. Maya checks with the team on the floor, "
    "and your visitor badge finally gets replaced."
)


def show_text(text):
    for paragraph in text.splitlines():
        print(textwrap.fill(paragraph, width=76))


def choose(choices):
    for index, choice in enumerate(choices, start=1):
        print(f"  {index}. {choice['text']}")

    while True:
        try:
            answer = input("\nChoose a number, or Q to finish: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            return None

        if answer == "q":
            return None
        if answer.isascii() and answer.isdecimal() and len(answer) <= 3:
            index = int(answer)
            if 1 <= index <= len(choices):
                return choices[index - 1]["scene_key"]
        print(f"Enter a number from 1 to {len(choices)}, or Q.")


def epilogue(plot, history):
    if call_gpt is None:
        print("\nAI service unavailable. Showing the built-in epilogue.")
        return OFFLINE_EPILOGUE

    prompt = (
        "Write a short English epilogue for a fictional console adventure. "
        "Use second person and plain text. Stay under 120 words. "
        "Keep the established facts and character names, and end the story.\n"
        f"Premise: {plot}\n"
        "Scenes the player visited:\n" + "\n".join(history)
    )
    try:
        result = call_gpt(prompt)
        if isinstance(result, str) and result.strip():
            return result.strip()
    except Exception:
        # The complete offline game is still available if the service fails.
        pass

    print("\nAI service unavailable. Showing the built-in epilogue.")
    return OFFLINE_EPILOGUE


def main():
    with STORY_FILE.open(encoding="utf-8") as story_file:
        story = json.load(story_file)

    print("\nSIGNAL AFTER HOURS")
    print("A first-shift mystery\n")
    scene_key = "start"
    history = []

    while scene_key and scene_key != AI_EPILOGUE:
        scene = story["scenes"][scene_key]
        show_text(scene["text"])
        history.append(scene["scene_summary"])
        print()
        scene_key = choose(scene["choices"])
        print()

    if scene_key == AI_EPILOGUE:
        show_text(epilogue(story["plot"], history))
        print()

    print("Thanks for playing.")


if __name__ == "__main__":
    main()
