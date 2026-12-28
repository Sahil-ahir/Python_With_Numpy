# <p>Rebuild the 500 trips from your 'auto_trips_ops.ipynb' notebook in 
# 'auto_trips_stats.ipynb' and create `fare_fn` using only `np.multiply()`,
#  `np.add()` and `np.power()` for the fare formula, then `driver_pay_fn`
#  with `np.subtract()` and `np.divide()`. Assert with `np.allclose()`
#  that both match your operator versions, and print how many trips have
#  `np.mod(trip_id, 50) == 0`. Hint: If you missed the last session, 
# rebuild the arrays with `np.random.seed(42)`, `np.random.rand(500) * 24 + 1` 
# for distance and `randint` for wait, hour and surge level.</p>

import numpy as np

np.random.seed(42)

trip_id = np.arange(1, 501)
distance = np.random.rand(500) * 24 + 1
wait = np.random.randint(1, 11, 500)
hour = np.random.randint(0, 24, 500)
surge_level = np.random.randint(1, 4, 500)


def fare_fn(distance, wait, surge_level):
    base_fare = np.multiply(distance, 10)
    wait_fare = np.multiply(wait, 2)
    surge_fare = np.power(surge_level, 2)

    fare = np.add(base_fare, wait_fare)
    fare = np.add(fare, surge_fare)

    return fare

def driver_pay_fn(fare):
    commission = np.multiply(fare, 0.20)
    driver_pay = np.subtract(fare, commission)
    driver_pay = np.divide(driver_pay, 1)

    return driver_pay


fare_operator = (distance * 10) + (wait * 2) + (surge_level ** 2)

driver_pay_operator = (fare_operator - (fare_operator * 0.20)) / 1

fare_function = fare_fn(distance, wait, surge_level)

driver_pay_function = driver_pay_fn(fare_function)

assert np.allclose(fare_function, fare_operator)
assert np.allclose(driver_pay_function, driver_pay_operator)

print("Fare calculation:", np.allclose(fare_function, fare_operator))
print("Driver payment:", np.allclose(driver_pay_function, driver_pay_operator))

count = np.sum(np.mod(trip_id, 50) == 0)

print("Trips divisible by 50:", count)