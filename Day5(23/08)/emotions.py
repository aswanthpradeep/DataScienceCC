emotions = {
  "happy": "😊",
  "sad" : "🥺",
  "laugh": "😂",
  "sorrow":"😭",
  "":""
}
emotion = "emotion not found"
while True:
  print("How do You FEEls now")
  choice = input()
  if choice in emotions:
    print(emotions[choice])
    



