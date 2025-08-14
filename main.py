import pandas as pd 
import numpy as np 

def main():
    arr = np.array([[1, 2, 3], [4, 5, 6]])
    np.save('my_array.npy', arr)

    # Load array from .npy file
    loaded_arr = np.load('my_array.npy')
    print(loaded_arr)

    print("Hello from chat-tool!")

def pdtest() :
    data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Paris', 'Tokyo']
    }

    df = pd.DataFrame(data)

    # Show the DataFrame
    print("Original DataFrame:")
    print(df)


if __name__ == "__main__":
    main()
    pdtest()
