def portal_clock(seconds):

    d = seconds // 86400
    seconds -= d * 86400

    h = seconds // 3600
    seconds -= h * 3600

    m = seconds // 60
    seconds -= m * 60

    s = seconds

    result = (d, h, m, s)
    print(result)

portal_clock(-86401)