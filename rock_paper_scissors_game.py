
def game(): 
    
    print("****Welcome to Rock -paper-Scissors Game ***** \n")
    print("Instruction \n")
    print("   user choose any one choice :'Rock' ,'Paper' ,'Scissor'\n")
    print("for Play again type yes and for quit the game type no")
    
    user_score = 0
    computer_score = 0
    playing = True
    while playing:
        
        
        user_choice = input("enter your choice given above in instruction :")
        
        import random
        itme_list=["rock","paper","scissor"]
        computer_choice = random.choice(itme_list)
        
        print(f"user choice = [{user_choice}] | computer choice = [{computer_choice}]\n")
        
        if user_choice == computer_choice :
            print("the match is tie")
            
        elif user_choice == "rock":
            if computer_choice == "paper" :
                print("paper fold rock so computer win")
                computer_score += 1
            elif computer_choice == "scissor" :
                print("rock smashes scissore so user win")
                user_score +=1
        elif user_choice == "paper":
            if computer_choice == "rock":
                print("paper fold rock so user win")
                user_score +=1
            elif computer_choice == "scissor":
                print("scissor cut paper so computer win")
                computer_score+=1

        elif user_choice == "scissor":
            if computer_choice == "paper":
                print("scissor cut paper so user win ")
                user_score += 1
            elif computer_choice == "rock":
                print("rock smashes scissor so computer win")
                computer_score +=1
        else :
            print("you choice wrong button so pleas choice correct choice")
    
        
        play_again = input("do you want to play again (yes / no)")
        if play_again == "no":
            break
        elif play_again == "yes":
            playing = True
        else :
            print ("wrong button")
    print (f"total score  of  user : {user_score}| computer socre : {computer_score}")
    print ("thank you for playing ")
game()




        

   