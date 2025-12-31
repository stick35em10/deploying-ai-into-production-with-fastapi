# Deploying AI into Production with FastAPI

This project contains examples and exercises for deploying machine learning models into production using the FastAPI framework.

## Chapter 1: Rossmann Store Sales Prediction

This chapter contains a FastAPI application to serve a pre-trained XGBoost model that predicts sales for the Rossmann store chain.

### Running the Application

The application is containerized using Docker and can be run with Docker Compose.

1.  **Navigate to the exercise directory:**
    ```sh
    cd chap01-introduction-to-fastapi-for-model-deployment/ex-9-Create-a-Pydantic-model-for-ML-input
    ```

2.  **Build and run the container:**
    ```sh
    docker-compose up --build
    ```
    The API will be available at `http://localhost:8001`.

### Using the Prediction Endpoint

You can send a `POST` request to the `/predict` endpoint with the store data to get a sales prediction.

**Example using cURL:**

```sh
curl -X POST http://localhost:8001/predict -H "Content-Type: application/json" -d '{"Store": 1, "DayOfWeek": 5, "Open": 1, "Promo": 1, "SchoolHoliday": 0, "CompetitionDistance": 1000.0, "CompetitionOpenSinceMonth": 9, "CompetitionOpenSinceYear": 2008, "Promo2": 0, "Promo2SinceWeek": 1, "Promo2SinceYear": 2000, "Year":2015, "Month": 7, "Day": 31, "WeekOfYear": 31, "StoreType_b": 0, "StoreType_c": 0, "StoreType_d": 0, "Assortment_b": 0, "Assortment_c": 0, "StateHoliday_a": 0, "StateHoliday_b": 0, "StateHoliday_c": 0, "PromoInterval_Feb_May_Aug_Nov": 0, "PromoInterval_Jan_Apr_Jul_Oct": 0, "PromoInterval_Mar_Jun_Sept_Dec": 0}'
```