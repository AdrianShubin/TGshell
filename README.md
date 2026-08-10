# TGshell

TGshell is an unoficial Telegram client written in python.
It is ran in the terminal (no GUI).
By using commands you can do: selecting chats, sending messages, setting an encryption password, do the diffie-hellman key exchange (manually) and quickly deleting messages.

## Why i made this

I made this project to not rely on big companies to protect us. There are some big privacy concerns right now on the internet (age verification, ai slop and EU-chat control debates)
With this you should be able to bypass all types of EU Chat control laws.

## About me

My name is Adrian Shubin. I am not a proffesional programmer. I do not know much about security.
I warn you that this program might have big flaws, be carefull with how you use this and be aware that this is just an experimental idea, rather than a fully tested proffesional script.

## Features

- Commands for the shell to select chats, send and receive messages and quickly delete messages.
- Client side encryption. (using AES GCM and Argon2id)
- Diffie-hellman key exchange commands.

## Installation and usage

You can run this in Windows, Linux, MacOS, iOS and probably Android too.
Any other operating systems that fully support python might work too.

For iOS you need the A-shell app.
For Android you need Termux app.

You need python version 3.6 or higher. (because of f-strings)
You need the python libraries: telethon, pycryptodome, argon2-cffi, prompt_toolkit.

navigate to the main folder and run:

```bash
pip install -r requirements.txt   
```

After installing everything, you need to make an account for Telethon.
Go to this website:
https://my.telegram.org/
After that, you need to edit the TGshell_login.py variables to match what the website gave to you.

```python
api_id = 0
api_hash = ""
```

To run the program, navigate to the main folder and run:

```bash
python3 main.py
```
If you want to simulate a conversation with multiple people, or if you have multiple devices that might run this program at the same time, while having only one Telegram account, you can use this command:

```bash
python3 main.py Alice
```
This will create an Alice.session file and it will let you run multiple instances of the program simultaniously. If you try to run the program twice, you will get an database lock error in the second time, so you might need multiple sessions.

Tgshell commands
```TGshell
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
```
/dh_get_m works, but /dh_get might not, because I could not test that command.
If you do /password, and hit the enter button twice, you will set the password to nothing, and no encryption will be done.

## FAQ

#### How secure is this?

I cannot guarantee complete security. This is an experimental program. If there are no bugs, it should be very secure in theory. I use external libraries for AES GCM and Argon2id, instead of writing it myself to avoid bugs and bad performance. I have tested it with two accounts and it seems to be working.

#### What do you mean when you say encryption password?

The encryption password is basically the key. You are supposed to aggree on a certain password like "qwerty123".
When you do the password with /password command, your input goes through the Argon2id algorithm, it is a very strong and purposefully slow algorithm (to protect against brute force attacks). Also there is a password salt and an IV for the encryption. Your message gets encypted with the key and gets sent, if the other person know the password, they can read it.

#### What if i enter the wrong password?

Your passwords are not stored anywhere. When you close the program, the information is lost about the password. (not even the hashes are stored). If you try to load a conversation with a wrong password you will see a bunch of random characters, or you will see: "something went wrong with decryption". You can always do /password and retry.

Make sure that the password is strong and not easily obtained with brute force.

#### How to agree on the password safely?

There are two ways you can do that. you can agree on a password offline. Or you can do it online but make sure you are encrypted when doing that. you can use a messenger, or call each other if you know for 100% that it is safe. You can also use the Diffie-Hellman key exchange method. If you both do the /dh_send command, both of you will send a message "DH:" followed by an astronomically large number. you need to copy the number that you received from the other person, and paste it when doing the /dh_get_m command (or just do dh_get command which will find it automatically). After that you can text each other on what password should be used.

## Authors

- [@AdrianShubin](https://github.com/AdrianShubin)

## License

[MIT](https://choosealicense.com/licenses/mit/)
