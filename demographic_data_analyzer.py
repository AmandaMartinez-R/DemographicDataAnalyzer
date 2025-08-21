import pandas as pd

def calculate_demographic_data(print_data=True):
    df = pd.read_csv('adult.data.csv', skipinitialspace=True)

    # normaliza as strings 
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].str.strip()

    # quantas pessoas de cada raça 
    race_count = df['race'].value_counts()

    # idade média dos homens 
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # porcentagem de pessoas que têm diploma Bachelors
    percentage_bachelors = round((df['education'] == 'Bachelors').mean() * 100, 1)

    # educação avançada
    higher_education_mask = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    # % com educação avançada que ganham >50K
    higher_education_rich = round((df[higher_education_mask]['salary'] == '>50K').mean() * 100, 1)
    # % sem educação avançada que ganham >50K
    lower_education_rich = round((df[~higher_education_mask]['salary'] == '>50K').mean() * 100, 1)

    # número mínimo de horas por semana inteiros
    min_work_hours = int(df['hours-per-week'].min())

    # % das pessoas que trabalham o mínimo e ganham >50K
    min_workers = df[df['hours-per-week'] == min_work_hours]
    if len(min_workers) > 0:
        rich_percentage = round((min_workers['salary'] == '>50K').mean() * 100, 1)
    else:
        # caso improvável no ds padrão, garante valor numérico
        rich_percentage = 0.0

    # país com maior % de pessoas que ganham >50K e essa porcentagem
    country_counts = df['native-country'].value_counts()
    rich_country_counts = df[df['salary'] == '>50K']['native-country'].value_counts()
    country_rich_percent = (rich_country_counts / country_counts * 100).fillna(0)
    highest_earning_country = country_rich_percent.idxmax()
    highest_earning_country_percentage = round(country_rich_percent.max(), 1)

    # ocupação mais popular entre os que ganham >50K na Índia
    india_rich = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    if not india_rich.empty:
        top_IN_occupation = india_rich['occupation'].value_counts().idxmax()
    else:
        top_IN_occupation = None

    # imprimi resultados para visualização (aqui é um plus hehe)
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

    # retorna o dicionário com as variáveis pedidas
    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage': highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }