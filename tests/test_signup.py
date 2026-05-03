'''
CSC 4028 - Software Security Testing - Spring 2026
Instructor: Thyago Mota
Student:
Description: Homework 06 - Black-box Testing
'''

import threading
import unittest

import bcrypt
from app import app, db
from app.models import User
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from werkzeug.serving import make_server


class SignupTest(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.server = make_server("127.0.0.1", 5000, app)
        cls.server_thread = threading.Thread(target=cls.server.serve_forever)
        cls.server_thread.daemon = True
        cls.server_thread.start()

        options = webdriver.ChromeOptions()
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        cls.browser = webdriver.Chrome(options=options)
        cls.wait = WebDriverWait(cls.browser, 10)

    @classmethod
    def tearDownClass(cls):
        cls.browser.quit()
        cls.server.shutdown()
        cls.server_thread.join(timeout=3)

    def _delete_test_user(self):
        with app.app_context():
            db.session.query(User).filter(User.id == "test").delete()
            db.session.commit()

    def _create_test_user(self):
        with app.app_context():
            passwd = bcrypt.hashpw("password123".encode("utf-8"), bcrypt.gensalt())
            db.session.add(
                User(
                    id="test",
                    name="Existing User",
                    about="already in database",
                    passwd=passwd,
                )
            )
            db.session.commit()

    def _count_test_users(self):
        with app.app_context():
            return db.session.query(User).filter(User.id == "test").count()

    def _open_signup_form(self):
        self.browser.get("http://127.0.0.1:5000")
        self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Sign Up']"))).click()
        self.wait.until(EC.presence_of_element_located((By.NAME, "id")))

    def _fill_signup_form(self, user_id, name, about, passwd, passwd_confirm):
        self.browser.find_element(By.NAME, "id").clear()
        self.browser.find_element(By.NAME, "id").send_keys(user_id)
        self.browser.find_element(By.NAME, "name").clear()
        self.browser.find_element(By.NAME, "name").send_keys(name)
        self.browser.find_element(By.NAME, "about").clear()
        self.browser.find_element(By.NAME, "about").send_keys(about)
        self.browser.find_element(By.NAME, "passwd").clear()
        self.browser.find_element(By.NAME, "passwd").send_keys(passwd)
        self.browser.find_element(By.NAME, "passwd_confirm").clear()
        self.browser.find_element(By.NAME, "passwd_confirm").send_keys(passwd_confirm)
        self.browser.find_element(By.NAME, "submit").click()

    # pre-condition: a user with id='test' does NOT exist
    # post-condition: the user is created
    def testSucessfulSignup(self):
        self._delete_test_user()
        self.assertEqual(self._count_test_users(), 0)

        self._open_signup_form()
        self._fill_signup_form("test", "Test User", "about test user", "password123", "password123")

        self.wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Welcome')]")))
        self.assertEqual(self._count_test_users(), 1)

    # pre-condition: a user with id='test' DOES exist
    # post-condition: the user is NOT created because of the unique constraint on the id
    def testUnsucessfulSignupIdExists(self):
        self._delete_test_user()
        self._create_test_user()
        self.assertEqual(self._count_test_users(), 1)

        self._open_signup_form()
        self._fill_signup_form("test", "Duplicate User", "duplicate id", "password123", "password123")

        self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//*[contains(text(), 'Problem signing up the user')]")
            )
        )
        self.assertEqual(self._count_test_users(), 1)

    # pre-condition: a user with id='test' does NOT exist
    # post-condition: the user is NOT created because the passwords do not match
    def testUnsucessfulSignupPasswordsDontMach(self):
        self._delete_test_user()
        self.assertEqual(self._count_test_users(), 0)

        self._open_signup_form()
        self._fill_signup_form("test", "Mismatch User", "password mismatch", "password123", "wrong-password")

        self.wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Passwords do not match')]")))
        self.assertEqual(self._count_test_users(), 0)


if __name__ == '__main__':
    unittest.main()
