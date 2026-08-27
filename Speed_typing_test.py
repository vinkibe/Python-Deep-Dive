import time

print("SPEED TYPING TEST!")

sentence = "abcdefghijklmnopqrstuvwxyz"

print("\nType the following sentence as fast as you can:")
print(sentence)

input("\nPress enter to start...")

start = time.time()

typed = input("\n START TYPING !!!")

end = time.time()

time_taken = round(end-start, 2)

speed = round(len(sentence)/time_taken, 2)

print("\nTime taken: ", time_taken, "seconds")
print("\nTyping speed: ", speed, "characters per second")