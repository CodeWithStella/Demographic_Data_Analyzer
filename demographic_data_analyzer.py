import pandas as pd

def calculate_demographic_data(print_data=True):
    # Define column names
    column_names = [
        "age", "workclass", "fnlwgt", "education", "education-num",
        "marital-status", "occupation", "relationship", "race", "sex",
        "capital-gain", "capital-loss", "hours-per-week", "native-country", "salary"
    ]

    # Read data
    df = pd.read_csv("adult.data.csv", names=column_names, skipinitialspace=True)

    # 1. How many people of each race are represented?
    race_count = df['race'].value_counts()

    # 2. Average age of men
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # 3. Percentage with Bachelor's degree
    percentage_bachelors = round((df['education'].value_counts(normalize=True)['Bachelors']) * 100, 1)

    # 4. People with and without advanced education
    higher_education = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    lower_education = ~higher_education

    # 5. Percentage with salary >50K
    higher_education_rich = round((df[higher_education]['salary'] == '>50K').mean() * 100, 1)
    lower_education_rich = round((df[lower_education]['salary'] == '>50K').mean() * 100, 1)

    # 6. Minimum number of hours a person works per week
    min_work_hours = df['hours-per-week'].min()

    # 7. Percentage of rich among those who work fewest hours
    num_min_workers = df[df['hours-per-week'] == min_work_hours]
    rich_percentage = round(
        (num_min_workers[num_min_workers['salary'] == '>50K'].shape[0] / num_min_workers.shape[0]) * 100, 1
    )

    # 8. Country with highest percentage of people that earn >50K
    country_salary = df.groupby('native-country')['salary'].value_counts(normalize=True).unstack()
    country_salary = country_salary.fillna(0)
    country_salary_percent = country_salary['>50K'] * 100
    highest_earning_country = country_salary_percent.idxmax()
    highest_earning_country_percentage = round(country_salary_percent.max(), 1)

    # 9. Most popular occupation for those who earn >50K in India
    top_IN_occupation = (
        df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]['occupation']
        .mode()[0]
    )

    if print_data:
        print("1️⃣ Number of each race:\n", race_count)
        print("2️⃣ Average age of men:", average_age_men)
        print(f"3️⃣ Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"4️⃣ Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"5️⃣ Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"6️⃣ Min work time: {min_work_hours} hours/week")
        print(f"7️⃣ Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print(f"8️⃣ Country with highest percentage of rich: {highest_earning_country}")
        print(f"   Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print(f"9️⃣ Top occupations in India for >50K earners: {top_IN_occupation}")

    # Return results for testing
    return {
        "race_count": race_count,
        "average_age_men": average_age_men,
        "percentage_bachelors": percentage_bachelors,
        "higher_education_rich": higher_education_rich,
        "lower_education_rich": lower_education_rich,
        "min_work_hours": min_work_hours,
        "rich_percentage": rich_percentage,
        "highest_earning_country": highest_earning_country,
        "highest_earning_country_percentage": highest_earning_country_percentage,
        "top_IN_occupation": top_IN_occupation,
    }
