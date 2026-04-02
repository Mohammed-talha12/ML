import statistics

def compute_central_tendency_and_dispersion(data):
    if not data:
        print("Dataset is empty. Please provide a valid dataset.")
        return
        
    try:
        # Central Tendency Measures
        mean = statistics.mean(data)
        median = statistics.median(data)
        try:
            mode = statistics.mode(data)
        except statistics.StatisticsError:
            mode = "No unique mode (multimodal data or no mode)"
            
        # Dispersion Measures
        variance = statistics.variance(data)
        std_deviation = statistics.stdev(data)
        
        # Display Results
        print("Central Tendency Measures:")
        print(f"Mean: {mean}")
        print(f"Median: {median}")
        print(f"Mode: {mode}")
        print("\nMeasures of Dispersion:")
        print(f"Variance: {variance}")
        print(f"Standard Deviation: {std_deviation}")
    except Exception as e:
        print(f"An error occurred: {e}")

# Example Usage
if __name__ == "__main__":
    # Example dataset
    dataset = [10, 20, 20, 30, 40, 50]
    compute_central_tendency_and_dispersion(dataset)