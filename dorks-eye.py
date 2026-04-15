#!/usr/bin/env/python3
# This Python file uses the following encoding: utf-8

# ===== #
#   
# ▀█████████▄     ▄████████         Websites: HackingPassion.com | Bullseye0.com
#   ███    ███   ███    ███         Author: Jolanda de Koff | Bulls Eye
#   ███    ███   ███    █▀          GitHub: https://github.com/BullsEye0
#  ▄███▄▄▄██▀   ▄███▄▄▄             LinkedIn: https://www.linkedin.com/in/jolandadekoff
# ▀▀███▀▀▀██▄  ▀▀███▀▀▀             Facebook Group: https://www.facebook.com/groups/hack.passion/
#   ███    ██▄   ███    █▄          Facebook: https://www.facebook.com/profile.php?id=100069546190609
#   ███    ███   ███    ███         YouTube: https://www.youtube.com/@HackingPassion
# ▄█████████▀    ██████████         LBRY: https://lbry.tv/$/invite/@hackingpassion:9
#                                   Github Sponsor: https://github.com/sponsors/BullsEye0
#          Bulls Eye..!
# ===== #

# ===== #
# Created April | Copyright (c) 2020 Jolanda de Koff.
# Updated October 2025 - Multi Search Engine
# ===== #

########################################################################

# A notice to all nerds and n00bs...
# If you will copy the developer's work it will not make you a hacker..!
# Respect all developers, we doing this because it's fun...

########################################################################


from __future__ import print_function
try:
    from ddgs import DDGS
except ImportError:
    print("\n[!] Error: ddgs is not installed!")
    print("[!] Install with: pip install ddgs\n")
    exit(1)

try:
    from googlesearch import search as google_search
except ImportError:
    google_search = None

import sys
import time
import requests
from bs4 import BeautifulSoup
import urllib.parse


if sys.version_info.major < 3:
    print ("\n[x] ..n00b.. Dorks Eye Is Not Supported For python 2.x Use Python 3.x \n")
    print ("\n\n\tDorks Eye \033[1;91mI like to See Ya, Hacking \033[0m😃\n\n")
    exit()


class colors:
    CRED2 = "\33[91m"
    CBLUE2 = "\33[94m"
    ENDC = "\033[0m"


banner = ("""

    ▓█████▄  ▒█████   ██▀███   ██ ▄█▀  ██████    ▓█████▓██   ██▓▓█████
    ▒██▀ ██▌▒██▒  ██▒▓██ ▒ ██▒ ██▄█▒ ▒██    ▒    ▓█   ▀ ▒██  ██▒▓█   ▀
    ░██   █▌▒██░  ██▒▓██ ░▄█ ▒▓███▄░ ░ ▓██▄      ▒███    ▒██ ██░▒███
    ░▓█▄   ▌▒██   ██░▒██▀▀█▄  ▓██ █▄   ▒   ██▒   ▒▓█  ▄  ░ ▐██▓░▒▓█  ▄
    ░▒████▓ ░ ████▓▒░░██▓ ▒██▒▒██▒ █▄▒██████▒▒   ░▒████▒ ░ ██▒▓░░▒████▒
    ▒▒▓  ▒ ░ ▒░▒░▒░ ░ ▒▓ ░▒▓░▒ ▒▒ ▓▒▒ ▒▓▒ ▒ ░   ░░ ▒░ ░  ██▒▒▒ ░░ ▒░ ░
    ░ ▒  ▒   ░ ▒ ▒░   ░▒ ░ ▒░░ ░▒ ▒░░ ░▒  ░ ░    ░ ░  ░▓██ ░▒░  ░ ░  ░
    ░ ░  ░ ░ ░ ░ ▒    ░░   ░ ░ ░░ ░ ░  ░  ░        ░   ▒ ▒ ░░     ░
    ░        ░ ░     ░     ░  ░         ░        ░  ░░ ░        ░  ░
    ░                                                  ░ ░  v2.0 """)


for col in banner:
    print(colors.CRED2 + col, end="")
    sys.stdout.flush()
    time.sleep(0.0025)

x = ("""
                Author:  Jolanda de Koff | Bulls Eye
                Github:  https://github.com/BullsEye0
                Website: https://HackingPassion.com\n """)
for col in x:
    print(colors.CBLUE2 + col, end="")
    sys.stdout.flush()
    time.sleep(0.0040)

y = "\n\t\tHi there, Shall we play a game..? 😃\n"
for col in y:
    print(colors.CRED2 + col, end="")
    sys.stdout.flush()
    time.sleep(0.1)

z = "\n"
for col in z:
    print(colors.ENDC + col, end="")
    sys.stdout.flush()
    time.sleep(0.4)


def duckduckgo(dork, amount):
    results = []
    try:
        with DDGS() as ddgs:
            for r in ddgs.text(dork, max_results=amount):
                results.append(r['href'])
    except Exception as e:
        print(f"[!] DuckDuckGo: {str(e)}")
    return results


def bing(dork, amount):
    results = []
    try:
        with DDGS() as ddgs:
            for r in ddgs.text(dork, backend="html", max_results=amount):
                results.append(r['href'])
    except Exception as e:
        print(f"[!] Bing: {str(e)}")
    return results


def google(dork, amount):
    results = []
    if google_search is None:
        print("[!] Google: googlesearch-python not installed")
        return results
    
    try:
        count = 0
        for result in google_search(dork):
            results.append(result)
            count += 1
            if count >= amount:
                break
            time.sleep(1)
    except Exception as e:
        print(f"[!] Google: {str(e)}")
    return results


