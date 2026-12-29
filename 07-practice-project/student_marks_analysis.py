import numpy as np

# 1. Create marks array
marks = np.array(
    [85, 90, np.nan, 72, 95, np.nan, 68, 90, 78],
    dtype=float
)

# 2. Explore the array
print("Shape:", marks.shape)
print("Size:", marks.size)
print("Data type:", marks.dtype)

# 3. Identify and count missing values
missing = np.isnan(marks)
print("Missing values:", np.sum(missing))

# 4. Calculate average while ignoring NaN
average = np.nanmean(marks)
print("Average:", average)

# 5. Replace missing values with the average
cleaned_marks = np.where(np.isnan(marks), average, marks)
print("Cleaned marks:", cleaned_marks)

# 6. Calculate statistics
print("Mean:", np.mean(cleaned_marks))
print("Median:", np.median(cleaned_marks))
print("Minimum:", np.min(cleaned_marks))
print("Maximum:", np.max(cleaned_marks))
print("Standard deviation:", np.std(cleaned_marks))

# 7. Filter marks greater than or equal to 80
high_scores = cleaned_marks[cleaned_marks >= 80]
print("High scores:", high_scores)
print("Number of high scores:", high_scores.size)

# 8. Find unique marks and their frequencies
unique_marks, counts = np.unique(cleaned_marks, return_counts=True)
print("Unique marks:", unique_marks)
print("Counts:", counts)

# 9. Save and load the cleaned array
np.save("cleaned_marks.npy", cleaned_marks)
loaded_marks = np.load("cleaned_marks.npy")
print("Loaded marks:", loaded_marks)

# 10. Print a short summary
print("\n--- Student Marks Summary ---")
print("Students:", marks.size)
print("Missing entries:", np.sum(missing))
print("Average of available original marks:", average)
print("Highest mark:", np.max(cleaned_marks))
print("Lowest mark:", np.min(cleaned_marks))
