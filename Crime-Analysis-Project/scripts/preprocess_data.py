import pandas as pd

def load_and_clean_data(input_path, output_path):
    # Load dataset
    df = pd.read_csv(input_path)

    # Drop rows with missing coordinates
    df = df.dropna(subset=['Latitude', 'Longitude'])

    # Standardize text columns
    df['Primary Type'] = df['Primary Type'].str.upper()
    df['Location Description'] = df['Location Description'].str.upper()

    # Convert date to datetime
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

    # Extract time features
    df['Year'] = df['Date'].dt.year
    df['Month'] = df['Date'].dt.month
    df['DayOfWeek'] = df['Date'].dt.day_name()
    df['Hour'] = df['Date'].dt.hour

    # Define time blocks
    def time_block(hour):
        if 6 <= hour < 12:
            return 'Morning'
        elif 12 <= hour < 17:
            return 'Afternoon'
        elif 17 <= hour < 21:
            return 'Evening'
        else:
            return 'Night'

    df['TimeBlock'] = df['Hour'].apply(time_block)

    # Save cleaned dataset
    df.to_csv(output_path, index=False)
    print(f"Cleaned data saved to {output_path}")

if __name__ == "__main__":
    load_and_clean_data("data/crime_data.csv", "data/cleaned_data.csv")
