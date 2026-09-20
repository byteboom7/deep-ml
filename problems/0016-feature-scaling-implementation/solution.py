import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
	# Your code here
	

	
	minn = np.min(data, axis=0)
	maxx = np.max(data, axis=0)
	u = data.mean(axis=0)
	std = np.std(data, axis=0)
	standardized_data = (data - u)/std
	normalized_data = (data - minn)/(maxx-minn)
		



	return np.round(standardized_data,4).tolist(), np.round(normalized_data,4).tolist()

print(feature_scaling(np.array([[1, 2], [3, 4], [5, 6]])))




