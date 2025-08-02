import random

def main():

    
    
    global count
    global display
    global word
    global guessed_letters
    global length
    global play_game
    global final

    car_and_plane_models_and_companies = ["lamborghini", "ferarri", "porsche", "tesla", "bugatti", "koneigsegg", "mclaren", "aston martin", "bentley", "rolce royce", "Concorde", "Boeing 747", "Airbus A380", "Cessna 172", "piper cub", "Boeing 777", "Boeing 787", "Airbus A330", "Airbus A350", "McDonnald Douglas DC-10", "Lockheed Martin C-130 Hercules", "Lockheed Martin F-22 Raptor", "McDonnald Douglas F-15 Eagle"]

    final = word
    length = len(word)
    count = 0
    display = "_" * length
    guessed_letters = []
    play_game = ""
    word = random.choice(car_and_plane_models_and_companies)