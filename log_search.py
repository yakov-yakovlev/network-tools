filename = input("Enter log file name: ")
word = input("Enter word to search, for example ERROR: ")

with open(filename) as f:
    for line in f:
        if word in line:
            print(line.strip())





