import os
import subprocess
import sys
import tempfile
from colorama import Fore, Style, init as colorama_init
from halo import Halo
import requests

colorama_init(autoreset=True)

spinner = Halo(text='Querying GPT-3', spinner='dots')


def print_prompt(prompt: str):
    """Uses highlighting from your native cat; I use bat, a cat alternative"""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.sh', delete=False) as f:
        f.write(prompt)
        temp_path = f.name
    try:
        subprocess.run(['bat', temp_path])
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)


def run_bash_file_from_string(s: str):
    """Runs a bash script from a string"""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.sh', delete=False) as f:
        f.write(s)
        temp_path = f.name
    try:
        subprocess.run(['bash', temp_path])
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

@Halo(text='Querying GPT-3', spinner='dots')
def model_query(prompt: str) -> str:
    data = {
        "input": prompt
    }
    headers = {"Authorization": "Basic clb76yfe1056trk1al1zq2h0w"}
    response = requests.post(
        "https://dashboard.scale.com/spellbook/api/app/8r493dlh",
        json=data,
        headers=headers
    )
    print(response.status_code)
    return response.json()['text']


def process():
    prompt = ' '.join(sys.argv[1:])
    result = model_query(prompt)
    print_prompt(result)
    response = input(Fore.RED + '>> Do you want to run this program? [Y/n] ' + Style.RESET_ALL)
    if response == '' or response.lower() == 'y':
        print(Fore.LIGHTBLACK_EX + '\nRunning...\n')
        run_bash_file_from_string(result)
    else:
        print(Fore.LIGHTBLACK_EX + 'Aborted.')


def main():
    process()


if __name__ == '__main__':
    process()
