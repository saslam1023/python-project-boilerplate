import os
from dotenv import load_dotenv

load_dotenv()

def main():
    print("🚀 Python app is running!")
    name = os.getenv("APP_NAME", "DefaultApp")
    print(f"App name: {name}")

if __name__ == "__main__":
    main()
