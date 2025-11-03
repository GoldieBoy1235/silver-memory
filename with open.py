with open('codinal.txt', 'w') as file:
   file.write("Hi! I am penguin and im 1 million yrs old.")
file.close()


with open('codingal.txt', 'r') as file:
   data = file.readlines()
   print("Word in this file are...")
   for line in data:
      word = line.split()
      print (word)
file.close()