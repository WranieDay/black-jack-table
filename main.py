from usr_gameplay import new_game, replay

def main():
    while True:
        new_game()
        if not replay():
            break

if __name__ == "__main__":
    main()