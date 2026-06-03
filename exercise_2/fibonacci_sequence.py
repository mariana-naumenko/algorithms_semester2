def loop_fibonacci(n):
    series = [0, 1]

    while len(series) < n:
        series.append(series[-1] + series[-2])

    return series

print(loop_fibonacci(5))
