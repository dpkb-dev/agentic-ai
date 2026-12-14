def binary_search_iterative(arr, target):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def binary_search_recursive(arr, target, left=0, right=None):
    if right is None:
        right = len(arr) - 1
    if left > right:
        return -1
    mid = left + (right - left) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)


def main():
    arr = [1,2,3,4,5,6,7,8,9,10]
    target = 7
    print(f"Iterative index of {target} is {binary_search_iterative(arr, target)}")
    print(f"Recursive index of {target} is {binary_search_recursive(arr, target)}")


def run_cli():
    import argparse
    parser = argparse.ArgumentParser(description="Binary search CLI for iterative and recursive methods.")
    parser.add_argument("-a", "--array", dest="array", type=str, default="1,2,3,4,5,6,7,8,9,10", help="Comma-separated list of integers")
    parser.add_argument("-t", "--target", dest="target", type=int, default=7, help="Target value to search for")
    parser.add_argument("-m", "--method", dest="method", choices=["iter","rec","both"], default="both", help="Which method(s) to run: iter, rec, or both")
    parser.add_argument("--show-array", dest="show_array", action="store_true", help="Print the array being searched")
    args = parser.parse_args()

    try:
        arr = [int(x.strip()) for x in args.array.split(",") if x.strip() != ""]
    except ValueError:
        print("Error: array must be a comma-separated list of integers.")
        return

    if args.show_array:
        print("Array:", arr)
    if args.method in ("iter", "both"):
        it = binary_search_iterative(arr, args.target)
        print(f"Iterative index of {args.target} is {it}")
    if args.method in ("rec", "both"):
        rec = binary_search_recursive(arr, args.target)
        print(f"Recursive index of {args.target} is {rec}")


if __name__ == "__main__":
    run_cli()
