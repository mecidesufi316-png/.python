try:
    langs= ["Python", "C", "Java"]
    for idx, Lang in enumerate(langs):
     print(idx, Lang)

    for idx, Lang in enumerate(langs , start=1):
        print(f"{idx}. {Lang}")

except ValueError:
     print("girilen değer int değil")
