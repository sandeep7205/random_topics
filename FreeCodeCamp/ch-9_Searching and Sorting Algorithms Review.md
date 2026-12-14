# Searching and Sorting Algorithms Review

## 1. Searching Algorithms

### Purpose

Searching algorithms help find a target value in a list of items.

Two common searching algorithms are:

- **Linear Search**
- **Binary Search**

Understanding how they work helps you choose the right algorithm for a task.

---

## 2. Linear Search

### How It Works

Linear Search checks each item in the list, one at a time, starting from the beginning. It stops when it finds the target or reaches the end of the list.

### Successful Search

If the target is found, return the index where it appears.

### Unsuccessful Search

If the target is not found, the implementations reviewed here return `-1`.

> **Important:** In Python, `-1` is also a valid index that refers to the last item in a non-empty list. Always check whether the result is `-1` before using it as an index. Otherwise, an unsuccessful search could accidentally return the last item.

### Efficiency

Linear Search checks items one by one, so it can take a long time for large lists.

- **Time complexity:** `O(n)` — the number of checks can grow with the number of items.
- **Space complexity:** `O(1)` — it uses a constant amount of extra memory.

---

## 3. Binary Search

### How It Works

Binary Search finds a target in a **sorted list** by repeatedly checking the middle item and discarding the half that cannot contain the target.

### Important Requirement

The list must be sorted in ascending order before using Binary Search.

### Search Range Initialization

Set the boundaries of the search range:

```python
low = 0
high = len(arr) - 1
```

- `low` is the index of the first item in the current search range.
- `high` is the index of the last item in the current search range.

### Search Continuation Condition

Continue searching while:

```python
low <= high
```

If `low > high`, the search range is empty and the target was not found.

### Find the Middle Index

```python
mid = (low + high) // 2
```

The `//` operator performs integer division, giving an integer index.

### Compare the Target with the Middle Item

If:

```python
arr[mid] == target
```

The target has been found. Return `mid`.

### Update the Lower Boundary

If:

```python
arr[mid] < target
```

The target can only be in the right half. Move the lower boundary past the middle:

```python
low = mid + 1
```

### Update the Upper Boundary

If:

```python
arr[mid] > target
```

The target can only be in the left half. Move the upper boundary before the middle:

```python
high = mid - 1
```

### Search Results

**Lecture implementation:**

- If the target is found, return its index.
- If the target is not found, return `-1`.

**Workshop implementation with path tracking:**

The workshop version also records the middle values visited during the search.

- Start with an empty list:

  ```python
  path_to_target = []
  ```

- Append each visited middle value to `path_to_target`.
- If the target is found, return a tuple containing the path and a message with the target's index.
- If the target is not found, return an empty list and a `"Value not found"` message.

### Efficiency

Because Binary Search removes about half of the remaining search range after each comparison, it is efficient for large sorted lists.

- **Time complexity:** `O(log n)` — the search range is approximately halved each time.
- **Space complexity (lecture version):** `O(1)` — it uses only a fixed number of extra variables, such as `low`, `high`, and `mid`.
- **Space complexity (workshop path-tracking version):** `O(log n)` — the path list stores the middle values visited during the search.

---

## 4. Linear Search vs. Binary Search

| Feature | Linear Search | Binary Search |
|---|---|---|
| How it searches | Checks items one by one | Repeatedly checks the middle item |
| Needs sorted data? | No | Yes, ascending order |
| Time complexity | `O(n)` | `O(log n)` |
| Auxiliary space | `O(1)` | `O(1)` without path tracking |
| Best suited for | Small or unsorted lists | Large, sorted lists |

**Main difference:** Linear Search checks items sequentially. Binary Search repeatedly cuts the search range in half, but it requires sorted data.

---

## 5. Sorting Algorithms and Divide-and-Conquer

### What Is Divide-and-Conquer?

Divide-and-Conquer is a problem-solving technique.

It works by:

1. Dividing a large problem into smaller problems.
2. Solving the smaller problems.
3. Combining their results to solve the original problem.

Recursion is often used to implement this approach. Merge Sort is a common example.

---

## 6. Merge Sort

### How It Works

Merge Sort is a sorting algorithm that uses the Divide-and-Conquer technique.

It divides a list into smaller parts, sorts those parts, and then merges them into one sorted list.

### Base Case

A list with zero or one item is already sorted.

Stop dividing when:

```python
len(array) <= 1
```

### Divide the List

Split the list into two halves using slicing.

Then recursively sort each half.

### Merge the Sorted Halves

To merge two sorted halves:

1. Compare the next unmerged item from each half.
2. Copy the smaller item into the next position in the output.
3. Move forward in the half from which the item was copied.
4. Continue until one half has no items left.
5. Copy all remaining items from the other half.

### Workshop Implementation

The workshop implementation:

- Creates sliced copies of the left and right halves.
- Merges their sorted values.
- Writes the merged values back into the original list.
- Advances `sorted_index` after each write.

> **Important:** Writing the result back into the original list does not make Merge Sort an in-place algorithm. The sliced halves still require additional memory.

### Efficiency

- **Time complexity:** `O(n log n)` — the list is divided into about `log n` levels, and merging all items at each level takes `O(n)` time.
- **Space complexity:** `O(n)` — extra memory is needed for the sliced halves and merging.

---

## 7. Quick Complexity Reference

| Algorithm | Time Complexity | Extra Space | Requirement |
|---|---:|---:|---|
| Linear Search | `O(n)` | `O(1)` | No sorting required |
| Binary Search | `O(log n)` | `O(1)` | List must be sorted |
| Binary Search with path tracking | `O(log n)` | `O(log n)` | List must be sorted |
| Merge Sort | `O(n log n)` | `O(n)` | No initial sorting required |

---

## 8. Key Points to Remember

- **Linear Search:** Check each item until the target is found.
- **Binary Search:** Check the middle item and remove half of the search range each time.
- **Binary Search prerequisite:** The list must be sorted.
- **Divide-and-Conquer:** Divide a problem, solve smaller parts, and combine the results.
- **Merge Sort:** Divide the list into halves, sort them recursively, and merge them.
- **`-1` warning:** In Python, `-1` refers to the last list item. Check it before using a search result as an index.
- **In-place warning:** Merge Sort may write into the original list but still use extra memory for its sub-lists.
