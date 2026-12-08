while True:
    words = [
    'apple', 'beach', 'brain', 'bread', 'brush', 'chair', 'chest', 'chord', 
    'click', 'clock', 'cloud', 'dance', 'diary', 'drink', 'earth', 'flute', 
    'fruit', 'ghost', 'grape', 'green', 'guard', 'heart', 'house', 'juice', 
    'light', 'lemon', 'melon', 'money', 'music', 'night', 'ocean', 'party', 
    'piano', 'pilot', 'plane', 'phone', 'pizza', 'plant', 'radio', 'river', 
    'robot', 'shirt', 'shoes', 'smile', 'snake', 'space', 'spoon', 'storm', 
    'table', 'tiger', 'toast', 'touch', 'train', 'truck', 'voice', 'water', 
    'watch', 'whale', 'world', 'zebra', 'balloon', 'bicycle', 'blanket', 
    'captain', 'central', 'chicken', 'college', 'comfort', 'country', 
    'crystal', 'diamond', 'dolphin', 'element', 'evening', 'factory', 
    'feather', 'festival', 'freedom', 'grammar', 'holiday', 'journey', 
    'justice', 'kitchen', 'lantern', 'library', 'morning', 'mystery', 
    'natural', 'notebook', 'outside', 'package', 'pancake', 'partner', 
    'picture', 'plastic', 'postage', 'problem', 'promise', 'quality', 
    'quarter', 'rainbow', 'science', 'service', 'shampoo', 'silence', 
    'silver', 'stadium', 'starfish', 'station', 'student', 'sunlight', 
    'surface', 'therapy', 'thunder', 'tourist', 'trouble', 'universe', 
    'village', 'weather', 'wedding', 'adventure', 'algorithm', 'alphabet', 
    'ambulance', 'aquarium', 'astronaut', 'backbone', 'beautiful', 
    'broadcast', 'butterfly', 'calendar', 'category', 'celebrate', 
    'champion', 'chocolate', 'community', 'computer', 'condition', 
    'different', 'dinosaur', 'education', 'elephant', 'enormous', 
    'equipment', 'expensive', 'experience', 'favourite', 'fountain', 
    'furniture', 'generate', 'hospital', 'important', 'inventory', 
    'invisible', 'landscape', 'lightning', 'magnificent', 'mountain', 
    'neighbor', 'nightmare', 'orchestra', 'parachute', 'passenger', 
    'personal', 'platform', 'pollution', 'property', 'question', 
    'rectangle', 'sandwich', 'signature', 'skeleton', 'software', 
    'spaceship', 'strawberry', 'structure', 'telephone', 'television', 
    'transport', 'umbrella', 'vacation', 'vegetable', 'yesterday'
    ]
# 183 words
    lives = 5  
    print("NOTE- There are 5 ❤ lives\n      You can enter only letter and one at a time\n      Thank you") 
    all_letters = "abcdefghijklmnopqrstuvwxyz"
    import random
    computer_word = random.choice(words)
    current_status = ["_"*len(computer_word)]   
    print("The word contains",len(computer_word),"letters")
    print(current_status[0])
    letters_guessed = []
    while lives>=1 and (current_status[len(current_status)-1])!= computer_word :
        letter =  input("Guess a letter: ")
        if letter not in all_letters or len(letter)!=1:
            break
        else:
            if letter in computer_word:
                if letter in letters_guessed:
                    print("You already had guessed the letter \"",letter,"\"")
                else:
                    letters_guessed.append(letter)
                    for i in range(0,len(computer_word)):
                        if letter== computer_word[i]:
                            current_status.append(current_status[len(current_status)-1][:i] + letter + current_status[len(current_status)-1][i+1:])         
                    print("You guessed correct \"",letter,"\" is in the word")
            else:
                print("Your guess is wrong, The \"",letter,"\" is not in the word")
                lives-=1 
            print("Current status:- ")
            print(current_status[len(current_status)-1])
            print("Lives left:",lives,"❤")
    if letter not in all_letters or len(letter)!=1:
        print("You can enter only letter and one at a time")
        print("Now try gain from starting from new word")
        continue
    else:
        print("The word was",computer_word)
        if current_status[len(current_status)-1] == computer_word:
            print("Congrats ! You guessed the word right\nYOU WIN !")
        if lives == 0 :
            print("OOPS !\nYou loosed all your lives\nTry again")
        replay = input("Enter YES to play again: ")
        if replay.lower() == "yes":
            continue
    break