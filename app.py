"""Interactive terminal interface."""
from dialogue import Assistant

def main():
    bot = Assistant()
    print('Specialist Referral Scheduling Assistant | Group 2 | Synthetic data only')
    print(bot.respond('help'))
    while True:
        try: message = input('You: ')
        except (EOFError,KeyboardInterrupt): break
        if message.strip().lower() == 'quit': break
        print('Bot:',bot.respond(message))

if __name__ == '__main__': main()
