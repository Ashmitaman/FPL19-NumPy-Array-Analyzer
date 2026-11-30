import sys
import numpy as np


def main():
    data = sys.stdin.read().strip().split()
    n = int(data[0])
    arr = np.array(list(map(int, data[1:1 + n])), dtype=np.int64)
    print(np.max(arr))
    print(np.min(arr))
    print(arr[1::2])
    print(arr + 5)
    print(f"{np.mean(arr):.2f}")


if __name__ == "__main__":
    main()
