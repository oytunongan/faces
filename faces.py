def convert(face):
    if ":)" in face:
        face = face.replace(":)", "🙂")

    if ":(" in face:
        face = face.replace(":(", "🙁")

    return face

def main():
    text = input()
    print(convert(text))

main()
