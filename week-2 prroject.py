#!/usr/bin/env python
# coding: utf-8

# In[2]:


# Student Grade Calculator

print("=== Student Grade Calculator ===")

name = input("Enter student name: ")
marks = float(input("Enter marks (0-100): "))

# Grade logic
if marks >= 90:
    grade = "A"
    message = "Excellent work! Keep it up 🌟"
elif marks >= 80:
    grade = "B"
    message = "Great job — you're doing really well 👍"
elif marks >= 70:
    grade = "C"
    message = "Good effort — keep improving 📈"
elif marks >= 60:
    grade = "D"
    message = "You passed — but review difficult topics 🔍"
else:
    grade = "F"
    message = "Don't give up — keep practicing! 💪"

# Output
print("\n--- Result ---")
print("Name:", name)
print("Marks:", marks)
print("Grade:", grade)
print("Message:", message)


# In[ ]:




