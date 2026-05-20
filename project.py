import pandas as pd
from scipy.stats import chi2_contingency, kruskal
    
from scipy import stats 

df = pd.read_excel('Data.xlsx')

mappings = {
    'Gender': {
        1: 'Male',
        2: 'Female'
    },
    'Major': {
        1: 'Statistics',
        2: 'Economics',
        3: 'Political Science'
    },
    'abs_difficulty': {
        0: 'No',
        1: 'Yes'
    },
    'major_needs_attendance': {
        1: 'Yes',
        2: 'No',
        3: 'Maybe'
    },
    'attend-imp-grade': {
        1: 'Yes',
        2: 'No',
        3: 'Only some subjects'
    },
    'failed_low_attend_course': {
        1: 'Yes',
        2: 'No',
        3: 'Never failed'
    },
    'working_student': {
        1: 'Full time',
        2: 'Part time',
        3: 'No work'
    },
    'lecture_timing_suitable': {
        1: 'Yes',
        2: 'Maybe',
        3: 'No'
    },
    'mandatory_attend_effect': {
        1: 'Yes',
        2: 'Limited',
        3: 'No difference',
        4: 'No'
    },
}

for col, mapping in mappings.items():
    df[col] = df[col].map(mapping)


ordered_mappings = {
    'Year': {
        'values': {
            1: 'First Year',
            2: 'Second Year',
            3: 'Third Year',
            4: 'Fourth Year'
        },
        'order': ['First Year', 'Second Year', 'Third Year', 'Fourth Year']
    },
    'Time': {
        'values': {
            1: 'Less than 15 min',
            2: '15 to less than 30 min',
            3: '30 to less than 60 min',
            4: '60 min or more'
        },
        'order': ['Less than 15 min', '15 to less than 30 min', '30 to less than 60 min', '60 min or more']
    },
    'Attend-rate': {
        'values': {
            1: 'Less than 50%',
            2: '50% to 69%',
            3: '70% to 84%',
            4: '85% or more'
        },
        'order': ['Less than 50%', '50% to 69%', '70% to 84%', '85% or more']
    },
    'GPA': {
        'values': {
            1: 'Less than 2',
            2: '2 to less than 2.6',
            3: '2.6 to less than 3.2',
            4: '3.2 to less than 3.6',
            5: '3.6 or more'
        },
        'order': ['Less than 2', '2 to less than 2.6', '2.6 to less than 3.2', '3.2 to less than 3.6', '3.6 or more']
    },
}

for col, info in ordered_mappings.items():
    df[col] = df[col].map(info['values'])
    df[col] = pd.Categorical(df[col], categories=info['order'], ordered=True)


Q4_absence_reasons = {
    'Q4_Abs_Medical':   'Medical reason',
    'Q4_Abs_Family':    'Family reason',
    'Q4_Abs_Online':    'Content available online',
    'Q4_Abs_Transport': 'Transportation problem',
    'Q4_Abs_Work':      'Work commitment',
    'Q4_Abs_Interest':  'Lack of interest',
    'Q4_Abs_Other':     'Other reason'
}

Q13_study_methods = {
    'Q13_Video':    'Watched recorded videos',
    'Q13_Notes':    'Used notes/slides',
    'Q13_Friends':  'Studied with friends',
    'Q13_Online':   'Used online resources',
    'Q13_NoOption': 'Had no other option'
}


Q11_ranking_factors = {
    'Q11_Teacher':    'Teaching style and explanation method',
    'Q11_Importance': 'Subject importance in major',
    'Q11_Distance':   'Distance and transportation',
    'Q11_Online':     'Availability of online recordings',
    'Q11_Health':     'Health and psychological condition'
}

df = df.rename(columns={**Q4_absence_reasons, **Q13_study_methods, **Q11_ranking_factors})
df['Year_code']        = df['Year'].cat.codes + 1
df['Time_code']        = df['Time'].cat.codes + 1
df['Attend-rate_code'] = df['Attend-rate'].cat.codes + 1
df['GPA_code']         = df['GPA'].cat.codes + 1


print(df.head())
print("\n", df.dtypes)
print(df.shape)
n=len(df)

#DESCRIPTIVE STATISTICS

n = len(df)

# Attendance Rate
print("--- Attendance Rate ---")
print("Mode:  ", df['Attend-rate'].mode()[0])
print("Median:", df['Attend-rate_code'].median(), "→", 
      {1: 'Less than 50%', 2: '50% to 69%', 3: '70% to 84%', 4: '85% or more'}[int(df['Attend-rate_code'].median())])
