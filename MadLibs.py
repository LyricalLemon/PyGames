with open("story.txt", "r") as f:
    story = f.read()
          
words = []
startOfWord = -1

targetStart = "<"
targetEnd = ">"

for i, char in enumerate(story):
    if char == targetStart:
        startOfWord = i
        #nvm i cba to finish this boring ass project 
