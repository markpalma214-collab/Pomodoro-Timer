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

        for index, kanji_name in enumerate(json_data["kanji"], start=1):
            kanji_name["id"] = index
            if kanji_name["kanji"] == kanji:
                print("Duplication is not allowed")
                return

    json_data["kanji"].append(kanjis)
    with open("kanji.json", "w", encoding="utf-8") as file:
        json.dump(json_data, file, indent=4, ensure_ascii=False)
    print(f"{kanji} successfully added. Id number: {index}.")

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
            random_kanji = random.sample(matching_kanji, 10)
        else:
            random_kanji = random.sample(matching_kanji, len(matching_kanji))
    for i, item in enumerate(random_kanji, start=1):
        print(f"{i}. {item["kanji"]}\nHiragana:{item["hiragana"]}\nMeaning:{item["meaning"]}")


with open("kanji.json", "r", encoding='utf-8') as file:
    json_datas = json.load(file)

    kanjis_learned = len(json_datas["kanji"])
    print(f"Total amount of kanjis in the file: {kanjis_learned}")

def add_column(new_column, default_value=""):
        with open("kanji.json", "r", encoding='utf-8') as file:

            json_data = json.load(file)
            

            for item in json_data["kanji"]:
                item[new_column] = default_value
            print(f"adding the new column {new_column} worked successfully!")

        with open("kanji.json", "w", encoding='utf-8')  as file:
            json.dump(json_data, file, ensure_ascii=False, indent=4)


def add_frequency(word, frequency: int):
     with open("kanji.json", "r", encoding='utf-8') as file:
        json_data = json.load(file)
        for word_json in json_data["kanji"]:
            if word == word_json["kanji"]:
                word_json["frequency"] = frequency
     with open("kanji.json", "w", encoding='utf-8') as file:
             json_data = json.dump(json_data, file, ensure_ascii=False, indent=4)    
    

def add_id():
    with open("kanji.json", "r", encoding='utf-8') as file:
        json_data = json.load(file)
    for index,wording in enumerate(json_data["kanji"], start=1):    
        wording["id"] = index
    print("add_id worked")
    with open("kanji.json", "w", encoding='utf-8') as file:
             json_data = json.dump(json_data, file, ensure_ascii=False, indent=4)  

def search_id(id:int):
     with open("kanji.json", "r", encoding='utf-8') as file:
        json_data = json.load(file)
        for item in json_data["kanji"]:
            if id == item["id"]:
                print(f"kanji: {item["kanji"]}\nHiragana: {item["hiragana"]}\nMeaning: {item["meaning"]}\nlevel:{item["level"]}\nFrequency:{item["frequency"]}\nid: {item["id"]}")
    



# to modify
#automatically copy paste once callling for the search_kanji function
# add an update function, add a new column named frequency
# integrate it into a library