print("Mean:  ", df['Attend-rate_code'].mean().round(0)) 
print("Variance:", df['Attend-rate_code'].var())
print("IQR:", df['Attend-rate_code'].quantile(0.75) - df['Attend-rate_code'].quantile(0.25)) 
print("20% Trimmed Mean Attendence rate:", stats.trim_mean(df['Attend-rate_code'], 0.2)) 
freq = df['Attend-rate'].value_counts(sort=False)
print(pd.DataFrame({'Frequency': freq, 'Percentage %': (freq / n * 100).round(2)}))
 
# GPA
print("\n--- GPA ---")
print("Mode:  ", df['GPA'].mode()[0])
print("Median:", df['GPA'].cat.categories[int(df['GPA_code'].median()) - 1])
print("Mean:  ", df['GPA_code'].mean().round(0))
print("Variance:", df['GPA_code'].var()) 
print("IQR:", df['GPA_code'].quantile(0.75) - df['GPA_code'].quantile(0.25))
print("20% Trimmed Mean GPA:", stats.trim_mean(df['GPA_code'], 0.2)) 
freq = df['GPA'].value_counts(sort=False)
print(pd.DataFrame({'Frequency': freq, 'Percentage %': (freq / n * 100).round(2)}))
 
# Gender
print("\n--- Gender ---")
print("Mode:  ", df['Gender'].mode()[0])
freq = df['Gender'].value_counts()
print(pd.DataFrame({'Frequency': freq, 'Percentage %': (freq / n * 100).round(2)}))
 
# Major
print("\n--- Major ---")
print("Mode:  ", df['Major'].mode()[0])
freq = df['Major'].value_counts()
print(pd.DataFrame({'Frequency': freq, 'Percentage %': (freq / n * 100).round(2)}))
 
# Academic Year
print("\n--- Academic Year ---")
print("Mode:  ", df['Year'].mode()[0])
print("Median:", df['Year_code'].median(), "→", 
      {1: 'First Year', 2: 'Second Year', 3: 'Third Year', 4: 'Fourth Year'}[int(df['Year_code'].median())])
freq = df['Year'].value_counts(sort=False)
print(pd.DataFrame({'Frequency': freq, 'Percentage %': (freq / n * 100).round(2)}))
 
# Distance from University
print("\n--- Distance from University ---")
print("Mode:  ", df['Time'].mode()[0])
print("Median:", df['Time'].cat.categories[int(df['Time_code'].median()) - 1])
print("Mean:  ", df['Time_code'].mean().round(0))
print("Variance:", df['Time_code'].var()) 
print("IQR:", df['Time_code'].quantile(0.75) - df['Time_code'].quantile(0.25))
print("20% Trimmed Mean Time:", stats.trim_mean(df['Time_code'], 0.2)) 
freq = df['Time'].value_counts(sort=False)
print(pd.DataFrame({'Frequency': freq, 'Percentage %': (freq / n * 100).round(2)}))
 
# Employment Status
print("\n--- Employment Status ---")
print("Mode:  ", df['working_student'].mode()[0])
freq = df['working_student'].value_counts()
print(pd.DataFrame({'Frequency': freq, 'Percentage %': (freq / n * 100).round(2)}))

# Reasons for Absence
print("\n--- Reasons for Absence ---")
absence_cols = ['Medical reason', 'Family reason', 'Content available online',
                'Transportation problem', 'Work commitment', 'Lack of interest', 'Other reason']
freq = df[absence_cols].sum().sort_values(ascending=False)
pct  = (freq / n * 100).round(2)
print(pd.DataFrame({'Frequency': freq, 'Percentage %': pct}))

# Influential factor
q11_cols = ['Teaching style and explanation method', 'Subject importance in major',
            'Distance and transportation', 'Availability of online recordings',
            'Health and psychological condition']
print("\n" + "=" * 50)
print("Q11: Ranking of Factors (1=most influential)")
print("=" * 50)
mean_rank = df[q11_cols].mean().round(2).sort_values()
print(pd.DataFrame({'Mean Rank': mean_rank}))
freq = df[q11_cols].sum().sort_values(ascending=False)
pct  = (freq / n * 100).round(2)
print(pd.DataFrame({'Frequency': freq, 'Percentage %': pct}))

