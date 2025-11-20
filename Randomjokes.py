import requests

def get_random_jokes():
    url="https://official-joke-api.appspot.com/random_joke"

    response=requests.get(url)
    if response.status_code==200:
        data=response.json()
        print(data["setup"])
        print(data["punchline"])
    else:
        print("Failed to fetch the data")


def main():
    print("Welcome to the Jokes App")
    while True:
        user_input=input("Press enter to get jokes, else q to quit").strip().lower()

        if user_input=="q":
            print("Goodbye")
            break
        else:
            get_random_jokes()

if__name__=="__main__":
    main()