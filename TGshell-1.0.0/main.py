from telethon import TelegramClient
from telethon import events
import asyncio
import os
import sys
from prompt_toolkit import PromptSession
from prompt_toolkit.completion import WordCompleter
from prompt_toolkit.patch_stdout import patch_stdout
from prompt_toolkit.formatted_text import FormattedText
from prompt_toolkit import print_formatted_text
from TGshell_colored_text import *
from TGshell_encryption import *
from TGshell_login import *
import warnings
warnings.filterwarnings("ignore", category=RuntimeWarning)

try:
    # For testing purposes if you activate this program with the command: "python3 main.py alice", you will create an alice.session file
    # If you write the command in the terminal: "python3 main.py bob", you will create a bob.session file
    # This can be usefull for simulating conversations with only one telegram account
    session_name = sys.argv[1]
except:
    session_name = "main"

# This is the main code of TGshell
# I do not recommend to change anything in the code that has to do with security, because a small mistake can ruin everything
# You can change client sided stuff, like change the colors, make custom commands, etc.
# Go to TGshell_login.py to set your login variables
# If new user, use https://my.telegram.org/ to get your api_id and api_hash

# Clear terminal outputs
# This function fixes the clear screen bug in iOS a-shell app
def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(1000 * "\n")
    os.system('cls' if os.name == 'nt' else 'clear')

clear_terminal()

title_text = f"""{BLUE}
|||||| |||||| |||||| ||  || |||||| ||   ||
  ||   ||     ||     ||  || ||     ||   ||
  ||   ||  || |||||| |||||| |||||| ||   ||
  ||   ||  ||     || ||  || ||     ||   ||
  ||   |||||| |||||| ||  || |||||| |||| ||||
Version 1.0.0
{RED}{session_name * int(session_name != "main")}
{GRAY}Welcome to TGshell, a python text encryptor extension for telegram
Start by typing /help{RESET}
"""

# This replaces the vertical lines with rectangle symbols because normal ascii characters look ugly
title_text = title_text.replace("|", "▉")
print(title_text)

# This is your encryption password, you can set it to what you want with /password, 
# But if you use one password very often, you can set a default one
# You need to share this password offline, so that you have a proper E2EE
# Or you can do Diffie-Hellman key exchange for setting up a password (you can use diffie helmann permanently but you will have to do it manually and it might be annoying)
password = ""

echo_password = False

# 777000 is the telegram contact (where telegram sends you login verifications and telegram update information)
contact = 777000
contact_index = 0
message = ""

# All dialogs in a list
alldialogs_id = []
alldialogs_names = []

dh_secret_key = 0
dh_public_key = 0
dh_final_key = 0


