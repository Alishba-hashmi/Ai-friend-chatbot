def chatbot():
    print("Hi! I am your AI Friend Chatbot.")

    # User ka name
    name = input("What's your name? ")
    print(f"Nice to meet you, {name}!")

    # Favorite color
    color = input("What's your favorite color? ")
    if color.lower() == "pink":
        print("Wow! Pink is so cute and lovely.")
    elif color.lower() == "black":
        print("Black is bold and classy.")
    elif color.lower() == "blue":
        print("Blue feels so calm and peaceful.")
    else:
        print(f"{color.capitalize()} is a beautiful color!")

    # Hobby
    hobby = input("What's your favorite hobby? ")
    print(f"That's amazing, {name}! I think {hobby} makes life more fun.")

    # Education
    study = input("What subject are you studying these days? ")
    if study.lower() in ["math", "mathematics"]:
        print("Numbers are powerful! Math makes your brain sharp.")
    elif study.lower() in ["science", "physics", "chemistry", "biology"]:
        print("Science is amazing! It helps us understand the world better.")
    elif study.lower() in ["computer", "computer science", "cs", "programming"]:
        print("Computer Science is the future. Keep learning and coding!")
    else:
        print(f"{study.capitalize()} sounds interesting! Keep studying hard.")

    # Mood
    mood = input("How are you feeling today? (happy/sad/tired/excited) ")
    if mood.lower() == "happy":
        print("Yay! Stay happy and keep smiling.")
    elif mood.lower() == "sad":
        print("Ohh, don’t worry. Everything will be fine soon.")
    elif mood.lower() == "tired":
        print("Take some rest and drink water.")
    elif mood.lower() == "excited":
        print("Wow! I love your energy. Keep it up!")
    else:
        print("Thanks for sharing your mood!")

    # Ending with a fun fact
    print("Did you know? The first ever chatbot was created in 1966 and was named ELIZA!")
    print(f"It was really nice talking with you, {name}. Bye!")

# Run chatbot
chatbot()
