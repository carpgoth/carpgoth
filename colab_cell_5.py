# Step 5: Identify Non-Followers and Prepare for Unfollowing

try:
    if 'following_list' in locals() and 'followers_list' in locals():
        # Use set operations for efficiency
        following_set = set(following_list)
        followers_set = set(followers_list)

        non_followers = list(following_set - followers_set)

        if not non_followers:
            print("\nCongratulations! Everyone you follow also follows you back.")
            # We can skip the rest of the steps if there's nothing to do
            users_to_unfollow = []
        else:
            print(f"\nFound {len(non_followers)} users who do not follow you back.")

            # Display the list using a Pandas DataFrame for better readability
            non_followers_df = pd.DataFrame(non_followers, columns=["Username"])
            print("--- Users who don't follow you back ---")
            # Display the full list without truncation
            with pd.option_context('display.max_rows', None, 'display.max_columns', None):
                print(non_followers_df)

            # --- Interactive Selection ---
            print("\n--- User Selection for Unfollowing ---")
            print("From the list above, enter the usernames you want to unfollow.")
            print("You can copy-paste multiple usernames separated by commas (e.g., user1,user2,user3).")
            print("To unfollow EVERYONE on this list, type 'ALL' (use with caution!).")
            print("To cancel and not unfollow anyone, simply press Enter.")

            user_input = input("\nUsernames to unfollow: ")

            users_to_unfollow = []
            if user_input.strip().upper() == 'ALL':
                users_to_unfollow = non_followers
                print(f"\nSelection: ALL {len(users_to_unfollow)} non-followers.")
            elif user_input.strip():
                selected_users = [u.strip() for u in user_input.split(',')]
                # Validate that the selected users are actually in the non_followers list
                users_to_unfollow = [u for u in selected_users if u in non_followers]
                invalid_users = [u for u in selected_users if u not in non_followers]
                if invalid_users:
                    print(f"\nThe following usernames were invalid or not in the list and will be ignored: {', '.join(invalid_users)}")

            if not users_to_unfollow:
                print("\nNo valid users selected to unfollow. The process will stop here.")
            else:
                print(f"\nYou have selected {len(users_to_unfollow)} user(s) to unfollow:")
                print(", ".join(users_to_unfollow))

    else:
        print("The 'following_list' or 'followers_list' was not found.")
        print("Please make sure you have run Cell 4 successfully.")

except NameError:
    print("One of the required lists ('following_list', 'followers_list') is not defined. Please re-run the previous cells.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")