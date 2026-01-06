'''
CSC 4028 - Software Security Testing - Spring 2026
Instructor: Thyago Mota
Student:
Description: Homework 06 - Black-box Testing
'''

import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from app import app, db
import bcrypt
import time
from app.models import User
from sqlalchemy import text

class SignupTest(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.browser = webdriver.Chrome()

    # pre-condition: a user with id='test' does NOT exist
    # post-condition: the user is created
    def testSucessfulSignup(self):
        self.browser.get('http://127.0.0.1:5000')
        self.fail("Test not implemented!")

    # pre-condition: a user with id='test' DOES exist
    # post-condition: the user is NOT created because of the unique constraint on the id
    def testUnsucessfulSignupIdExists(self):
        self.browser.get('http://127.0.0.1:5000')
        self.fail("Test not implemented!")

    # pre-condition: a user withßß id='test' does NOT exist
    # post-condition: the user is NOT created because the passwords do not match
    def testUnsucessfulSignupPasswordsDontMach(self):
        self.browser.get('http://127.0.0.1:5000')
        self.fail("Test not implemented!")

    @classmethod
    def tearDownClass(cls):
        cls.browser.quit()

if __name__ == '__main__':
    unittest.main()