# Diffie Hellman
def dh_set_final_key(inp):
    global dh_final_key
    try:
        dh_gotten_key = int(inp)
        dh_final_key = pow(dh_gotten_key, dh_secret_key, modulus)

        print(f"{"\033[32m"}{"\033[1m"}Diffie-Hellman key exchange successfully set{"\033[0m"}")
    except:
        print(f"{"\033[31m"}{"\033[4m"}input not recognized as diffie-hellman key{"\033[0m"}")

# Store chat id and chat names in a list
async def make_contacts_list(client):
    global alldialogs_id, alldialogs_names
    alldialogs_id = []
    alldialogs_names = []
    async for dialog in client.iter_dialogs():
        alldialogs_id.append(dialog.id)
        alldialogs_names.append(dialog.name.lower())

# Print all chats you have
async def get_contacts(client):
    async for dialog in client.iter_dialogs():
        print(dialog.name, dialog.id)
    print("\n")

# Function responsible for instantly printing incoming messages
def setup_handlers(client):
    #@client.on(events.NewMessage(incoming=True)) # only echo incomming messages (from other people)
    @client.on(events.NewMessage()) # echo both incomming messages and your own messages
    
    async def handler(event):
        sender = await event.get_sender()
        name = getattr(sender, 'first_name', None) or getattr(sender, 'username', 'Unknown')
        if event.chat_id == contact:
            # For some reason ansi escape codes didnt work here and this had to be used
            if password != "":
                print_formatted_text(FormattedText([
                    ('ansigreen bold', f'{name}'),
                    ('ansigreen', f': {decrypt(password, event.text)}')
                ]))
            else:
                print_formatted_text(FormattedText([
                    ('ansigreen bold', f'{name}'),
                    ('ansigreen', f': {event.text}')
                ]))

# Send message to selected person (/send to send, and /go to select person)
async def send(client, password):
    encrypted_message = message
    if password != "":
        encrypted_message = encrypt(password, message)
    await client.send_message(contact, encrypted_message)
    print_colored(f"Message sent to {alldialogs_names[alldialogs_id.index(contact)]}", GREEN, BOLD)

# Auto complete input commands by pressing tab
session = PromptSession()
commands_completer = ["/help", "/password", "/dh_send", "/dh_get", "/dh_get_m", "/go", "/send", "/rm", "/e", "/getchats", "/load", "/clear", "/q"]

# The terminal code
async def listen_to_commands(client):
    global contact, message, password, dh_secret_key, dh_public_key, dh_final_key

    # The input() functinon didnt work because its not asynchronious, so prompt_toolkit has its own function
    with patch_stdout():
        inp = await session.prompt_async(FormattedText([('ansiblue bold', '>>> ')]), completer=commands_completer)
    
    if inp == "/help":
        print(f"""{GRAY}
/password (sets your encryption en decryption password)
/dh_send (sends Diffie Hellman public key)
/dh_get (gets private agreed key by searching the public key of the OTHER person)
/dh_get_m (gets private agreed key by manually pasting the public key of the OTHER person)
/go <dialog.name (str) or dialog.id (int)> (selects chat)
/send <message str> (sends your message to the selected person or group)
/rm (deletes all messages for everyone in selected chat)
/e (emergency exit: clears screen and delets all messages in selected chat and quits program)
/load <number int> (loads last messages of the selected person or group, with the amount being the number written)
/getchats (list chats)
/clear (clears screen)
/q (quits the program)

it is not a big deal if you enter a wrong password, your messages are just going to get encrypted wrong,
meaning the other person wont be able to read it, and incoming messages wont be readable
The password is not stored anywhere, not even as a hash, and your messages also are not stored anywhere

"/send" is not necessary, just writing the message without it starting with a slash is enough
"/send" is only needed for debugging or if you need to send a message that literally starts with a "/"

How to actually start communicating privately?
There are 2 ways of doing this:

The password method:
    Step 1: Talk to each other in real life, in a safe environment and agree on a password
    Step 2: When running TGshell, do the /password command, and enter the password
    Step 3: Start chatting, make sure that you both can read each others messages and that these messages are unreadable in the real Telegram client

The Diffie-Hellman method:
    Step 1: Both start running TGshell and agree on doing the DH method
    Step 2: Both do the /dh_send command
    Step 3: Copy the number after "DH:" that is send by the other person (not your own number!)
    Step 4: Do the dh_get command or do dh_get_m paste the number manually
    Step 5: start chatting and check if you both can read the messages and that its actually encrypting
              
Note that this project is experimental and might have bugs    
{RESET}""")

    elif inp == "/password":
        password_session = PromptSession()
        with patch_stdout():
            password = await password_session.prompt_async("enter password: ", is_password=True)
        
        if password != "":
            if echo_password:
                print_colored(f"password set to {password}", GREEN, BOLD)
            else:
                print_colored("password successfully made", GREEN, BOLD)
        else:
            print_colored("password set to nothing! now your messages are not encrypted", YELLOW, BOLD)

    elif inp == "/dh_send":
        dh_secret_key = randomized_dh_secret_key()
        dh_public_key = pow(base, dh_secret_key, modulus)
        message = "DH:" + str(dh_public_key)
        await send(client, "")

    # Search for the DH public key that was sent by someone else (going through the last 20 messages)
    elif inp == "/dh_get":
        #loaded_messages = []
        #limit = int(inp[5:].strip())
        dh_gotten_public_key = ""
        limit = 20
        async for msg in client.iter_messages(contact, limit=limit):
            if msg.text:
                sender = await msg.get_sender()
                name = getattr(sender, 'first_name', None) or getattr(sender, 'username', 'Unknown')
                if not msg.out:
                    if msg.text.startswith("DH:"):
                        dh_gotten_public_key = msg.text[3:]
                        break
        
        dh_set_final_key(dh_gotten_public_key)
        password = str(dh_final_key)
    
    elif inp == "/dh_get_m":
        dh_session = PromptSession()
        dh_gotten_public_key = await dh_session.prompt_async('paste here the dh you got from the other person (the number after "DH:"): ')
        dh_set_final_key(dh_gotten_public_key)

        password = str(dh_final_key)
        #print("secret key", dh_secret_key)
        #print("\n")
        #print("public key", dh_public_key)
        #print("\n")
        #print("gotten key", dh_gotten_public_key)
        #print("\n")
        #print("final key", dh_final_key)
        #print("\n")

    elif inp.startswith("/go"):
        person = inp[4:]
        person = person.lower()
        # Check if the persons id was entered
        try:
            person = int(person)
            contact = person
        except:
            person_found = False
            # Check if the full username is entered
            for i, j in enumerate(alldialogs_names):
                if person == j:
                    person = i
                    person_found = True
                    break
            # Check if the name was partially entered
            if not person_found:
                for i, j in enumerate(alldialogs_names):
                    if person in j:
                        person = i
                        person_found = True
                        break
            if person_found:
                contact = alldialogs_id[person]
                print_colored(f"{alldialogs_names[person]} is selected", GREEN, BOLD)
            else:
                print_colored(f"{person} not found", RED, UNDERLINE)
    
    elif inp.startswith("/send"):
        message = inp[5:]
        if message != "":
            await send(client, password)
        else:
            print_colored("your message has to be something", RED, UNDERLINE)
    
    elif inp.startswith("/load"):
        try:
            loaded_messages = []
            limit = int(inp[5:].strip())
            async for msg in client.iter_messages(contact, limit=limit):
                if msg.text:
                    sender = await msg.get_sender()
                    name = getattr(sender, 'first_name', None) or getattr(sender, 'username', 'Unknown')
                    if password != "":
                        if msg.out:
                            loaded_messages.append(f"{BLUE}You: {decrypt(password, msg.text)}{RESET}")
                        else:
                            loaded_messages.append(f"{GREEN}{BOLD}{name}{RESET}{GREEN}: {decrypt(password, msg.text)}{RESET}")
                    else:
                        if msg.out:
                            loaded_messages.append(f"{BLUE}You: {msg.text}{RESET}")
                        else:
                            loaded_messages.append(f"{GREEN}{BOLD}{name}{RESET}{GREEN}: {msg.text}{RESET}")
            
            # The messages loaded need to be printed in reverse order to match how telegram would display them
            loaded_messages.reverse()
            print("\n")

            for msg in loaded_messages:
                print(msg)
            print("\n")
        except ValueError:
            print_colored("Usage: /load <number>", RED, UNDERLINE)

    # Kind of useless with autocomplete
    elif inp == "/getchats":
        await get_contacts(client)
    
    # It clears the terminal screen but doesnt delete any messages

    elif inp == "/rm" or inp == "/e":
        ids = []

        async for msg in client.iter_messages(contact):
            ids.append(msg.id)

            if len(ids) >= 100:
                await client.delete_messages(contact, ids, revoke=True)
                ids.clear()

        if ids:
            await client.delete_messages(contact, ids, revoke=True)

        if inp == "/rm":
            print_colored("Messages are deleted", GREEN, BOLD)
        elif inp == "/e":
            clear_terminal()
            sys.exit()


    elif inp == "/clear":
        clear_terminal()
        print(title_text)

    elif inp == "/q":
        clear_terminal()
        sys.exit()
    
    else:
        # If wrong command, say its wrong. If "/"" isnt the first symbol (no command), then assume it's meant to be /send
        # And sending a message isnt possible if its empty
        if inp.startswith("/"):
            print_colored(f"{inp} is not recognised as a valid TGshell command", RED, UNDERLINE)
        else:
            if inp != "":
                message = inp
                await send(client, password)
            else:
                print_colored("your message has to be something", RED, UNDERLINE)

async def main():
    global alldialogs_id, alldialogs_names, commands_completer, password
    #client = TelegramClient("main", api_id, api_hash) session_name
    client = TelegramClient(session_name, api_id, api_hash)
    await client.start()
    setup_handlers(client)
    await make_contacts_list(client)

    # /go <name> is also included in autocomplete 
    commands_completer += [f"/go {name}" for name in alldialogs_names]
    commands_completer = WordCompleter(commands_completer, sentence=True)


    while True:
        await listen_to_commands(client)


asyncio.run(main())
