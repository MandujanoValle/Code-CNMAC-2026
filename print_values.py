def print_values(K, r, R2, data_tip, R0_14, R0_28,
                 Nk, method, cases_deaths):

    if method == 'SD':
        print(f'\n\t\t SD Method : {cases_deaths}\n')

    elif method == 'ME':
        print(f'\n\t\t ME Method : {cases_deaths}\n')

    print(f'Maximum value of model K: {round(K)}\n')

    print(f'Growth rate of model r: {r:.4f}\n')

    print(f'Regression coefficient R²: {R2:.3f}\n')

    print(f'Inflection point t_i_p: {data_tip}\n')

    print(f'Basic reproduction number R0 with 14 days: {R0_14:.1f}\n')

    print(f'Basic reproduction number R0 with 28 days: {R0_28:.1f}\n')
