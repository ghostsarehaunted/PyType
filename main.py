# Might add a 10, 20 and 30 word option for it?
import time
import random
level_typegame = 1
score = 0
max_length = 15
# Old word list, replaced with variables for the word list options
# chars = ["python", "distro", "install", "linux", "packages", "arch", "suse", "grub", "linus", "canonical", "ubuntu", "i386", "arrays", "bash", "privacy", "open", "source", "git", "push", "commit", "pull", "request",
#          "kernel", "debian", "terminal", "fedora", "ram", "cpu", "processor", "task", "program", "distro", "hop",]
print("Welcome to PyType!")
print("Change word list: ")
print("1 = 10 Words")
print("2 = 20 Words")
print("3 = Full random list")
select_ver = input("What word limit do you want to go by? (1, 2 or 3): ")
if select_ver == "1":
    chars = ["arrays", "bash", "privacy", "open", "source", "git", "push", "commit", "pull", "request",]
if select_ver == "2":
    chars = ["kernel", "debian", "terminal", "fedora", "ram", "cpu", "processor", "task", "program", "distro", "hop", "python", "distro", "install", "linux", "packages", "arch", "suse", "grub",]
if select_ver == "3":
    chars = ["python", "distro", "install", "linux", "packages", "arch", "suse", "grub", "linus", "canonical", "ubuntu", "i386", "arrays", "bash", "privacy", "open", "source", "git", "push", "commit", "pull", "request",
          "kernel", "debian", "terminal", "fedora", "ram", "cpu", "processor", "task", "program", "distro", "hop",]
input("Press any key to start: ")

while level_typegame <= max_length:
    length = level_typegame + 2 # starts at three characters
    sequence = ' '.join(random.choices(chars, k=length)) # Joins all words with a space, so that when the user types space it counts as correct
    print(f"\nLevel {level_typegame}")
    print("Type what is shown below: ")
    print(sequence)
    start_time_typegame = time.time()
    user_input_typegame = input("Type here: ")
    elapsed_time_typegame = round(time.time() - start_time_typegame, 2)
    if user_input_typegame == sequence:
        print(f"Correct! - Time: {elapsed_time_typegame}")
        score += 1
        level_typegame += 1
    else:
        print("\nIncorrect.")
        print(f"Correct sequence: {sequence}")
        print(f"Final score: {score}")
        break
    if score == max_length:
        print("You have reached the max score!")
