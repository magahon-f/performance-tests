from termcolor import colored

print(colored("Привет из контейнера!", "green"))

#docker build -t my-fastapi-app .
#docker run -p 8000:8000 my-fastapi-app