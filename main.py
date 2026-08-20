import json
import emoji
class Word:
    words={}

    def __init__(self,word,tw):
        self.word=word
        self.tw=tw

    def Add(self):
        start=True
        while(start==True):
            self.word=input("word?: ")
            self.tw=input("Meaning of the word in Persian?: ")
            if len(self.word)>=2 and len(self.word)<=30 and self.word[0].isupper() and not emoji.is_emoji(self.word) and self.word.isalpha():
                
                with open("py.json","r") as f:
                    words=json.load(f)
                if self.word not in words:
                    words[self.word]=self.tw
                    with open("py.json","w") as f:
                        json.dump(words,f,indent=2)
                        print("Added!")
                else:
                    print("Already added")
                while True:
                    operations=input("Are you going to continue!?(yes/no): ")
                    if operations=="yes":
                        start=True
                        break
                    
                    elif operations=="no":
                        start=False
                        break
                    else:
                        print("Please use the two options: yes and no!!")

                    
            else:
                print("""1. The word must start with a capital letter.
                      2. The word must be between 2 and 30 characters long.
                      3.Please do not enter emojis.
                      """)
                

    def Edit(self):
         
        self.word=input("word?: ")
        if len(self.word)>=2 and len(self.word)<=30 and self.word[0].isupper() and not emoji.is_emoji(self.word) and self.word.isalpha():
            with open("py.json","r") as f:
                words=json.load(f)
            if self.word in words:
                while True:
                    choice=input("choice?(Word/Meaning): ")
        
                    if choice=="Word":
                        new_word=input("Enter a new word.!: ")  
                        if len(new_word)>=2 and len(new_word)<=30 and new_word[0].isupper() and not emoji.is_emoji(new_word) and new_word.isalpha():
                            words[new_word]=words.pop(self.word)
                            with open("py.json","w") as f:
                                json.dump(words,f,indent=2)
                            print("The word has been updated!!.")
                            break

                        else:
                            print("""1. The word must start with a capital letter.
                                  2. The word must be between 2 and 30 characters long.
                                  3.Please do not enter emojis.
                                  """)


                    elif choice=="Meaning":
                       
                        if len(self.word)>=2 and len(self.word)<=30 and self.word[0].isupper() and not emoji.is_emoji(self.word) and self.word.isalpha():
                            new_meaning=input("Enter a new meaning!: ")
                            words[self.word]=new_meaning
                            with open("py.json","w") as f:
                                json.dump(words,f,indent=2)
                            print("Meaning of the word updated!!.")
                            break
                        else:
                            print("""1. The word must start with a capital letter.
                                  2. The word must be between 2 and 30 characters long.
                                  3.Please do not enter emojis.
                                  """)

                    else:
                        print("Please enter the option correctly.!!!")
            else:
                print("The word is not in the list; please add it first.!!!")
            

        else:
                   
            print("""1. The word must start with a capital letter.
                  2. The word must be between 2 and 30 characters long.
                  3.Please do not enter emojis.
                  """)
            
    def Remove(self):
        start=True
        while (start==True):

            self.word=input("Enter the word you want to delete.!!?: ")
            if len(self.word)>=2 and len(self.word)<=30 and self.word[0].isupper() and not emoji.is_emoji(self.word) and self.word.isalpha():
                with open("py.json","r") as f:
                    words=json.load(f)
                if self.word in words:
                    del_word=input("Are you sure you want to delete it?(yes/no): ")
                    if del_word=="yes":
                        del words[self.word]
                        with open("py.json","w") as f:
                            json.dump(words,f,indent=2)
                            print("Deleted!!!")

                            while True:
                                operation=input("Are you continuing with the deletion process?(yes/no): ")
                                if operation=="yes":
                                    break
                                elif operation=="no":
                                    start=False
                                    break
                                else:
                                    print("Please enter either (yes) or (no).!!")
                                    True



                    elif del_word=="no":
                        print("Operation failed!!")
                        while True:
                            operation=input("Are you continuing with the deletion process?(yes/no): ")
                            if operation=="yes":
                                break
                            elif operation=="no":
                                start=False
                                break
                            else:
                                print("Please enter either (yes) or (no).!!")
                                True
                             

                    else:
                        print("Please enter either (Yes) or (No).!!")
                else:
                    print("This word is not in the list; please add it.")
                    while True:
                            
                        operation=input("Are you continuing with the deletion process?(yes/no): ")
                        if operation=="yes":
                                break
                        elif operation=="no":
                            start=False
                            break
                        else:
                            print("Please enter either (yes) or (no).!!")
                            True

            else:
                print("""1. The word must start with a capital letter.
                        2. The word must be between 2 and 30 characters long.
                        3.Please do not enter emojis.
                        """)
            
    def Word_List(self):
        running=True
        while(running==True):
            print("Display list of words with meanings!")
            with open("py.json","r") as f:
                words=json.load(f)
                print(words)
            while True:
                back=input("Back?:(yes/no) ")
                if back=="yes":
                    running=False
                    break
                elif back=="no":
                    break
                else:
                    print("Please enter either (yes) or (no).!!")
                    True
    
    def Exit(selfe):
        while True:
            exit=input("Do you to exit the program?(yes/no): ")
            if exit=="yes":
                raise SystemExit()
            elif exit=="no":
                break
            else:
                print("Please enter either (yes) or (no).!!")
                True








                
                 
                
                           
        

