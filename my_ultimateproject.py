# create a database of kanji through json

import json
import random

def input_kanji(kanji, hiragana, meaning, level):
    kanjis = {
        "kanji":kanji,
        "hiragana":hiragana,
        "meaning":meaning,
        "level":level
    }
    with open("kanji.json", "r", encoding="utf-8") as file:
        json_data = json.load(file)

        for kanji_name in json_data["kanji"]:
            if kanji_name["kanji"] == kanji:
                print("Duplication is not allowed")
                return

    json_data["kanji"].append(kanjis)
    with open("kanji.json", "w", encoding="utf-8") as file:
        json.dump(json_data, file, indent=4, ensure_ascii=False)
    print("added!")

def search_kanji(target_level):
    with open("kanji.json", "r", encoding='utf-8') as file:

        json_data = json.load(file)

        matching_kanji = []
        for item in json_data["kanji"]:
            if item["level"] == target_level:
                matching_kanji.append(item)
        if len(matching_kanji) == 0:
            print("No kanji found")
            return
        if len(matching_kanji) >=5:
            random_kanji = random.sample(matching_kanji, 5)
        else:
            random_kanji = random.sample(matching_kanji, len(matching_kanji))
    for i, item in enumerate(random_kanji, start=1):
        print(f"{i}. {item["kanji"]}\nHiragana:{item["hiragana"]}\nMeaning:{item["meaning"]}")

search_kanji("N4")

with open("kanji.json", "r", encoding='utf-8') as file:
    json_datas = json.load(file)

    kanjis_learned = len(json_datas["kanji"])
    print(f"Total amount of kanjis in the file: {kanjis_learned}")