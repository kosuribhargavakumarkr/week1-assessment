#!/usr/bin/env python
# coding: utf-8

# # Week 1 - Employee Data Analysis
# 
# ## 1. Introduction
# This notebook analyses employee data using Python, NumPy and Pandas.

# In[8]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("../data/employees.csv")

print("Employee Dataset:")
display(df.head())


# ## 2. Employee Data Overview

# In[9]:


print("Dataset Information:")
df.info()

print("\nStatistical Summary:")
display(df.describe())


# ## 3. Department-wise Salary Analysis

# In[10]:


department_analysis = df.groupby("department")["salary"].agg(
    ["count", "mean", "max"]
)

display(department_analysis)


# ## 4. NumPy Analysis

# In[11]:


marks = np.array([
    [80, 75, 90],
    [70, 85, 80],
    [90, 95, 85],
    [60, 70, 75]
])

print("Array Shape:", marks.shape)
print("Student Averages:", np.mean(marks, axis=1))
print("Subject Averages:", np.mean(marks, axis=0))


# ## 5. Performance Measurement

# In[12]:


get_ipython().run_line_magic('timeit', 'df["salary"].mean()')


# ## 6. Conclusion
# The analysis provides employee statistics, department-wise salary information,
# and basic NumPy calculations.

# 
