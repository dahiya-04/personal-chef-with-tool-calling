
from chef_hug import run_chef

def main():

    print("Welcome to your personal chef")
    ingredients = input("Enter your ingredient you have :")

    print('THINKING..............')
    result = run_chef(ingredients)
    print(result)

if __name__ == "__main__":
    main()
