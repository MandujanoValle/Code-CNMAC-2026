from datetime import datetime, timedelta


def months(year, month, day, T):

    time_f_data = datetime(year, month, day)

    time_i = time_f_data - timedelta(days=T - 1)

    end_data = time_f_data + timedelta(days=7)

    time = []
    current = time_i

    while current <= end_data:
        time.append(current)
        current += timedelta(days=1)

    time_data = time[:T]

    return time, time_data, time_f_data
