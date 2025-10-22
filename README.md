# Mall Customer Segmentation

This project is a Streamlit application that performs customer segmentation on a mall customer dataset. The application allows users to select the number of clusters and visualize the resulting clusters based on the customers' age, annual income, and spending score.

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/your-username/mall-customer-segmentation.git
   ```
2. Navigate to the project directory:
   ```
   cd mall-customer-segmentation
   ```
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the Streamlit application:
   ```
   streamlit run app.py
   ```
2. The application will open in your default web browser.
3. Use the slider to select the number of clusters you want to create.
4. The application will display the cluster counts and a scatter plot visualizing the clusters.
5. The application will also show the cluster profiles, which include the average age, annual income, and spending score for each cluster.

## API

The project consists of two main files:

1. `app.py`: This is the main Streamlit application that loads the data, preprocesses it, trains the KMeans model, and visualizes the results.
2. `segmentation.py`: This file contains the following functions:
   - `load_data(path)`: Loads the customer data from a CSV file.
   - `preprocess_data(df)`: Preprocesses the data by scaling the features (age, annual income, and spending score).
   - `train_kmeans(scaled_features, n_clusters=5)`: Trains the KMeans model with the specified number of clusters.
   - `add_cluster_labels(df, labels)`: Adds the cluster labels to the original DataFrame.

## Contributing

Contributions to this project are welcome. To contribute, please follow these steps:

1. Fork the repository.
2. Create a new branch for your feature or bug fix.
3. Make your changes and commit them.
4. Push your changes to your forked repository.
5. Submit a pull request to the main repository.

## License

This project is licensed under the [MIT License](LICENSE).

## Testing

To run the tests for this project, follow these steps:

1. Install the test dependencies:
   ```
   pip install -r requirements-dev.txt
   ```
2. Run the tests using pytest:
   ```
   pytest
   ```

The tests will ensure that the functions in the `segmentation.py` file are working as expected.
