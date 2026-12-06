def my_decorator(name):
    def to_upper(name):
        return name.upper()
    def to_lower(name):
        return name.lower()
    def to_capitalize(name):
        return name.capitalize()
    def to_title(name):
        return name.title()
    return to_title

@my_decorator
def greet(name):
    return f'Hello {name}'

print(greet('john doe'))  # Output: Hello John Doe


users = ["alice", "bob", "charlie"]

def login_required(func):

	def wrapper(username):
		if username not in users:
			return f"access denied for {username}"
		return func(username)

	return wrapper

@login_required
def greet_user(username):
	
	return f"Hello welcome {username}"

print(greet_user("alicez"))  # Output: Hello welcome alice



def restriction(func):

      def age_restriction(age):
            if(age < 16):
                  return f"you are restricted to watch this movie at {age}"
            return func(age)
      def health_restriction(condition):
            if(condition != "good" ):
                  return f'at this {condition} health condition you are not allowed'
            return func(condition)
      return health_restriction


@restriction
def watch(age):
    return "Enjoy the movie"


print(watch('sever'))