#Work of Agie, Louis, Nizaar

musicQueue = []
pastMusicQueue = []

def makeMusicQueue(list):
    for i in range (5):
        music = input("What music do you want to queue: ")
        list.append(music)
    return list

def skipForward(list):
    switchedIndex = int(input("What index do you want to skip forward to: "))
    tempIndex = 0
    tempMusic = ""
    for i in range(switchedIndex):
        tempMusic = list[tempIndex]
        list[tempIndex] = list[switchedIndex]
        list[switchedIndex] = tempMusic
        tempIndex += 1
    return list


def playMusic(list, list2):
    print("Music currently playing:", list[0])
    playedMusic = list[0]
    list2.append(playedMusic)
    musicQueue.pop(0)
    return

def backwards(list, list2):
    if(len(list2) == 0):
        print("nothing to go back to")
    else: 
        list.insert(0, list2.pop(0))
    return list




def main():
    start = True
    choice = None
    while start:
        print("Welcome to the music center, choose your feature:")
        print("1. Make a music queue list")
        print("2. skip foward")
        print("3. play music")
        print("4. go Backwards")
        print("5. Exit")
        choice = input("Enter your choice here: ")
        
        if choice == "1":
            music_list = makeMusicQueue(musicQueue)
            print("The current music queue is:", music_list)
            
        elif choice == "2":
            print("Skipping forward to:", skipForward(musicQueue))
            
        elif choice == "3":
            print("Playing current music:", playMusic(musicQueue, pastMusicQueue))
        
        elif choice == "4":
            print("Skip backward to music:", backwards(musicQueue, pastMusicQueue))
            
        elif choice == "5":
            print("Exiting the system")
            start = False
            
main()
            
            
        
        
            
        
        
    
    