import pandas as pd
import os
from pandasql import sqldf

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def load_csv():
    path = input("Enter path to CSV file: ").strip()
    if not os.path.isfile(path):
        print("❌ File not found. Please try again.")
        return None

    try:
        df = pd.read_csv(path)
        print(f"✅ Loaded CSV with {df.shape[0]} rows and {df.shape[1]} columns.")
        return df
    except Exception as e:
        print(f"❌ Failed to load CSV: {e}")
        return None

def load_two_csvs():
    print("Load first CSV file:")
    df1 = load_csv()
    if df1 is None:
        return None, None
    
    print("\nLoad second CSV file:")
    df2 = load_csv()
    if df2 is None:
        return None, None
    
    return df1, df2

def show_columns(df):
    print("\n🧱 Available Columns:")
    for col in df.columns:
        print(f" - {col}")
    print()

def run_sql_query(dfs):
    print("You can run SQL queries on the loaded CSVs.")
    print("Use the table names 'input1' and 'input2' for your CSVs.")
    print("Example: SELECT input1.name, input2.score FROM input1 JOIN input2 ON input1.id = input2.id WHERE input2.score > 50")
    query = input("Enter SQL query: ").strip()
    try:
        # Run SQL query
        result = sqldf(query, dfs)
        if result.empty:
            print("⚠️ No matching results found.")
        else:
            print("\n📊 Query Results:")
            print(result.head(20).to_string(index=False))
            if len(result) > 20:
                print(f"...and {len(result) - 20} more rows.")
    except Exception as e:
        print(f"❌ Error in SQL query: {e}")

def main():
    clear_screen()
    print("=== CSV Query Engine with SQL Support ===")

    df1, df2 = load_two_csvs()
    if df1 is None or df2 is None:
        print("❌ Failed to load both CSV files. Exiting.")
        return

    dfs = {'input': df1, 'input_1': df2}

    while True:
        print("\nOptions:")
        print("1. Show columns of first CSV (input1)")
        print("2. Show columns of second CSV (input2)")
        print("3. Run SQL query (you can query input1 and input2)")
        print("4. Show first 20 rows of first CSV (input1)")
        print("5. Show first 20 rows of second CSV (input2)")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            show_columns(df1)
        elif choice == '2':
            show_columns(df2)
        elif choice == '3':
            run_sql_query(dfs)
        elif choice == '4':
            print(df1.head(20).to_string(index=False))
            if len(df1) > 20:
                print(f"...and {len(df1) - 20} more rows.")
        elif choice == '5':
            print(df2.head(20).to_string(index=False))
            if len(df2) > 20:
                print(f"...and {len(df2) - 20} more rows.")
        elif choice == '6':
            print("👋 Exiting. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()
