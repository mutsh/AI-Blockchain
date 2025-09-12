import matplotlib.pyplot as plt

# Data
operations = ['Prediction Generation', 'Blockchain Logging', 'Consent & Verification']
time_taken = [0.18, 4, 0.5]  # In seconds for consistency (Blockchain Logging = 4 seconds average)

# Plotting
plt.figure(figsize=(8, 5))
bars = plt.bar(operations, time_taken, color=['blue', 'green', 'orange'])

# Adding titles and labels
plt.title('Time Comparison of Key Operations in Genomic AI Model')
plt.xlabel('Operations')
plt.ylabel('Time (Seconds)')
plt.ylim(0, 6)  # To show a proper scale for Blockchain Logging

# Show time values on top of the bars
for bar in bars:
    plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.1, f'{bar.get_height():.2f}s', 
             ha='center', va='bottom', fontsize=10)

# Display plot
plt.tight_layout()
plt.show()
