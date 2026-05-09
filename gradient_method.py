import numpy as np


def gradient_method(ak, rk, method, N):
    T = len(N)
    t = np.arange(1, T + 1)

    a1 = ak
    r1 = rk
    x1 = np.array([a1, r1])

    k = 1

    NIk = np.exp(ak + (np.log(N[0]) - ak) * np.exp(-rk * (t - 1)))
    NFk = np.exp(ak + (np.log(N[-1]) - ak) * np.exp(-rk * (t - T)))

    Nk = 0.5 * (NIk + NFk)

    R2k = 1 - np.sum((N - Nk) ** 2) / np.sum((N - np.mean(N)) ** 2)

    R2 = R2k
    r = rk
    a = ak

    count = 0
    xk = np.array([ak, rk])

#    print(k, R2, ak, rk)

    while R2 <= R2k or count < 100000:

        k += 1

        dIak = Nk * (1 - np.exp(-rk * (t - 1)))
        dFak = Nk * (1 - np.exp(-rk * (t - T)))
        dak = 0.5 * (dIak + dFak)

        dIrk = -Nk * (np.log(Nk) - ak) * (t - 1)
        dFrk = -Nk * (np.log(Nk) - ak) * (t - T)
        drk = 0.5 * (dIrk + dFrk)

        dFk = np.column_stack((dak, drk))

        sumk = dFk.T @ (N - Nk)

        if method == 'CL':
            wk = 1
            alk = 0

        elif method == 'ML':
            wk = 1
            alk = 1 / k

        elif method == 'SD':
            wk = np.sum(sumk ** 2) / (T * np.sum((dFk @ sumk) ** 2))
            alk = 0

        elif method == 'ME':
            wk = np.sum((N - Nk) ** 2) / (T * np.sum(sumk ** 2))
            alk = 0

        xk = xk + wk * sumk + alk * (x1 - xk)

        ak = xk[0]
        rk = xk[1]

        NIk = np.exp(ak + (np.log(N[0]) - ak) * np.exp(-rk * (t - 1)))
        NFk = np.exp(ak + (np.log(N[-1]) - ak) * np.exp(-rk * (t - T)))

        Nk = 0.5 * (NIk + NFk)

        R2k = 1 - np.sum((N - Nk) ** 2) / np.sum((N - np.mean(N)) ** 2)

        if R2 < R2k:
            a = ak
            r = rk
            R2 = R2k
            count = 0

        count += 1

#        print(k, R2, ak, rk)

    return a, r, R2
