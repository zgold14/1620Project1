import csv
import random

import accounts_logic


accounts_dict = {}
username_password = {}
def read_accounts() -> None:
    """
    enters accounts information into the dictionaries that were already defined
    :return:
    """
    with open('accounts.csv', "r", newline='') as csvfile:
        accounts_reader = csv.DictReader(csvfile)
        for row in accounts_reader:
            accounts_dict[row['account_number']] = row
            username_password[row['username']] = [row['password'], row['account_number']]

def generate_account_number() -> int:
    """
    generates a random account number
    :return: the account number as an integer
    """
    acct_number = random.randint(100001, 999999)
    while acct_number in accounts_dict:
        acct_number = random.randint(100001, 999999)
    return acct_number

def check_username(username:str) -> bool:
    """
    checks whether the username already exists
    :param username: the username to check
    :return: true if the username already exists, false otherwise
    """
    if username in username_password:
        return True
    else:
        return False

def add_account(username:str, password:str, checking:float  =0, savings:float=accounts_logic.SavingAccount.MINIMUM, deposit_count:int=0) -> int:
    """
    adds a new account
    :param username: username entered by the user
    :param password: password entered by the user
    :param checking: the amount in the checking account (starts as 0)
    :param savings: the amount in the savings account (starts as a set minimum)
    :param deposit_count: the number of deposits made to that savings account (defaults to 0)
    :return: returns the account number of the account that was created
    """
    acct_number = generate_account_number()
    accounts_dict[acct_number] = {'account_number': acct_number, 'username': username,
                                  'password': password, 'checking': checking,
                                  'savings': savings, 'deposit_count': deposit_count}
    username_password[username] = [password, acct_number]
    return acct_number

def write_accounts()->None:
    """
    writes the accounts information into the accounts.csv file
    :return:
    """
    fieldnames = ['account_number', 'username', 'password', 'checking', 'savings', 'deposit_count']
    with open('accounts.csv', "w", newline='') as csvfile:
        accounts_writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        accounts_writer.writeheader()
        accounts_writer.writerows(accounts_dict.values())
