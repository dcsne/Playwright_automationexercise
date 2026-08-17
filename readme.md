# Using Playwright and pytest to test a webshop
[![Playwright Tests](https://github.com/dcsne/Playwright_automationexercise/actions/workflows/run_tests.yml/badge.svg)](https://github.com/dcsne/Playwright_automationexercise/actions/workflows/run_tests.yml)

## Introduction
The goal of this project is to learn more about Playwright and how to integrate Playwright, API testing, and pytest in a complete test suite.

I created the test suite for the website https://automationexercise.com/. This is a fake webshop built for this purpose. It fits my goal because you can also use the APIs. The downside is, of course, that it misses important and difficult-to-test functionality: proper authentication and the payment system.

## Summary
* Robust and easy to maintain automated test suite
* Runs in GitHub Actions
* Strong focus on API testing and preparing the UI test with API calls
* Use Playwright only for the object under test (when possible)
* Using Page Object Models (POMs) to separate the logic from the tests
* Using fixtures to reuse logic
* Create test data when needed and remove data after test

## Status
This is the basic structure of the test suite. It tests the create and delete user flow via the UI and API. It is integrated with GitHub Actions. The tests run automatically after every code push. It is also scheduled twice a week.

I will keep expanding and improving the test suite.

## Project Structure
```
.
├── api
│ └── account.py
├── helper.py
├── main.py
├── page
│ ├── init.py
│ ├── account_created.py
│ ├── delete_account.py
│ ├── home.py
│ ├── login.py
│ └── signup.py
├── pytest.ini
├── readme.md
├── requirements.txt
└── tests
├── init.py
├── api
│ └── test_account.py
├── conftest.py
├── data
│ └── customers.py
└── ui
├── conftest.py
├── test_TS001_register_user.py
└── test_TS002_login_user_correct.py
```

## How to run
```
pip install -r requirements.txt
playwright install --with-deps
pytest
```

## Design decisions
My first priority is robustness (see also Stability of the GitHub-actions run). I want a stable test suite. The most stable UI test is a small UI test, so I use API calls as much as possible. For test coverage (e.g. happy flow via UI, edge cases via API) but also to prepare and tear down tests. To illustrate: we need a UI test to create a user. However, for all the other tests that need a new user, we don't rely on this fixture but create the user with the createUser API.

The second priority is maintainability. I use the Page Object Model (POM) structure to keep the navigation logic and assertion logic on one page. A change on a webpage will only affect one POM. I also added type notations to make clear what objects are passed. Especially helpful with the many POM objects.

The third priority is clear test results. Before I turn a flow into a reusable fixture, I write a dedicated test for that flow itself. `test_login_page` explicitly tests the login step before `sign_up_page_fix` relies on that same logic as setup for later tests. This way, if shared logic breaks, there's always one test that points directly at the real cause, even if other tests depending on it as a fixture fail too.

## AI Usage
All the code of the tests is written by me. I used AI (Claude Sonnet 5) as a 'mentor' and for code reviews. I used this approach because my main goal was to get more experience with Playwright. In a commercial setting I would rely more on AI for code generation. However, I believe that I need a solid understanding of the project before delegating parts of it to AI.

## Further improvements
* Extend the number of test cases
* Move the test data to dataclasses
* Add an env file with all the environment data
* Add reporting to the CI/CD pipeline
* Run the regression set on every pull request
* --add screenshots at failing-- (DONE)

## Difficulties 
* The correct import of the modules throughout the project
* Preventing circular imports with the POM model
* Achieving stable runs in CI (see below)

### Stability of the GitHub Actions run
One of the main goals is robustness. The script is designed with that in mind. Unfortunately, that doesn't translate automatically into stable runs via GitHub Actions. The main reason is that automationexercise.com is an external website and I have no control over how it runs. It is, however, a good learning opportunity to make the script more stable.

The script itself ran OK locally every time. I know - not the response testers want to hear, but it shows that the underlying logic is correct, and points to environment/timing differences in CI rather than a logic bug.

**Cloudflare bot-prevention (IN PROGRESS)**
Caused the API tests to fail intermittently. Triggered by multiple calls to the same API in quick succession, e.g. two delete calls back to back. Tackled three ways:
- Add a short delay before a retry
- Retry once more with a longer pause
- If it still fails, ignore the error (it's part of cleanup, not code under test)

**Elements asserted before fully loaded (IN PROGRESS)**
During UI tests, elements were sometimes asserted before they'd fully loaded. Being addressed by building tests more defensively, with an explicit `wait_for(state='visible')` on the element before asserting.

**Overlay ad banner (FIXED)**
An ad banner sometimes appeared after clicking a link, intercepting the click and causing the following assertion to fail since navigation never happened. The page could contain multiple ad iframes. Fixed by building a method to identify all matching iframes, check which one is actually visible, and click its close button.

**External issues (WON'T FIX)**
Some failures are because of issues with the external site. This is outsite my control. 

## Quirks of https://automationexercise.com/
It is a mock website, but I could not ignore these issues
* No check on valid e-mail via API (empty string and no @ is accepted)
* Date of birth stored as three separate values. Easy for the selection menu, but an unusual way to store a datetime.