def brave(dork, amount):
    results = []
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept-Encoding': 'gzip, deflate'
    }
    
    try:
        query = urllib.parse.quote_plus(dork)
        url = f"https://search.brave.com/search?q={query}"
        
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        links = soup.find_all('a')
        
        for link in links[:amount * 3]:
            href = link.get('href')
            if href and href.startswith('http') and 'brave.com' not in href:
                results.append(href)
                if len(results) >= amount:
                    break
                
    except Exception as e:
        print(f"[!] Brave: {str(e)}")
    
    return results


def yandex(dork, amount):
    results = []
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    
    try:
        query = urllib.parse.quote_plus(dork)
        url = f"https://yandex.com/search/?text={query}"
        
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        links = soup.find_all('a', attrs={'class': 'Link'})
        
        for link in links[:amount]:
            href = link.get('href')
            if href and href.startswith('http') and 'yandex' not in href:
                results.append(href)
                
    except Exception as e:
        print(f"[!] Yandex: {str(e)}")
    
    return results


def search_engine(engine, dork, amount):
    if engine == "duckduckgo":
        return duckduckgo(dork, amount)
    elif engine == "bing":
        return bing(dork, amount)
    elif engine == "google":
        return google(dork, amount)
    elif engine == "brave":
        return brave(dork, amount)
    elif engine == "yandex":
        return yandex(dork, amount)
    else:
        return []


try:
    print ("\n" + "  " + "»" * 78 + "\n")
    print ("[~] Choose Your Search Engine:\n")
    print ("[1] DuckDuckGo - Reliable, privacy-focused")
    print ("[2] Bing - Reliable, fast results")
    print ("[3] Google - Often blocked due to bot detection (YMMV)")
    print ("[4] Brave Search - Privacy-focused, independent index")
    print ("[5] Yandex - Reliable, different results")
    print ("[6] ALL")
    
    engine_choice = input("\n[+] Select Option (1-6): ").strip()
    
    data = input("[+] Do You Like To Save The Output In A File? (Y/N) ").strip()
    l0g = ("")

except KeyboardInterrupt:
        print ("\n")
        print ("\033[1;91m[!] User Interruption Detected..!\033[0")
        time.sleep(0.5)
        print ("\n\n\t\033[1;91m[!] I like to See Ya, Hacking \033[0m😃\n\n")
        time.sleep(0.5)
        sys.exit(1)


def logger(data):
    file = open((l0g) + ".txt", "a")
    file.write(str(data))
    file.write("\n")
    file.close()


if data.lower().startswith("y"):
    l0g = input("[~] Give The File a Name: ")
else:
    print ("[!] Saving is Skipped...")
    print ("\n" + "  " + "»" * 78 + "\n")


def load_dorks_from_txt(path):
    """Read dorks from a text file: one dork per line; skip empty lines and # comments."""
    path = path.strip().strip('"').strip("'")
    dorks_list = []
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                dorks_list.append(line)
    except FileNotFoundError:
        print(f"\n[!] File not found: {path}")
    except OSError as e:
        print(f"\n[!] Could not read file: {e}")
    return dorks_list


def dorks():
    try:
        dork_file = input("\n[+] Path to .txt file with dorks (one per line, # starts a comment): ").strip()
        dorks_list = load_dorks_from_txt(dork_file)
        if not dorks_list:
            print("[!] No dorks loaded (empty file, all comments, or read error). Exiting.")
            sys.exit(1)

        amount = int(input("[+] Enter The Number Of Websites To Display (per dork, per engine): "))
        print ("\n ")

        engines = []
        if engine_choice == "1":
            engines = [("DuckDuckGo", "duckduckgo")]
        elif engine_choice == "2":
            engines = [("Bing", "bing")]
        elif engine_choice == "3":
            engines = [("Google", "google")]
        elif engine_choice == "4":
            engines = [("Brave Search", "brave")]
        elif engine_choice == "5":
            engines = [("Yandex", "yandex")]
        elif engine_choice == "6":
            engines = [("DuckDuckGo", "duckduckgo"), ("Bing", "bing"), ("Google", "google"), ("Brave Search", "brave"), ("Yandex", "yandex")]
        else:
            print("[!] Invalid choice, using DuckDuckGo...")
            engines = [("DuckDuckGo", "duckduckgo")]

        total_dorks = len(dorks_list)
        for di, dork in enumerate(dorks_list, start=1):
            print(f"\n{'='*60}\n[•] Dork {di}/{total_dorks}: {dork}\n{'='*60}")

            counter = 0
            for engine_name, engine_type in engines:
                print(f"\n[•] Searching {engine_name}...\n")

                results = search_engine(engine_type, dork, amount)

                if results:
                    for result in results:
                        counter += 1
                        print(f"[+]  {counter} {result}")

                        if data.lower().startswith("y"):
                            logger(f"[dork {di}/{total_dorks}] {counter} {result}")

                        time.sleep(0.1)
                else:
                    print(f"[!] No results from {engine_name}")

                if len(engines) > 1:
                    time.sleep(2)

            if di < total_dorks:
                time.sleep(1)

    except KeyboardInterrupt:
            print ("\n")
            print ("\033[1;91m[!] User Interruption Detected..!\033[0")
            time.sleep(0.5)
            print ("\n\n\t\033[1;91m[!] I like to See Ya, Hacking \033[0m😃\n\n")
            time.sleep(0.5)
            sys.exit(1)
    except ValueError:
        print("[!] Please enter a valid number!")
        sys.exit(1)

    print ("\n[•] Done... Exiting...")
    print ("\n\t\t\t\t\033[34mDorks Eye\033[0m")
    print ("\t\t\033[1;91m[!] I like to See Ya, Hacking \033[0m😃\n\n")
    sys.exit()


if __name__ == "__main__":
    dorks()
