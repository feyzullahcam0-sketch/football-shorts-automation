
import json
from pathlib import Path

def load_config():
    with open("config.json", "r", encoding="utf-8") as file:
        return json.load(file)

def main():
    config = load_config()

    print("FOOTBALL SHORTS AUTOMATION")
    print("--------------------------")
    print("Daily videos:", config["daily_uploads"])
    print("Video duration:", config["duration_seconds"])
    print("Style:", config["style"])

    for player in config["players"]:
        print("Player:", player)

    print("Automation configuration loaded successfully.")

if __name__ == "__main__":
    main()
