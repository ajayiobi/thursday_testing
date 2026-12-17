# Write a function called check_usernames that takes a list of usernames and returns True if they are all valid, or False if any are not.

# A valid username:

#     is at least 5 characters long
#     may only contain lowercase letters, numbers and underscores
#     is no longer than 20 characters

# Example

# check_usernames(['dave_92', 'sam1'])
#   --> False
# check_usernames(['dave_92', 'samantha1'])
#   --> True

def check_username(username):
    if any(username == username.isdigit() for i in username): 
        # 5 <= len(username) <= 20 and 
        return True
    else:
        return False

def test_check_username():
    assert check_username('dave_92') == True
    assert check_username('sam1') == False
    assert check_username('samantha1') == True