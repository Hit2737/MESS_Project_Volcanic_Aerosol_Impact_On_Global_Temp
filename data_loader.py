"""
Utility to download and load NASA GISTEMP data for Mt. Pinatubo analysis
"""
import os
import numpy as np
import urllib.request

def download_pinatubo_data():
    """Download NASA GISTEMP data"""
    try:
        print("Downloading NASA GISTEMP data...")
        url = "https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv"
        
        with urllib.request.urlopen(url) as response:
            data = response.read().decode('utf-8')
        
        with open('pinatubo_data.csv', 'w') as f:
            f.write(data)
        
        print("✓ Data saved as 'pinatubo_data.csv'")
        return True
    except Exception as e:
        print(f"! Download failed: {e}")
        return False

def load_pinatubo_data(csv_file='pinatubo_data.csv'):
    """
    Load and process GISTEMP data for Mt. Pinatubo eruption period
    Returns: time_array (years since eruption), temperature_anomaly (K)
    """
    if not os.path.exists(csv_file):
        print("Data file not found. Downloading...")
        if not download_pinatubo_data():
            print("Using fallback data")
            return (np.array([0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0]),
                    np.array([0, -0.3, -0.5, -0.4, -0.2, -0.1, 0.0, 0.1, 0.1, 0.15, 0.2]))
    
    try:
        with open(csv_file, 'r') as f:
            lines = f.readlines()
        
        # Find header
        header_idx = 0
        for i, line in enumerate(lines):
            if line.startswith('Year'):
                header_idx = i
                break
        
        # Extract 1990-1997 data
        years_data = {}
        for line in lines[header_idx + 1:]:
            parts = line.split(',')
            if len(parts) > 1 and parts[0].strip().isdigit():
                year = int(parts[0].strip())
                if 1990 <= year <= 1997:
                    months = [float(x.strip()) if x.strip() and x.strip() != '***' else np.nan 
                             for x in parts[1:13]]
                    years_data[year] = months
        
        # Baseline: Jan-May 1991 (pre-eruption)
        baseline = np.nanmean(years_data[1991][:5]) if 1991 in years_data else 0.0
        
        time_points = []
        temp_anomalies = []
        
        # June 1991 onwards
        if 1991 in years_data:
            for month_idx in range(5, 12):
                if not np.isnan(years_data[1991][month_idx]):
                    time_points.append((month_idx - 5) / 12.0)
                    temp_anomalies.append(years_data[1991][month_idx] - baseline)
        
        # 1992-1997
        for year in range(1992, 1998):
            if year in years_data:
                for month_idx in range(12):
                    if not np.isnan(years_data[year][month_idx]):
                        time_points.append((year - 1991) + month_idx / 12.0)
                        temp_anomalies.append(years_data[year][month_idx] - baseline)
        
        return np.array(time_points), np.array(temp_anomalies)
        
    except Exception as e:
        print(f"! Load failed: {e}")
        return (np.array([0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0]),
                np.array([0, -0.3, -0.5, -0.4, -0.2, -0.1, 0.0, 0.1, 0.1, 0.15, 0.2]))

if __name__ == "__main__":
    download_pinatubo_data()
    time, temp = load_pinatubo_data()
    print(f"\nData range: {time[0]:.1f} to {time[-1]:.1f} years")
    print(f"Temperature range: {temp.min():.3f} to {temp.max():.3f} K")
