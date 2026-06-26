def calculate_love_score(name_one, name_two):
    count_t = count_r = count_u = count_e = count_l = count_o = count_v = count_2e = 0
    name_one = name_one.upper()
    name_two = name_two.upper()

    for i in name_one:

        if i == "T":

            count_t = count_t + 1
        elif i == "R":
            count_r = count_r + 1
        elif i == "U":
            count_u = count_u + 1

        elif i == "L":
            count_l = count_l + 1
        elif i == "O":
            count_o = count_o + 1
        elif i == "V":
            count_v = count_v + 1

        if i == "E":
            count_e = count_e + 1
            count_2e = count_2e + 1

    for j in name_two:
        if j == "T":

            count_t = count_t + 1
        elif j == "R":
            count_r = count_r + 1
        elif j == "U":
            count_u = count_u + 1

        elif j == "L":
            count_l = count_l + 1
        elif j == "O":
            count_o = count_o + 1
        elif j == "V":
            count_v = count_v + 1

        if j == "E":
            count_e = count_e + 1
            count_2e = count_2e + 1

    total_one = count_t + count_r + count_u + count_e

    total_two = count_l + count_o + count_v + count_2e

    print(f"{total_one}{total_two}")


calculate_love_score("Kanye West", "Kim Kardashian")
