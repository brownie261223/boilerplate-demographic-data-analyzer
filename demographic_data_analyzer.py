import pandas as pd


def calculate_demographic_data(print_data=True):
    df = pd.read_csv('adult.data.csv', skipinitialspace=True)
    earns_over_50k = df['salary'].eq('>50K')

    race_count = df['race'].value_counts()
    average_age_men = round(df.loc[df['sex'].eq('Male'), 'age'].mean(), 1)
    percentage_bachelors = round(df['education'].eq('Bachelors').mean() * 100, 1)

    # La media de una serie de booleanos da la proporción de valores verdaderos.
    higher_education = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    lower_education = ~higher_education
    higher_education_rich = round(earns_over_50k[higher_education].mean() * 100, 1)
    lower_education_rich = round(earns_over_50k[lower_education].mean() * 100, 1)

    min_work_hours = df['hours-per-week'].min()
    works_minimum = df['hours-per-week'].eq(min_work_hours)
    num_min_workers = works_minimum.sum()
    rich_percentage = round(earns_over_50k[works_minimum].sum() * 100 / num_min_workers, 1)

    # Comparamos las proporciones de cada país antes de redondear.
    country = df['native-country'].replace('?', pd.NA)
    rates_by_country = earns_over_50k.groupby(country).mean() * 100
    highest_earning_country = rates_by_country.idxmax()
    highest_earning_country_percentage = round(rates_by_country[highest_earning_country], 1)

    in_india = country.eq('India')
    top_IN_occupation = df.loc[in_india & earns_over_50k, 'occupation'].mode().iloc[0]

    # DO NOT MODIFY BELOW THIS LINE

    if print_data:
        print("Number of each race:\n", race_count) 
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
        highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
