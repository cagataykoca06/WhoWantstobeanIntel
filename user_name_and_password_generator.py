first_name = "Cagatay"
last_name = "Koca"

def username_generator(first_name, last_name):
  if len(first_name) < 3 and len(last_name) >= 4:
    user = first_name + last_name[0:4]
    return user
  if len(first_name) >= 3 and len(last_name) < 4:
    user = first_name[0:3] + last_name
    return user
  if len(first_name) < 3 and len(last_name) < 4:
    user = first_name + last_name
    return user
  else:
    user = first_name[0:3] + last_name[0:4]
    return user


user_name = username_generator(first_name, last_name)


def password_generator(user_name):
  password = ""
  length = len(user_name)

  for i in range(length):
    prev_index = (i - 1) % length
    password += user_name[prev_index]
    
  password = user_name[-1] + user_name[:-1]
  return password







