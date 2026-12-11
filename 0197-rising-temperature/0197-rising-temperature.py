import pandas as pd

def rising_temperature(weather: pd.DataFrame) -> pd.DataFrame:
    # Sort by date to ensure chronological order
    weather = weather.sort_values('recordDate')
    
    # Filter where the date difference is exactly 1 day AND temperature increased
    result = weather[
        (weather['recordDate'].diff().dt.days == 1) & 
        (weather['temperature'].diff() > 0)
    ]
    
    # Return only the 'id' column
    return result[['id']]
