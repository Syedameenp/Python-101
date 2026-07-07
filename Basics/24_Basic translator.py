def translate (phase):
    translate=""
    for texts in phase:
        if texts in "AEIOUaeiou":
            translate = translate + "g"
        else:
            translate = translate + texts
    return translate

print(translate(input("Enter a phase: ")))