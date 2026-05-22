# ==========================================
# DATA CLEANING & VISUALIZATION PROJECT
# USING Cars.csv DATASET
# ==========================================

# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ------------------------------------------
# STEP 1: LOAD DATASET
# ------------------------------------------

df = pd.read_csv("Cars.csv")

print("FIRST 5 ROWS")
print(df.head())

# ------------------------------------------
# STEP 2: DATASET INFORMATION
# ------------------------------------------

print("\nDATASET INFO")
print(df.info())

print("\nDATASET SHAPE")
print(df.shape)

print("\nSTATISTICAL SUMMARY")
print(df.describe())

# ------------------------------------------
# STEP 3: CHECK MISSING VALUES
# ------------------------------------------

print("\nMISSING VALUES")
print(df.isnull().sum())

# Fill missing numeric values with mean
for col in df.columns:
    df[col].fillna(df[col].mean(), inplace=True)

print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

# ------------------------------------------
# STEP 4: CHECK DUPLICATES
# ------------------------------------------

print("\nDUPLICATE ROWS:", df.duplicated().sum())

# Remove duplicates
df.drop_duplicates(inplace=True)

print("DUPLICATES REMOVED")

# ------------------------------------------
# STEP 5: OUTLIER DETECTION
# ------------------------------------------

for col in df.columns:

    plt.figure(figsize=(6,4))

    sns.boxplot(x=df[col])

    plt.title(f"Boxplot of {col}")

    plt.show()

# ------------------------------------------
# STEP 6: REMOVE OUTLIERS USING IQR METHOD
# ------------------------------------------

for col in df.columns:

    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - (1.5 * IQR)
    upper_limit = Q3 + (1.5 * IQR)

    df = df[(df[col] >= lower_limit) & (df[col] <= upper_limit)]

print("\nOUTLIERS REMOVED")

print("\nNEW DATASET SHAPE")
print(df.shape)

# ------------------------------------------
# STEP 7: SAVE CLEANED DATASET
# ------------------------------------------

df.to_csv("Cleaned_Cars.csv", index=False)

print("\nCLEANED DATA SAVED")

# ------------------------------------------
# STEP 8: HISTOGRAMS
# ------------------------------------------

for col in df.columns:

    plt.figure(figsize=(6,4))

    sns.histplot(df[col], kde=True)

    plt.title(f"Histogram of {col}")

    plt.xlabel(col)

    plt.ylabel("Frequency")

    plt.show()

# ------------------------------------------
# STEP 9: CORRELATION HEATMAP
# ------------------------------------------

plt.figure(figsize=(8,6))

correlation = df.corr()

sns.heatmap(correlation,
            annot=True,
            cmap="coolwarm")

plt.title("Correlation Heatmap")

plt.show()

# ------------------------------------------
# STEP 10: PAIRPLOT
# ------------------------------------------

sns.pairplot(df)

plt.show()

# ------------------------------------------
# STEP 11: SCATTER PLOT
# ------------------------------------------

plt.figure(figsize=(6,4))

sns.scatterplot(x=df["HP"], y=df["MPG"])

plt.title("HP vs MPG")

plt.xlabel("Horse Power (HP)")

plt.ylabel("Miles Per Gallon (MPG)")

plt.show()

# ------------------------------------------
# STEP 12: LINE CHART
# ------------------------------------------

plt.figure(figsize=(8,5))

plt.plot(df["MPG"])

plt.title("MPG Trend")

plt.xlabel("Index")

plt.ylabel("MPG")

plt.show()

# ------------------------------------------
# STEP 13: FINAL INSIGHTS
# ------------------------------------------

print("\nFINAL CLEANED DATA")
print(df.head())

print("\nFINAL DATASET SHAPE")
print(df.shape)

print("\nPROJECT COMPLETED SUCCESSFULLY")