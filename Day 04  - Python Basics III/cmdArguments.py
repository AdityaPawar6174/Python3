# command line argurments

import argparse


def hello(name, lang):
    if lang == "english":
        return f"Hello!, {name}"
    elif lang == "spanish":
        return f"Hola!, {name}"
    elif lang == "french":
        return f"Bonjour!, {name}"
    elif lang == "hindi":
        return f"Namaste!, {name}"
    else:
        return f"Hello!, {name}"


parser = argparse.ArgumentParser(description="Provides a personal greeting")

parser.add_argument(
    "-n",
    "--name",
    metavar="name",
    required=True,
    help="the name of the persont to greet",
)

parser.add_argument(
    "-l",
    "--lang",
    metavar="language",
    required=True,
    choices=["english", "spanish", "french", "hindi"],
    help="the language of the greeting",
)

args = parser.parse_args()


msg = hello(args.name, args.lang)
print(msg)
