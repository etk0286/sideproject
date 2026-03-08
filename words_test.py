import json
import random
class test_words:
    def test_words(self):
        # i=input("plz translate it to english: ")
        keyary=[]
        valueary=[]
        r=20
        with open('C:\\Users\\etk02\\Desktop\\sideproject\\words_2.json', 'r', encoding='utf-8') as file:
            data = json.load(file)

            for key, value in data.items():
                valueary.append(value)
                keyary.append(key)
            items=list(data.items())
            random.shuffle(items)
            for key, value in items:
                ans=input(f"plz translate {key} to english: ")
                if ans==value:
                    print("correct")
                else:
                    print(f"wrong, the answer is {value}")
                    for i in range(3):
                        ans=input(f"plz translate {key} to english: ")
                        if ans==value:
                            print("correct")
                        else:
                            print(f"wrong, the answer is {value}")

            

            
a=test_words()
if __name__ == "__main__":
    a.test_words()