import argparse

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--id", help="Identification number")
    parser.add_argument("--name", help="Enter your name")
    parser.add_argument("--email", help="Enter email")

    args = parser.parse_args()

    num_id = args.id[9:]
    gmail = args.email.split("@")

    print(args.name)
    if  int(num_id)> 2000:
        gendar = "Male"
    else:
        gendar="Female"
    print(f"You're a {gendar}")

    if "wethinkcode.com" in args.email:
        print("Hi WeThinkCoder")    

















