# Step 3: Log in to Twitter

# The 'driver' variable was created and is active from Cell 1.
# The 'twitter_login' function was defined in Cell 2.

print("Please enter your Twitter credentials to log in.")
print("Your password will be hidden as you type.")

# Securely get user credentials
twitter_username = input("Enter your Twitter Username: ")
twitter_password = getpass("Enter your Twitter Password: ")
two_fa_code = input("Enter your 2FA/Auth Code (if you have one, otherwise press Enter): ")

# Call the login function
# The 'driver' variable should be in memory from running Cell 1
try:
    if 'driver' in locals() and driver:
        login_successful = twitter_login(driver, twitter_username, twitter_password, two_fa_code)

        if not login_successful:
            print("\nLogin failed. Please check the error message above.")
            print("You may need to re-run this cell with the correct credentials.")
            print("If the error persists, Twitter's login page structure might have changed.")
        else:
            # Keep the username for the next steps
            my_username = twitter_username
            print(f"\nSuccessfully logged in as {my_username}.")
    else:
        print("WebDriver 'driver' not found. Please re-run Cell 1 to initialize it.")

except NameError:
    print("The 'twitter_login' function is not defined. Please re-run Cell 2 to define it.")
except Exception as e:
    print(f"An unexpected error occurred during login: {e}")
    print("Please ensure you have run the previous cells correctly.")