
def bot(message):
    return f"You said: {message}"

def main():
    user_input = input('Ask something: ')
    print(bot(user_input))

if __name__ == "__main__":
    main()