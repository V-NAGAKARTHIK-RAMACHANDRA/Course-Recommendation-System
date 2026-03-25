import pandas as pd

# Load original CSV safely
df = pd.read_csv(
    r"C:\Users\LENOVO\OneDrive\Desktop\study\Course_Recommendation_System\clean_udemy.csv",
    engine='python',
    on_bad_lines='skip'
)

# Keep only first 18 columns
df = df.iloc[:, :18]

# Clean data
df = df.replace('\n', ' ', regex=True)
df = df.apply(lambda x: x.astype(str).str.strip())
df = df.dropna(how='all')
df = df.reset_index(drop=True)

# Save as ARFF (WEKA format)
with open("final_weka.arff", "w", encoding="utf-8") as f:
    f.write("@RELATION udemy\n\n")
    
    for col in df.columns:
        f.write(f"@ATTRIBUTE {col} STRING\n")
    
    f.write("\n@DATA\n")
    
    for _, row in df.iterrows():
        values = [f"'{str(val).replace('\'','')}'" for val in row]
        f.write(",".join(values) + "\n")