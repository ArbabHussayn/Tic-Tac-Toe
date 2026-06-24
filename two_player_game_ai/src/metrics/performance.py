def measure_performance(start_time, end_time, nodes_evaluated, max_depth):
    duration = end_time - start_time
    performance_metrics = {
        "Time Taken (seconds)": duration,
        "Nodes Evaluated": nodes_evaluated,
        "Max Decision Tree Depth": max_depth
    }
    return performance_metrics

def display_performance(metrics):
    print("Performance Metrics:")
    for key, value in metrics.items():
        print(f"{key}: {value}")