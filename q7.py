import time

def retry(retries=4):

    def decorator(func):

        def wrapper(*args, **kwargs):

            attempts = 0

            while attempts < retries:
                try:
                    return func(*args, **kwargs)

                except Exception as e:
                    attempts += 1
                    print(f"Attempt {attempts} Failed:", e)

                    if attempts == retries:
                        print("Maximum retries reached.")
                        raise

                    time.sleep(1)

        return wrapper

    return decorator


count = 0

@retry(retries=4)
def divide():
    global count
    count += 1

    if count < 3:
        raise ValueError("Temporary Error")

    return "Division Successful"


print(divide())