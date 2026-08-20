from main import *
print("welcome!")


while True :
    print("| Add | Edit | Remove | Word List | Exit! |")
    choice=input("choice: ")

    if not choice.isnumeric():
        if choice=="Add":
            
            object_word=Word("","")
            object_word.Add()

        elif choice=="Edit":

            object_word=Word("","")
            object_word.Edit()

        elif choice=="Remove":
            object_word=Word("","")
            object_word.Remove()
            
        elif choice=="Word List":
            object_word=Word("","")
            object_word.Word_List()
            
        elif choice=="Exit":
            object_word=Word("","")
            object_word.Exit()

            
        else:
            print("Please choose from the options above!.")
    else:
        print("Please use letters.")