#preferred alternative
q13_cols = ['Watched recorded videos', 'Used notes/slides', 'Studied with friends',
            'Used online resources', 'Had no other option']
print("=" * 50)
print("Q13: Preferred Alternatives when Absent")
print("=" * 50)
freq = df[q13_cols].sum().sort_values(ascending=False)
pct  = (freq / n * 100).round(2)
print(pd.DataFrame({'Frequency': freq, 'Percentage %': pct}))

# UNIVARIATE PLOTS

# Gender
df['Gender'].value_counts().plot.bar(title='Count by Gender', color='steelblue')
df['Gender'].value_counts().plot.pie(autopct='%1.1f%%', title='Gender Distribution',ylabel='')

# Major
df['Major'].value_counts().plot.bar(title='Count by Major', color='steelblue')
df['Major'].value_counts().plot.pie(autopct='%1.1f%%', title='Major Distribution',ylabel='')

# Academic Year
df['Year'].value_counts(sort=False).plot.bar(title='Count by Academic Year', color='steelblue')
df['Year'].value_counts(sort=False).plot.pie(autopct='%1.1f%%', title='Academic Year Distribution',ylabel='')

# Attendance Rate
df['Attend-rate'].value_counts(sort=False).plot.bar(title='Count by Attendance Rate', color='steelblue')
df['Attend-rate'].value_counts(sort=False).plot.pie(autopct='%1.1f%%', title='Attendance Rate Distribution',ylabel='')

# GPA
df['GPA'].value_counts(sort=False).plot.bar(title='Count by GPA', color='steelblue')
df['GPA'].value_counts(sort=False).plot.pie(autopct='%1.1f%%', title='GPA Distribution',ylabel='')

# Distance from University
df['Time'].value_counts(sort=False).plot.bar(title='Count by Distance from University', color='steelblue')
df['Time'].value_counts(sort=False).plot.pie(autopct='%1.1f%%', title='Distance Distribution',ylabel='')

# Employment Status
df['working_student'].value_counts().plot.bar(title='Count by Employment Status', color='steelblue')
df['working_student'].value_counts().plot.pie(autopct='%1.1f%%', title='Employment Status Distribution',ylabel='')

# Reasons for Absence (Bar only)
df[absence_cols].sum().sort_values(ascending=False).plot.bar(
    title='Reasons for Absence', color='steelblue')

#Influential factors
df[q11_cols].mean().sort_values().plot.bar(
    title='Mean Rank of Factors Affecting Attendance (1=most influential)',
    color='steelblue')

#Preferred Alternatives
df[q13_cols].sum().sort_values(ascending=False).plot.bar(
    title='Preferred Alternatives when Absent', color='steelblue')



# BIVARIATE PLOTS


#  Attendance Rate vs GPA
pd.crosstab(df['Attend-rate'], df['GPA']).plot.bar(
    stacked=True, title='Attendance Rate vs GPA')

#  Attendance Rate vs Major
pd.crosstab(df['Major'], df['Attend-rate']).plot.bar(
    stacked=True, title='Attendance Rate by Major')

#  Attendance Rate vs Academic Year
pd.crosstab(df['Year'], df['Attend-rate']).plot.bar(
    stacked=True, title='Attendance Rate by Academic Year')

#  Gender vs Attendance Rate
pd.crosstab(df['Gender'], df['Attend-rate']).plot.bar(
    stacked=True, title='Attendance Rate by Gender')

#  Distance vs Attendance Rate
pd.crosstab(df['Time'], df['Attend-rate']).plot.bar(
    stacked=True, title='Attendance Rate by Distance from University')

# Employment Status vs Attendance Rate
pd.crosstab(df['working_student'], df['Attend-rate']).plot.bar(
    stacked=True, title='Attendance Rate by Employment Status')

# Q11:  vs Major & Year
df.groupby('Major')[q11_cols].mean().plot.bar(
    title='Mean Rank of Factors by Major')
 
df.groupby('Year')[q11_cols].mean().plot.bar(
    title='Mean Rank of Factors by Academic Year')

# Q13: vs Attend-rate
pd.crosstab(df['Attend-rate'], df[q13_cols].idxmax(axis=1)).plot.bar(
    stacked=True, title='Preferred Alternative by Attendance Rate')

#INFERENTIAL STATISTICS 
 
