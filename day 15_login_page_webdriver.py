from selenium import webdriver
from selenium.webdriver.common.by import By


class Loginpage:
    def __init__(self):
        self.driver = webdriver.Chrome()
        self.url = "https://rahulshettyacademy.com/angularpractice/"

        self.locator = {
            "name": "//input[@name='name']",
            "email": "//input[@name='email']",
            "password": "//input[@type='password']",
            "checkbox": "//input[@type='checkbox']",
            "status": "//input[@value='option1']"
        }

    def login(self, name, email, password):
        try:
            self.driver.get(self.url)
            self.driver.maximize_window()
            self.driver.implicitly_wait(10)

            print("Enter the name")
            self.driver.find_element(By.XPATH, self.locator['name']).send_keys(name)

            print("Enter the email id")
            self.driver.find_element(By.XPATH, self.locator['email']).send_keys(email)

            print("Enter the password")
            self.driver.find_element(By.XPATH, self.locator['password']).send_keys(password)

            print("Click the checkbox")
            self.driver.find_element(By.XPATH, self.locator['checkbox']).click()

            print("Select the Status")
            self.driver.find_element(By.XPATH, self.locator['status']).click()

        except Exception as E:
            print(f"Error :{E}")



        finally:
            self.driver.quit()
            print("Print Successfully")


a = Loginpage()
a.login("karthi", "karthik", "123")
