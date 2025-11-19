import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sys

def main():
    try:
        df = pd.read_csv('zomato.csv', encoding='utf-8')
    except FileNotFoundError:
        print('ERROR: zomato.csv not found in the current folder. Place the dataset file and re-run.')
        sys.exit(1)
    except Exception as e:
        print('Error reading zomato.csv:', e)
        sys.exit(1)

    print('\nDataset loaded. Shape:', df.shape)
    print('\nColumns:', df.columns.tolist()[:20])

    # Basic cleaning example
    print('\n-- Basic info --')
    print(df.info())

    # Example: Ratings distribution (if column exists)
    for col in ['rate','approx_cost(for two people)','votes']:
        if col in df.columns:
            print(f'\nColumn: {col} - missing {df[col].isna().sum()} values')

    # Simple plot examples (save figures)
    try:
        if 'rate' in df.columns:
            df['rate_clean'] = df['rate'].astype(str).str.extract(r'([0-9\.]+)').astype(float, errors='ignore')
            plt.figure(figsize=(6,4))
            df['rate_clean'].dropna().astype(float).hist()
            plt.title('Rating distribution (cleaned)')
            plt.xlabel('Rating')
            plt.savefig('rating_distribution.png')
            print('\nSaved rating_distribution.png')
    except Exception as e:
        print('Plotting error:', e)

    print('\nScript finished. Check generated PNG files and notebook for full analysis.')

if __name__ == '__main__':
    main()