# Q1: Is there a relationship between Attendance Rate and GPA?
rq1 = pd.crosstab(df['Attend-rate'], df['GPA'])
chi2, p, dof, expected = chi2_contingency(rq1)
print("Q1: Attendance Rate vs GPA")
print("Chi2:", round(chi2, 3))
print("P-value:", round(p, 3))
print("Degrees of freedom:", dof)
if p < 0.05:
    print("Result: There is a significant relationship between Attendance Rate and GPA")
else:
    print("Result: There is no significant relationship between Attendance Rate and GPA")
    
# Q2: What is the average attendance rate?
# (descriptive only - no test needed)

# Q3a: Does attendance rate vary by Major?

rq3a = pd.crosstab(df['Major'], df['Attend-rate'])
chi2, p, dof, expected = chi2_contingency(rq3a)
print("\nQ3a: Attendance Rate vs Major")
print("Chi2:", round(chi2, 3))
print("P-value:", round(p, 3))
if p < 0.05:
    print("Result: Attendance rate varies significantly by Major")
else:
    print("Result: Attendance rate does not vary significantly by Major")
   
# Q3b: Does attendance rate vary by Academic Year?

ct3b = pd.crosstab(df['Year'], df['Attend-rate'])
chi2, p, dof, expected = chi2_contingency(ct3b)
print("\nQ3b: Attendance Rate vs Academic Year")
print("Chi2:", round(chi2, 3))
print("P-value:", round(p, 3))
if p < 0.05:
    print("Result: Attendance rate varies significantly by Academic Year")
else:
    print("Result: Attendance rate does not vary significantly by Academic Year")
    
# Q4: Does gender affect the relationship between Attendance and GPA?

# Males only
males = df[df['Gender'] == 'Male']
chi2, p, dof, expected = chi2_contingency(pd.crosstab(males['Attend-rate'], males['GPA']))
print("Males - Chi2:", round(chi2, 3), "| P-value:", round(p, 3))
# Females only
females = df[df['Gender'] == 'Female']
chi2, p, dof, expected = chi2_contingency(pd.crosstab(females['Attend-rate'], females['GPA']))
print("Females - Chi2:", round(chi2, 3), "| P-value:", round(p, 3))


# Q5: Does distance affect attendance?
rq5 = pd.crosstab(df['Time'], df['Attend-rate'])
chi2, p, dof, expected = chi2_contingency(rq5)
print("\nQ5: Distance vs Attendance Rate")
print("Chi2:", round(chi2, 3))
print("P-value:", round(p, 3))
if p < 0.05:
    print("Result: Distance significantly affects Attendance Rate")
else:
    print("Result: Distance does not significantly affect Attendance Rate")
    
# Q6: What are the main reasons for absence?
# (descriptive only - no test needed)

# Q7: Does employment status affect attendance?

ct7 = pd.crosstab(df['working_student'], df['Attend-rate'])
chi2, p, dof, expected = chi2_contingency(ct7)
print("\nQ7: Employment Status vs Attendance Rate")
print("Chi2:", round(chi2, 3))
print("P-value:", round(p, 3))
if p < 0.05:
    print("Result: Employment status significantly affects Attendance Rate")
else:
    print("Result: Employment status does not significantly affect Attendance Rate")

#Q8:  Does the preferred alternative vary by attendance rate?
print("\n" + "=" * 50)
print("Q13: preferred alternative vs Attendance Rate")
print("=" * 50)
for col in q13_cols:
    chi2, p, dof, expected = chi2_contingency(pd.crosstab(df['Attend-rate'], df[col]))
    result = "Significant ✓" if p < 0.05 else "Not significant"
    print(f"{col}: Chi2={round(chi2,3)}, P={round(p,3)} → {result}")
    
#Q9: Does the ranking of influential factors differ by major or academic year?
print("\n" + "=" * 50)
print("Q11: influential factor by Major")
print("=" * 50)
for col in q11_cols:
    groups = [group[col].values for _, group in df.groupby('Major')]
    stat, p = kruskal(*groups)
    result = "Significant ✓" if p < 0.05 else "Not significant"
    print(f"{col}: H={round(stat,3)}, P={round(p,3)} → {result}")
 
print("\n" + "=" * 50)
print("Q11: influential factor by Academic Year")
print("=" * 50)
for col in q11_cols:
    groups = [group[col].values for _, group in df.groupby('Year')]
    stat, p = kruskal(*groups)
    result = "Significant ✓" if p < 0.05 else "Not significant"
    print(f"{col}: H={round(stat,3)}, P={round(p,3)} → {result}")
