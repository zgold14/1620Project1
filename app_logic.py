from PyQt6.QtWidgets import *

from accounts_logic import Account, SavingAccount
from gui import *
import accounts


class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.app_widget.setCurrentIndex(0)
        self.checking_account = None
        self.savings_account = None

        self.si_navigation_button.clicked.connect(lambda: self.app_widget.setCurrentWidget(self.sign_in_page))
        self.su_navigation_button.clicked.connect(lambda: self.app_widget.setCurrentWidget(self.sign_up_page))
        self.su_button.clicked.connect(lambda: self.sign_up_function())
        self.si_button.clicked.connect(lambda: self.login_function())
        for btn in (self.su_back_button, self.back_button_2, self.logout_button, self.logout_button_2):
            btn.clicked.connect(lambda: (self.app_widget.setCurrentIndex(0), self.clear_inputs()))
        self.close_button.clicked.connect(lambda: self.su_successful_popup.hide())
        self.deposit_button.clicked.connect(lambda: self.checking_deposit())
        self.withdraw_button.clicked.connect(lambda: self.checking_withdraw())
        self.withdraw_button_savings.clicked.connect(lambda: self.s_withdraw())
        self.deposit_button_savings.clicked.connect(lambda: self.s_deposit())
        self.su_successful_popup_2.hide()
        self.checking_deposit_button.clicked.connect(lambda: self.accounts_popup_display("checking deposit"))
        self.checking_withdraw_button.clicked.connect(lambda: self.accounts_popup_display("checking withdraw"))
        self.savings_deposit_button.clicked.connect(lambda: self.accounts_popup_display("savings deposit"))
        self.savings_withdraw_button.clicked.connect(lambda: self.accounts_popup_display("savings withdraw"))

    def clear_inputs(self) -> None:
        self.si_username_input.setText("")
        self.si_password_input.setText("")
        self.si_acct_num_input.setText("")
        self.su_username_input.setText("")
        self.su_password_input.setText("")

    def check_user_input(self, user_input:str, input_type:str="")->str |int:
        """
        a function that checks that the user input is valid
        :param user_input: the input from the user
        :param input_type: a type specified by the program, it checks if the value should be a number
        :return: the user input, cleaned up
        """
        user_input = user_input.strip()
        if user_input == "":
            raise ValueError
        if input_type == "number":
            user_input = int(user_input)
        return user_input

    def check_username(self, username:str)->bool:
        """
        a function that checks if username is already taken
        :param username: the username input by the user
        :return: a boolean indicating if the username is available
        """
        if accounts.check_username(username):
            self.su_popup_message.setText('Username already exists')
            return False
        return True

    def enter_accounts(self, account_num:str)->None:
        """
        a function that sets up the accounts with the account number and details
        :param account_num: the account number to set up the accounts
        """
        self.checking_account = Account(account_num, float(accounts.accounts_dict[account_num]["checking"]))
        self.savings_account = SavingAccount(account_num, float(accounts.accounts_dict[account_num]["savings"]), int(accounts.accounts_dict[account_num]["deposit_count"]))
        self.app_widget.setCurrentIndex(3)
        self.accounts_tabs.setCurrentIndex(0)
        self.checking_acct_balance.display(f'{self.checking_account.get_balance():,.2f}')
        self.savings_acct_balance.display(f'{self.savings_account.get_balance():,.2f}')

        self.clear_inputs()


    def sign_up_function(self)->None:
        """
        a function that signs up a new account
        """
        try:
            username = self.check_user_input(self.su_username_input.text())
            password = self.check_user_input(self.su_password_input.text())

            if self.check_username(username):
                account_num = accounts.add_account(username, password)
                self.enter_accounts(account_num)
                self.accounts_popup_display("entry")

        except ValueError:
            self.su_popup_message.setText("Please enter a username and password")

    def login_function(self)->None:
        """
        a function to log in to an existing account
        """
        self.si_popup_message.setText("")
        try:
            username = self.check_user_input(self.si_username_input.text())
            password = self.check_user_input(self.si_password_input.text())

            if username in accounts.username_password:
                if accounts.username_password[username][0] == password:
                    self.enter_accounts(accounts.username_password[username][1])
                    self.app_widget.setCurrentIndex(3)
                else:
                    self.si_popup_message.setText("Incorrect Password")
            else: self.si_popup_message.setText("Incorrect Username")

        except ValueError:
            try:
                account_num = self.check_user_input(self.si_acct_num_input.text())
                if account_num in accounts.accounts_dict:
                    self.app_widget.setCurrentIndex(3)
                    self.enter_accounts(account_num)
                else: self.si_popup_message.setText("Incorrect Account Number")
            except ValueError:
                self.si_popup_message.setText("Please enter your account number or enter your username and password")
        self.su_successful_popup.hide()

    def accounts_popup_display(self, popup_type:str)->None:
        """
        a function that displays the popup
        :param popup_type: which type of popup to display
        :return: None
        """
        self.checking_amount_input.setValue(0)
        self.savings_input_amount.setValue(0)
        for btn in (self.close_button, self.deposit_button, self.withdraw_button,
                    self.deposit_button_savings, self.withdraw_button_savings):
            btn.hide()
        match popup_type:
            case "entry":
                self.su_successful_popup.show()
                self.checking_popup_label.setText(f'Your Account Number is: {self.checking_account.get_name()}')
                self.checking_amount_input.hide()
                self.close_button.show()
            case "checking deposit":
                self.su_successful_popup.show()
                self.checking_popup_label.setText(f'Please enter the amount you would like to deposit')
                self.checking_amount_input.show()
                self.deposit_button.show()
            case "checking withdraw":
                self.su_successful_popup.show()
                self.checking_popup_label.setText(f'Please enter the amount you would like to withdraw')
                self.checking_amount_input.show()
                self.withdraw_button.show()
            case "savings deposit":
                self.su_successful_popup_2.show()
                self.savings_popup_label.setText("Please enter the amount you would like to deposit")
                self.savings_input_amount.show()
                self.deposit_button_savings.show()
            case "savings withdraw":
                self.su_successful_popup_2.show()
                self.savings_popup_label.setText("Please enter the amount you would like to withdraw")
                self.savings_input_amount.show()
                self.withdraw_button_savings.show()

    def checking_deposit(self)->None:
        """
        a function to deposit in the checking account
        """
        self.su_successful_popup.hide()
        self.checking_account.deposit(self.checking_amount_input.value())
        accounts.accounts_dict[self.checking_account.get_name()]['checking'] = self.checking_account.get_balance()
        self.checking_acct_balance.display(f'{self.checking_account.get_balance():,.2f}')

    def checking_withdraw(self)->None:
        """
        A function to withdraw from the checking account
        """
        self.su_successful_popup.hide()
        self.checking_account.withdraw(self.checking_amount_input.value())
        accounts.accounts_dict[self.checking_account.get_name()]['checking'] = self.checking_account.get_balance()
        self.checking_acct_balance.display(f'{self.checking_account.get_balance():,.2f}')

    def s_deposit(self)->None:
        """
        a function to deposit in the savings account
        """
        self.su_successful_popup_2.hide()
        self.savings_account.savings_deposit(self.savings_input_amount.value())
        accounts.accounts_dict[self.savings_account.get_name()]['savings'] = self.savings_account.get_balance()
        accounts.accounts_dict[self.savings_account.get_name()]['deposit_count'] = self.savings_account.get_deposit_count()
        self.savings_acct_balance.display(f'{self.savings_account.get_balance():,.2f}')

    def s_withdraw(self)->None:
        """
        a function to withdraw from the savings account
        """
        self.su_successful_popup_2.hide()
        self.savings_account.savings_withdraw(self.savings_input_amount.value())
        accounts.accounts_dict[self.savings_account.get_name()]['savings'] = self.savings_account.get_balance()
        self.savings_acct_balance.display(f'{self.savings_account.get_balance():,.2f}')