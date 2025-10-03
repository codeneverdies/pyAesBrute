"""
Author: codeneverdies
Purpose: Brute force the password of a file encrypted by pyAesCrypt.
"""

import asyncio
import aiofiles
import argparse
from pyAesCrypt import decryptFile

aes_crack = argparse.ArgumentParser(prog='pyAesBrute', description='Brute Force the password of a file encrypted by pyAesCrypt.', epilog='Just a script.')
aes_crack.add_argument('-w', '--wordlist', required=True, type=str, help='Path to wordlist.')
aes_crack.add_argument('-f', '--file', required=True, type=str, help='Path of file to brute force password.')
args = aes_crack.parse_args()

found_event = asyncio.Event()

async def try_password(file, password):
    password = password.strip('\n')
    if found_event.is_set():
        return
    try:
        decryptFile(file, "decrypted.out", password)
    except Exception:
        pass
    else:
        print(f"Password found: {password}\n")
        found_event.set()

async def main():
    print("Starting pyAesBrute...\n")
    async with aiofiles.open(args.wordlist, 'r') as f:
        async with asyncio.TaskGroup() as tg:
            async for password in f:
                if found_event.is_set():
                    break
                tg.create_task(try_password(args.file, password))

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Exiting...\n")